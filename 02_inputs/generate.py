"""Generate one row per observed quarter / territory / contract tier."""
import json
from pathlib import Path

def records():
    for t in range(8):
        for i, area in enumerate(['华东','华南','华北','西部']):
            for j, tier in enumerate(['旗舰版','标准版','轻享版']):
                if i == 3 and j==1 and t == 0:
                    continue
                base = 54 + 7*t + 39*(3-i) + j*35
                shock = (0, 0, 7, 22)[max(0,t-4)] if i==1 and not j else 0
                price = [4900,1350,620][j]
                mrr = price * base
                opening = (base-28)*price
                noise = (t*13+i*5+j*3)%11 - 5
                revenue = mrr + 27500
                new = 7 + (t*7+i+j)%6
                tickets = base*3 if (t,i,j)!=(7,2,1) else 0
                row=dict(quarter=f'{2025+t//4}Q{1+t%4}',area=area,tier=tier,
                    mrr=mrr,opening=opening,
                    closing=opening*(1095+noise*5-t*2-shock*25)//1000,
                    spend=new*price*(81+noise+shock)//10,
                    newGP=new*price*4//5 if (t,i,j)!=(5,2,1) else None,
                    revenue=revenue,cost=revenue*(195+noise*3+shock*4)//1000,
                    active=base,kept=base*(920+noise*5-shock*6)//1000,
                    tickets=tickets,met=tickets*(974+noise*2-shock*5)//1000)

                if (t,i,j)==(4,3,2):
                    for key in list(row)[3:]:
                        row[key]=None
                yield row

if __name__=='__main__':
    rows=list(records())
    Path(__file__).with_name('facts.json').write_bytes(
        json.dumps(rows,ensure_ascii=False,indent=2).encode())
    print('facts',len(rows))

    import csv
    folder=Path(__file__).parent
    with (folder/'facts.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    (folder.parent/'03_reference_app/data.js').write_bytes(
        b'const facts = '+(folder/'facts.json').read_bytes()+b';')

