"""Check distributed inputs, numerical outputs and report anchors offline."""
import csv
from hashlib import sha256
from pathlib import Path
root = Path(__file__).resolve().parent
for item in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    wanted, file = item.split('  ',1)
    if sha256((root/file).read_bytes()).hexdigest() != wanted:
        raise SystemExit('Checksum mismatch: '+file)
def rows(name):
    with (root/'results'/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
panel = rows('panel')
assert len({(r['firm'],r['window'],r['year']) for r in panel}) == len(panel) == 32
assert all(r['source_urls'].startswith('https://') for r in panel)
for y,c,o in [('2025',257419,401700),('2026',496723,497983)]:
    subset=[r for r in panel if r['window']=='9M' and r['year']==y]
    assert sum(int(r['capex_m']) for r in subset)==c
    assert sum(int(r['ocf_m']) for r in subset)==o
assert abs(float(rows('stress')[0]['gap_m'])-48538.3)<1e-5
assert [float(r['remaining_pct']) for r in rows('growth')]==[1.8,0.1,2.1,0.4]
assert all(float(r['change_pp'])>0 for r in rows('exclusions'))
print('OK: checksums, 32 observations, matched totals, stress, growth and exclusions.')
