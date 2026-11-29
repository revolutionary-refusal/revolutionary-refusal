"""Compare FEC 24/48-hour independent expenditures by the OpenAI-aligned and
Anthropic-aligned super PAC families, for and against members serving on
2026-11-26. Usage: python3 ai_pac_compare.py IE_CSV ROSTER_CSV OUT_CSV"""
import csv, collections, sys
ie_path, roster_path, out_path = sys.argv[1:4]
FAM = {
    'C00923417': ('OpenAI-aligned (Leading the Future)', 'THINK BIG'),
    'C00916692': ('OpenAI-aligned (Leading the Future)', 'AMERICAN MISSION'),
    'C00928374': ('Anthropic-aligned (Public First)', 'JOBS AND DEMOCRACY PAC'),
    'C00928390': ('Anthropic-aligned (Public First)', 'DEFENDING OUR VALUES PAC'),
    'C00922229': ('Partly Public First-funded', 'ABUNDANT FUTURE'),
}
rows = [r for r in csv.DictReader(open(ie_path, encoding='latin-1')) if r['spe_id'] in FAM]
# Amendments repeat a transaction under the same tran_id: keep the latest filing.
best = {}
for r in rows:
    k = (r['spe_id'], r['tran_id'])
    if k not in best or int(r['file_num']) > int(best[k]['file_num']):
        best[k] = r
rows = list(best.values())
cand2mem = {}
for m in csv.DictReader(open(roster_path)):
    for c in m['fec_candidate_ids'].split(';'):
        if c: cand2mem[c] = m
agg = collections.defaultdict(float)
allc = collections.defaultdict(float)
for r in rows:
    fam = FAM[r['spe_id']][0]
    amt = float(r['exp_amo'] or 0)
    allc[(fam, r['sup_opp'])] += amt
    m = cand2mem.get(r['cand_id'])
    if m:
        agg[(fam, m['member_bioguide'], m['member_name'], m['party'], m['chamber'], m['seat'], r['sup_opp'])] += amt
with open(out_path, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['family', 'bioguide', 'member', 'party', 'chamber', 'seat', 'support_oppose', 'usd'])
    for k, v in sorted(agg.items()):
        w.writerow(list(k) + [round(v, 2)])
print('All candidates, deduped 24/48-hour IEs:')
for k, v in sorted(allc.items()): print(' ', k, round(v))
print('Sitting members:')
fams = sorted(set(k[0] for k in agg))
for fam in fams:
    mem = {k[1] for k in agg if k[0] == fam}
    for so in 'SO':
        sel = {k: v for k, v in agg.items() if k[0] == fam and k[6] == so}
        byp = collections.Counter()
        for k, v in sel.items(): byp[k[3]] += v
        print(f'  {fam} {so}: {len({k[1] for k in sel})} members, ${round(sum(sel.values())):,}', {p: round(v) for p, v in byp.items()})
    print(f'  {fam} any: {len(mem)} members')
