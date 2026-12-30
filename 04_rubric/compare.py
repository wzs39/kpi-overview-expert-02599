"""Optional read-only comparison. Supply a local Git checkout of the named reference."""
from pathlib import Path
from hashlib import sha256
import csv, subprocess, sys, unicodedata

root = Path(__file__).resolve().parents[1]
revision = 'a1c835665655ee045952fd5e69b4fdbf202c5c7c'


def git(*args):
    return subprocess.check_output(['git','-C',sys.argv[1],*args])


def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFKC',text).casefold() if c.isalnum())


def report(name, left, right):
    left, right = set(left), set(right)
    if not left or not right:
        raise ValueError(name+' has an empty corpus, comparison unavailable')
    print(name, 'intersection',len(left & right),'KPI',len(left),'road',len(right),'union',len(left | right))


files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts]
names = git('ls-tree','-r','--name-only','-z',revision).decode().strip('\0').split('\0')
reference = {n:git('show',revision+':'+n) for n in names}
print('files',len(files),len(names))
report('SHA256',(sha256(p.read_bytes()).digest() for p in files),
       (sha256(raw).digest() for raw in reference.values()))
brief = (root/'01_prompt/brief.md').read_text(encoding='utf8')
tasks = reference['gt_procedural_road_14854/TASK_DECOMPOSITION.md'].decode('utf8')
lines = lambda s: {normalize(x) for x in s.splitlines() if normalize(x)}
report('brief lines',lines(brief),lines(tasks))
report('whole brief',[normalize(brief)],[normalize(tasks)])
with (root/'02_inputs/facts.csv').open(encoding='utf-8-sig') as f:
    header,*rows = csv.reader(f)
cols,_,*steps = [line.strip('|').split('|') for line in tasks.splitlines() if line.startswith('|')]
report('fields',map(normalize,header),[normalize(c.split('/')[0]) for c in cols])
records = lambda table: {tuple(unicodedata.normalize('NFKC',c).casefold().strip() for c in row) for row in table}
report('rows',records(rows),records(steps))
