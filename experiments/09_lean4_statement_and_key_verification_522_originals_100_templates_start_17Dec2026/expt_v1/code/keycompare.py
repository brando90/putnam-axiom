#!/usr/bin/env python3
"""Compare answer keys (last \\boxed in solution) of main vs audit-branch data for each Exp 09 item.
usage: keycompare.py MAIN_ORIG MAIN_TEST BRANCH_ORIG BRANCH_TEST EXP_DIR OUT_CSV  (CPU only)
Originals: by id. Templates: by the released row numbers listed in EXP_DIR/expt_v1/inputs/tmpl/G###.json (row = index in test.json)."""
import sys, json, csv, glob, os
def boxed(s):
    i = s.rfind('\\boxed')
    if i < 0: return None
    j = s.find('{', i)
    if j < 0: return None
    d = 0
    for k in range(j, len(s)):
        if s[k] == '{': d += 1
        elif s[k] == '}':
            d -= 1
            if d == 0: return s[j + 1:k]
    return None
mo, mt, bo, bt, exp, out = sys.argv[1:7]
MO = {r['id']: boxed(r['solution']) for r in json.load(open(mo))}
BO = {r['id']: boxed(r['solution']) for r in json.load(open(bo))}
MT = [boxed(r['solution']) for r in json.load(open(mt))]
BT = [boxed(r['solution']) for r in json.load(open(bt))]
rows = []
for f in sorted(glob.glob(exp + '/expt_v1/inputs/orig/*.json')):
    i = os.path.basename(f)[:-5]
    rows.append((i, 'orig', 1, int(MO.get(i) != BO.get(i)), MO.get(i), BO.get(i)))
for f in sorted(glob.glob(exp + '/expt_v1/inputs/tmpl/*.json')):
    d = json.load(open(f)); rr = [r['row'] for r in d['released']]
    ch = [r for r in rr if MT[r] != BT[r]]
    ex = ch[0] if ch else rr[0]
    rows.append((d['item'], 'tmpl', len(rr), len(ch), MT[ex], BT[ex]))
with open(out, 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['item', 'kind', 'rows_checked', 'rows_key_differs_main_vs_branch', 'main_key_example', 'branch_key_example'])
    w.writerows(rows)
print('items', len(rows), 'with key difference', sum(1 for r in rows if r[3]))
