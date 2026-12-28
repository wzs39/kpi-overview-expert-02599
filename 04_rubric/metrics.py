from pathlib import Path
import json,csv
root=Path(__file__).resolve().parents[1]
facts=json.loads((root/'02_inputs/facts.json').read_bytes())
with (root/'02_inputs/facts.csv').open(encoding='utf8') as f:
    assert list(csv.DictReader(f))==[{k:'' if v is None else str(v) for k,v in r.items()} for r in facts]
assert sum(r['quarter'].startswith('2026') for r in facts)==48
truth=json.loads((root/'04_rubric/ground_truth.json').read_bytes())
assert truth['2026Q1|西部|标准版|4'][0][2]=='—'
q4=facts[-12:]
mean=sum(r['closing']/r['opening'] for r in q4)*100/12
assert abs(mean-97.8)>1
print('CSV matches JSON, 48 current rows, missing prior OK, unweighted NRR',round(mean,3),'vs 97.8')
def lum(c):
    rgb=[int(c[i:i+2],16)/255 for i in [0,2,4]]
    return sum(k*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,k in zip(rgb,[.2126,.7152,.0722]))
for a,b in [('192342','ffffff'),('606b83','f3f5fa'),('b43c28','ffede9'),('007260','dcf7ee'),('545d76','eef1f7'),('ace4db','161f3d'),('423ca5','f2f3fc')]:
    x,y=sorted([lum(a),lum(b)])
    print(a,b,'contrast',round((y+.05)/(x+.05),2))
    assert (y+.05)/(x+.05)>=4.5

contrast=1.05/(lum('b46513')+.05)
assert contrast>=3
print('light tier contrast',round(contrast,2))

rubric=json.loads((root/'04_rubric/rubric.json').read_bytes())
md=(root/'04_rubric/rubric.md').read_text(encoding='utf8')
assert len(rubric['items'])==50 and sum(item['points'] for item in rubric['items'])==rubric['total']==100
assert all(item['test'] in md and item['test_en'] in md for item in rubric['items'])
print('50 bilingual rubric pairs and 100 points verified')
