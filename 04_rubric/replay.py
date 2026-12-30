"""Run in a disposable copy. TSC_JS points to TypeScript's lib/tsc.js."""
from pathlib import Path
import subprocess,sys,os
root=Path(__file__).resolve().parents[1]
os.chdir(root)
os.environ['PYTHONUTF8']='1'
tsc=os.environ['TSC_JS']
generated = [Path(name) for name in ('02_inputs/facts.csv','02_inputs/facts.json',
    '03_reference_app/data.js','03_reference_app/app.js','03_reference_app/locale.js','04_rubric/ground_truth.json')]
original = {p:p.read_bytes() for p in generated}
for check in (['04_rubric/check.py'],['04_rubric/check.py','--scan'],
              ['04_rubric/decimal_check.py'],['04_rubric/polish.py']):
    subprocess.run([sys.executable,*check],check=True)
if (root/'.git').exists():
    sys.exit('Replay needs an exported copy without .git. See README.md.')
for p in generated:
    p.unlink()
with open('evidence/replay.log','wb') as log:
    for args in [['node','--version'],['node',tsc,'--version'],
        ['python','02_inputs/generate.py'],['python','04_rubric/truth.py'],
        ['node',tsc,'-p','03_reference_app'],['python','04_rubric/metrics.py'],['python','04_rubric/decimal_check.py'],
        ['python','04_rubric/browser.py'],['python','04_rubric/languages.py'],['python','04_rubric/polish.py','--capture'],['python','04_rubric/check.py','--scan']]:
        command=' '.join('$TSC_JS' if x==tsc else x for x in args)
        if args[0]=='python':args[0]=sys.executable
        result=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        output=b'$ '+command.encode()+b'\n'+result.stdout+b'Exit Code '+str(result.returncode).encode()+b'\n'
        log.write(output)
        log.flush()
        sys.stdout.buffer.write(output)
        if result.returncode:sys.exit(result.returncode)
    for p,raw in original.items():
        if raw!=p.read_bytes():sys.exit(f'Rebuild differs: {p}')
        output=f'Byte-identical {p.as_posix()}\n'.encode()
        log.write(output)
        sys.stdout.buffer.write(output)
