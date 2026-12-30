from pathlib import Path
import csv,json,itertools
from decimal import Decimal as D, ROUND_HALF_UP
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
for p in (root/'02_inputs').glob('*.svg'):
 tree=ET.parse(p)
 assert not any(a.tag.split('}')[-1] in ('image','script','foreignObject') for a in tree.iter())
data=list(csv.reader((root/'02_inputs/facts.csv').open(encoding='utf-8-sig')))
cols=data.pop(0)
rows={tuple(row[:3]):[int(n) if n else None for n in row[3:]] for row in data}
assert len(rows)==len(data)==95
print('keys',len(rows),'unreported',[k for k,v in rows.items() if not any(v)])
q=sorted({k[0] for k in rows})
areas=['华东','华南','华北','西部'];tiers=['旗舰版','标准版','轻享版']
assert set(itertools.product(q[4:],areas,tiers))=={k for k in rows if k[0].startswith('2026')}
def calc(q,a,t):
 rs=[v for (u,b,c),v in rows.items() if u==q and a in ('全部',b) and t in ('全部',c) and any(x!=None for x in v)]
 if not rs:return [None]*6,0
 m,o,c,s,g,r,k,h,j,l,n=[D(sum(col)) if None not in col else None for col in zip(*rs)]
 return [m*D('.0012'),100*c/o,s/g if g else None,100*(r-k)/r,100*j/h,100*n/l if l else None],len(rs)
def fmt(x):
 if x is None:return '—'
 z=x.quantize(D('0.1'),rounding=ROUND_HALF_UP)
 return str(z if z else abs(z))
oracle=json.loads((root/'04_rubric/ground_truth.json').read_bytes())
checked=0
assert len(oracle)==160
for i,a,t,lag in itertools.product(range(4,8),['全部']+areas,['全部']+tiers,[1,4]):
 key='|'.join([q[i],a,t,str(lag)])
 cur,n=calc(q[i],a,t)
 prev,_=calc(q[i-lag],a,t)
 for j,(x,y,goal) in enumerate(zip(cur,prev,[400*n,105,10,80,92,97])):
  delta=x-y if None not in (x,y) else None
  rate=None if x is None else 100*x/goal if j!=2 else 100*goal/x
  if lag==1 and rate!=None and rate<100 and fmt(rate)=='100.0':print('round vs raw',key,j,rate)
  expected=list(map(fmt,[x,y,delta,rate]))
  assert oracle[key][j]==expected,(key,j,expected,oracle[key][j])
  checked+=4
print('Decimal vs shipped truth',checked,'mismatches 0')
assert checked==3840
