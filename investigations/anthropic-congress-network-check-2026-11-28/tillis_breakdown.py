"""Break down the $39.6M 'against Thom Tillis' total in Kevin Bass's repo
(kevinnbass/anthropic-network-money-congress) by committee and date, and list
the network receipts those committees had on file.
Usage: python3 tillis_breakdown.py BASS_REPO_DIR OUT_DIR"""
import csv, gzip, sys, os, collections
repo, out = sys.argv[1:3]
L = open(os.path.join(repo, 'research/members_network.csv')).read().splitlines()[1:]
mb = next(r for r in csv.DictReader(L) if r['member_bioguide'] == 'T000476')
ev = set(mb['t3b_ids'].split())
rows = list(csv.DictReader(gzip.open(os.path.join(repo, 'research/super_pac_c4.csv.gz'), 'rt')))
sel = [x for x in rows if x['row_id'] in ev]
assert len(sel) == len(ev)
with open(os.path.join(out, 'tillis_ie_rows.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['row_id', 'date', 'committee', 'committee_id', 'support_oppose', 'amount_usd', 'fec_image'])
    for x in sorted(sel, key=lambda x: x['date']):
        img = next((p.split('=', 1)[1] for p in x['note'].split('; ') if p.startswith('pdf_url=')), '')
        w.writerow([x['row_id'], x['date'], x['payer'], x['payer_id'], x['support_oppose'], x['amount_usd'], img])
by = collections.defaultdict(lambda: [0, 0.0, '9999', '0000'])
for x in sel:
    b = by[(x['payer'], x['payer_id'])]; b[0] += 1; b[1] += float(x['amount_usd']); b[2] = min(b[2], x['date']); b[3] = max(b[3], x['date'])
print(f"Total: ${sum(v[1] for v in by.values()):,.2f} in {len(sel)} rows")
for k, v in sorted(by.items(), key=lambda kv: -kv[1][1]):
    print(f"  {k[0]} ({k[1]}): {v[0]} rows, ${v[1]:,.0f}, {v[2]} to {v[3]}")
ids = {k[1] for k in by}
rec = [x for x in rows if x['money_type'] != 'independent_expenditure' and x['payee_id'] in ids and x['date'][:4] <= '2020']
with open(os.path.join(out, 'tillis_committees_network_receipts_to_2020.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['row_id', 'date', 'donor', 'committee', 'amount_usd'])
    for x in sorted(rec, key=lambda x: (x['payee'], x['date'])):
        w.writerow([x['row_id'], x['date'], x['payer'], x['payee'], x['amount_usd']])
print('Donors on file to these committees through 2020:', sorted({x['payer'] for x in rec}))
print('Any payer naming Anthropic, ever:', [x['payer'] for x in rows if x['payee_id'] in ids and 'ANTHROP' in x['payer'].upper()])
