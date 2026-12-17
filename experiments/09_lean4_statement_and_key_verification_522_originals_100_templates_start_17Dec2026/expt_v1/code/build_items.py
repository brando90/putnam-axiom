#!/usr/bin/env python3
"""Build AT-4240 item packs: 522 originals + 100 templates (original, 5 released variations, generator source, sampled and edge draws).
Run: python3 build_items.py REPO OUTDIR   (REPO = putnam-axiom clone on the audit branch)"""
import sys, json, os, random, inspect, hashlib, re, itertools
repo, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(repo, 'src'))
from pathlib import Path
import generate_variations as gv
from variations import generators as G
from variations.utils import PUTNAM_VARIATIONS
os.makedirs(out + '/orig', exist_ok=True); os.makedirs(out + '/tmpl', exist_ok=True)

def last_boxed(s):
    i = s.rfind('\\boxed{')
    if i < 0: return None
    j = i + 7; d = 1; k = j
    while k < len(s) and d:
        d += (s[k] == '{') - (s[k] == '}'); k += 1
    return s[j:k - 1] if d == 0 else None
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]

origs = json.load(open(repo + '/data/Putnam_AXIOM_Original_v3.json'))
for i, o in enumerate(origs):
    it = dict(kind='orig', item=o['id'], index=i, problem=o['problem'], solution=o['solution'], answer_type=o['answer_type'],
              key=last_boxed(o['solution']), problem_type=o.get('type'), source_sha=sha(o['problem'] + '\n' + o['solution']))
    json.dump(it, open('%s/orig/%s.json' % (out, o['id']), 'w'), indent=1)

gv.load_generators(Path(repo + '/data/Putnam_AXIOM_Original_v3.json'))
o100 = json.load(open(repo + '/data/Putnam-AXIOM_Variations_v4/original.json'))
v500 = json.load(open(repo + '/data/Putnam-AXIOM_Variations_v4/test.json'))
issues = []
for g in range(100):
    o = o100[g]; oid = '%s_%s' % (o['year'], o['id'])
    rows = v500[5 * g:5 * g + 5]
    assert all(r['year'] == o['year'] and r['id'] == o['id'] for r in rows), (g, oid)
    func = PUTNAM_VARIATIONS.get(o['year'], {}).get(o['id'])
    gen_note = None
    if func is None and oid == '1976_A3':
        func = PUTNAM_VARIATIONS['1976']['A4']; gen_note = 'generator is registered under 1976 A4 in src/variations/putnam1976.py but produces 1976 A3 variations (known pairing slip, fixed in data on the audit branch)'
    t = dict(kind='tmpl', item='G%03d' % g, group=g, original_id=oid, original=dict(problem=o['problem'], solution=o['solution'], key=last_boxed(o['solution']), answer_type=o['answer_type']),
             released=[dict(row=5 * g + k, type=r['type'], problem=r['problem'], solution=r['solution'], key=last_boxed(r['solution'])) for k, r in enumerate(rows)])
    if func is None:
        t['generator'] = None; issues.append((g, oid, 'no generator')); t['draws'] = []
    else:
        t['generator'] = dict(note=gen_note, source=inspect.getsource(func), original_params={k: v for k, v in func.original_params.items()},
                              domains={k: (type(v).__name__, {a: b for a, b in vars(v).items() if a != 'characters'}) for k, v in func.generators.items()})
        draws = []
        orig = dict(problem=o['problem'], solution=o['solution'])
        def add(kind, rng_seed=None, fixed=None):
            try:
                s = func.sample(rng=random.Random(rng_seed or 'x'), original=orig, **(fixed or {}))
                draws.append(dict(kind=kind, params=s['params'], type=s['type'], problem=s['problem'], solution=s['solution'], key=last_boxed(s['solution'])))
            except Exception as e:
                draws.append(dict(kind=kind, error='%s: %s' % (type(e).__name__, str(e)[:200]), fixed=fixed))
        for k in range(1, 7): add('sampled', 'AT4240|%s|%d' % (oid, k))
        num = {p: gen for p, gen in func.generators.items() if isinstance(gen, (G.RandomInt, G.RandomFloat))}
        if num:
            for nm, pick in (('edge_min', lambda gn: gn.min), ('edge_max', lambda gn: gn.max)):
                add(nm, 'AT4240|%s|%s' % (oid, nm), {p: pick(gn) for p, gn in num.items()})
        primes = {p: gen for p, gen in func.generators.items() if isinstance(gen, G.RandomPrime)}
        if primes:
            ps = {}
            for p, gn in primes.items():
                pr = [x for x in range(gn.min, gn.max + 1) if gn.is_prime(x)]
                ps[p] = (pr[:gn.n], pr[-gn.n:])
            add('edge_min', 'AT4240|%s|pmin' % oid, {p: v[0] for p, v in ps.items()}); add('edge_max', 'AT4240|%s|pmax' % oid, {p: v[1] for p, v in ps.items()})
        t['draws'] = draws
    json.dump(t, open('%s/tmpl/G%03d.json' % (out, g), 'w'), indent=1)
json.dump(issues, open(out + '/issues.json', 'w'))
print('orig', len(origs), 'tmpl 100, issues', issues)
