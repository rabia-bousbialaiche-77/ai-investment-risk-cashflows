"""Recompute all numerical exhibits. Python 3.9+, standard library, no network."""
from pathlib import Path
import csv
from math import isclose
from statistics import mean

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results'
OUT.mkdir(exist_ok=True)

def read(name):
    with (ROOT / 'data' / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def save(name, fields, rows):
    with (OUT / (name + '.csv')).open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(fields.split())
        for r in rows:
            w.writerow([round(v, 6) if isinstance(v, float) else v for v in r])

raw = read('reported.csv')
urls = {r['id']:r['url'] for r in read('sources.csv')}
X = {}
source_ids = {}
for r in raw:
    k = r['firm'], r['window'], int(r['end'][:4])
    assert k not in X and r['url'] == urls[r['source']]
    X[k] = int(r['capex_m']), int(r['ocf_m'])
    source_ids[k] = r['source']
    assert min(X[k]) > 0
assert len(X) == 35
F = sorted({x[0] for x in X})
assert F == ['AMZN','GOOG','META','MSFT']
# July-June FY less July-December half, plus July-September quarter.
for y in (2025, 2026):
    X['MSFT','9M',y] = tuple(a-b+c for a,b,c in zip(
        X['MSFT','FY',y], X['MSFT','H2',y-1], X['MSFT','Q3',y]))
    source_ids['MSFT','9M',y] = source_ids['MSFT','FY',y]+' - xdec + xsep'
assert X['MSFT','9M',2026] == (106045,160120)
def total(t,y,group=F):
    return tuple(map(sum,zip(*(X[f,t,y] for f in group))))
def ratio(c,o):
    return 100*c/o
def growth(curr,prev):
    return 100*(curr/prev-1)

panel,summary=[],[]
for t,years in [('FY',range(2020,2026)),('9M',[2025,2026])]:
    prev=None
    for y in years:
        c,o=total(t,y)
        ratios=[]
        for f in F:
            a,b=X[f,t,y]
            ratios.append(ratio(a,b))
            ids=source_ids[f,t,y]
            panel.append([t,y,f,a,b,a-b,ratio(a,b),100*b/o,'bridge' if f=='MSFT' and t=='9M' else 'reported',
                          ids,' | '.join(urls[i] for i in ids.split() if i in urls)])
        summary.append([t,y,c,o,c-o,ratio(c,o),mean(ratios),
                        growth(c,prev[0]) if prev else '',growth(o,prev[1]) if prev else ''])
        prev=(c,o)
save('panel','window year firm capex_m ocf_m gap_m ratio_pct weight_pct method source_ids source_urls',panel)
save('aggregates','window year capex_m ocf_m gap_m ratio_pct mean_pct capex_yoy_pct ocf_yoy_pct',summary)
sensitivity=[]
parts=[]
c0,o0=total('9M',2025)
c1,o1=total('9M',2026)
for f in F:
    a,b=X[f,'9M',2025]
    c,d=X[f,'9M',2026]
    w0,w1=b/o0,d/o1
    r0,r1=ratio(a,b),ratio(c,d)
    parts.append([f,c-a,d-b,(c-d)-(a-b),100*(c-a)/(c1-c0),
                  (w1+w0)*(r1-r0)/2,(r1+r0)*(w1-w0)/2])
    keep=[i for i in F if i!=f]
    s0=ratio(*total('9M',2025,keep))
    s1=ratio(*total('9M',2026,keep))
    sensitivity.append([f,s0,s1,s1-s0])
assert isclose(sum(r[-1]+r[-2] for r in parts), ratio(c1,o1)-ratio(c0,o0))
save('contributions','firm delta_capex_m delta_ocf_m delta_gap_m share_delta_capex_pct within_pp composition_pp',parts)
save('exclusions','omitted ratio_2025_pct ratio_2026_pct change_pp',sensitivity)
# Static, illustrative percentage changes, not fitted company responses.
stress=[]
for oc in (-10,0,10):
    for cut in (0,5,10,20):
        c,o=c1*(1-cut/100),o1*(1+oc/100)
        stress.append([oc,cut,c,o,c-o,ratio(c,o),100*(1-o/c1)])
save('stress','ocf_change_pct capex_cut_pct capex_m ocf_m gap_m ratio_pct break_even_cut_pct',stress)
sc=read('scenarios.csv')
sup={r['key']:float(r['value']) for r in read('supplement.csv')}
save('alternative','year amzn_net_m adjusted_total_m ratio_pct',[
    [y,X['AMZN','9M',y][0]-z,c-z,ratio(c-z,o)]
    for y,c,o,z in [(2025,c0,o0,sup['amzn_sales_incentives_25']),
                    (2026,c1,o1,sup['amzn_sales_incentives_26'])]])
assert all(s['source'] in urls for s in sc)
v={r['key']:float(r['value']) for r in sc}
save('growth','baseline case base_pct loss_pp remaining_pct',
     [[k,j,v[k],v[j],v[k]-v[j]] for k in ['bloomberg_base','imf_base'] for j in ['bust','severe']])
print('Rebuilt',len(panel),'firm-period rows,',len(stress),'stress cases and 4 growth illustrations.')
print('Contribution totals:',[round(sum(p[i] for p in parts),6) for i in range(1,7)])
