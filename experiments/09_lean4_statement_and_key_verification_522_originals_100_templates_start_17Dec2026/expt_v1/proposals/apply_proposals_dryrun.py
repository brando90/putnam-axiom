#!/usr/bin/env python3
"""Dry-run of the proposed Experiment 09 follow-up patches (proposals only, nothing in data/ is changed).
Reads patches.json (next to this file) and a Putnam_AXIOM_Original_v3.json, applies each patch in memory with an exact
find-count check, and writes the patched originals to --out (refused when --out is inside a data/ folder).
usage: python3 apply_proposals_dryrun.py --data <Putnam_AXIOM_Original_v3.json> --out <patched.json>
Prints per item: the number of occurrences of every `before` string and the last boxed answer before/after."""
import argparse, json, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--data', required=True); ap.add_argument('--out', required=True)
a = ap.parse_args()
if 'data' in os.path.abspath(a.out).split(os.sep): sys.exit('refusing to write into a data/ folder')
here = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(here, 'patches.json')))
def last_boxed(s):
    i = s.rfind('\\boxed{')
    if i < 0: return None
    j, d = i + 7, 1
    while j < len(s) and d:
        d += (s[j] == '{') - (s[j] == '}'); j += 1
    return s[i + 7:j - 1]
rows = json.load(open(a.data)); by = {r['id']: r for r in rows}
bad = 0
for it, p in P.items():
    if p['status'] != 'proposed_fix': continue
    r = by[it]; k0 = last_boxed(r['solution'])
    for fld, edits in (('problem', p['patch']['problem_edits']), ('solution', p['patch']['solution_edits'])):
        for e in edits:
            n = r[fld].count(e['before'])
            if n < 1: bad += 1
            print(it, fld, 'occurrences of before-string:', n)
            r[fld] = r[fld].replace(e['before'], e['after'])
    print(it, 'last boxed before:', k0[:80], '| after:', last_boxed(r['solution'])[:120])
if bad: sys.exit('a before-string was not found: nothing written')
json.dump(rows, open(a.out, 'w'), indent=1, ensure_ascii=False)
print('wrote', a.out)
