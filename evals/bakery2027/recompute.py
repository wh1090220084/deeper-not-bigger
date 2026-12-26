from fractions import Fraction as F
from pathlib import Path
import json

def evaluate(batch):
    demand = made = sold = extra = 0
    for amount, probability, signal in [(80,F(1,4),F(1,10)),(110,F(1,2),F(3,10)),(140,F(1,4),F(9,10))]:
        for positive, weight in [(True,signal),(False,1-signal)]:
            p = probability * weight
            add = batch is None and positive
            count = batch or (140 if add else 100)
            demand += p*amount
            made += p*count
            sold += p*min(count,amount)
            extra += p*30*add
    return {k:float(v) for k,v in dict(production=made,sales=sold,waste=made-sold,lost=demand-sold,fill=sold/demand,fee=extra,contribution=10*sold-4*made-extra).items()}

rows = {str(k) if k else 'signal':evaluate(k) for k in (100,120,140,None)}
base = rows['120']
for r in rows.values():
    r['pass'] = r['waste'] <= .75*base['waste'] and r['fill'] >= base['fill'] and r['contribution'] >= base['contribution']
Path(__file__).with_name('reference.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
print(rows)
