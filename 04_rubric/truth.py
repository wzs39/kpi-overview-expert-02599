"""Independent exact arithmetic oracle. Amounts in display units."""
from fractions import Fraction as F
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'02_inputs/facts.json').read_bytes())
quarters=sorted(set(r['quarter'] for r in rows))
assert len(rows)==len(set((r['quarter'],r['area'],r['tier']) for r in rows))==95
rows=[r for r in rows if any(r[k] is not None for k in ("mrr","opening","closing","spend","newGP","cost","revenue","active","kept","tickets","met"))]
assert all(0<=r['met']<=r['tickets'] and 0<=r['kept']<=r['active'] for r in rows)

def ratios(group):
    if not group:
        return [None]*6
    def s(k):
        return sum(r[k] for r in group)
    def compute(keys,fn):
        return fn() if all(r[k] is not None for r in group for k in keys.split()) else None
    def rate(a,b):
        return F(100*a,b) if b else None
    return [compute("mrr",lambda:F(s("mrr")*12,10000)),
            compute("closing opening",lambda:rate(s("closing"),s("opening"))),
            compute("spend newGP",lambda:F(s("spend"),s("newGP")) if s("newGP") else None),
            compute("cost revenue",lambda:100-rate(s("cost"),s("revenue")) if s("revenue") else None),
            compute("kept active",lambda:rate(s("kept"),s("active"))),
            compute("met tickets",lambda:rate(s("met"),s("tickets")))]

assert ratios([dict(rows[0],opening=1000,closing=1200,revenue=1000,cost=200),
               dict(rows[1],opening=1000,closing=None,revenue=1000,cost=None)])[1:4:2]==[None,None]

def fmt(x):
    if x is None:
        return '—'
    n=int(abs(x)*10+F(1,2))
    return ('-' if n and x<0 else '')+f'{n//10}.{n%10}'

def attainment(i,x,target):
    if x is None or (i==2 and x==0):
        return None
    return 100*target/x if i==2 else 100*x/target

zero=ratios([dict(rows[0],spend=0,newGP=10)])[2]
assert zero==0 and attainment(2,zero,10) is None
assert ratios([dict(rows[0],mrr=100000),dict(rows[1],opening=1000,mrr=None)])[0] is None
print('oracle partial ARR missing, CAC 0.0 reverse undefined OK')
out={}
for a in ['全部','华东','华南','华北','西部']:
    for b in ['全部','旗舰版','标准版','轻享版']:
        series=[ratios([r for r in rows if r['quarter']==m and a in ('全部',r['area']) and b in ('全部',r['tier'])]) for m in quarters]
        for t in range(4,8):
            for lag in (1,4):
                now,then=series[t],series[t-lag]
                out['|'.join([quarters[t],a,b,str(lag)])]=[
                    [fmt(x),fmt(y),fmt(None if x is None or y is None else x-y),
                     fmt(attainment(i,x,target))]
                    for i,(x,y,target) in enumerate(zip(now,then,[400*sum(r["quarter"]==quarters[t] and a in ("全部",r["area"]) and b in ("全部",r["tier"]) for r in rows),105,10,80,92,97]))]
assert len(out)==160
assert out['2026Q4|华北|标准版|1'][5][0]=='—'
assert out['2026Q2|全部|全部|1'][2][0]=='—'
assert fmt(F(-125,100))=='-1.3'
Path(__file__).with_name('ground_truth.json').write_bytes(json.dumps(out,ensure_ascii=False,indent=2).encode())
print('oracle',len(out),'slices',out['2026Q4|全部|全部|1'])

