#!/usr/bin/env python3
"""AT-4240 driver: Putnam-AXIOM Lean 4 verification. python3.8 safe, resumable, runs on skampere1.
Per item: writer lane -> lake env lean (<=2 fix rounds) -> reader lane of another model family -> optional revision -> optional adjudicator (third family).
Usage: python3 driver.py --pack PACK --out OUT --lean-project DIR [--only G001,1938_1] [--limit N] [--workers 14] [--hours 11]"""
import argparse, json, os, re, subprocess, sys, threading, time, hashlib, shutil, random
import concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prompts as P

ap = argparse.ArgumentParser()
ap.add_argument('--pack', default=''); ap.add_argument('--out', default=''); ap.add_argument('--lean-project', required=True); ap.add_argument('--compile', default='', help='compile one file with region report and exit')
ap.add_argument('--skip-file', default=''); ap.add_argument('--only', default=''); ap.add_argument('--limit', type=int, default=0); ap.add_argument('--workers', type=int, default=14)
ap.add_argument('--hours', type=float, default=11.0); ap.add_argument('--compile-par', type=int, default=4)
ap.add_argument('--dry', action='store_true', help='mock lanes (tests the plumbing)')
A = ap.parse_args()
T0 = time.time(); DEADLINE = T0 + A.hours * 3600
HOME = os.path.expanduser('~')
ENVP = ':'.join(['/dfs/scratch0/brando9/bin', HOME + '/.local/bin', '/dfs/scratch0/brando9/.nvm/versions/node/v24.14.0/bin', os.environ.get('PATH', '')])
AGYHOME = '/lfs/%s/0/brando9' % os.popen('hostname -s').read().strip()
if not os.path.isdir(AGYHOME): AGYHOME = HOME
ERRPAT = re.compile(r'usage limit|hit your .*limit|out of credits|insufficient.*credit|credit balance|purchase.*credits|extra usage|overage|quota.*exceeded|rate.limit.*reached|resource_exhausted|weekly limit', re.I)
LOGL = threading.Lock()
def log(*a):
    with LOGL:
        print(time.strftime('%H:%M:%S'), *a, flush=True)

# ---------------- lanes ----------------
CODEX = ['exec', '-m', 'gpt-6-astra', '-c', 'model_reasoning_effort=high', '--dangerously-bypass-approvals-and-sandbox', '--skip-git-repo-check']
LANES = {
  'codex_stanford': dict(fam='openai', model='gpt-6-astra high (Stanford Codex)', par=5, kind='codexvals', cmd='codex-stanford'),
  'codex_su': dict(fam='openai', model='gpt-6-astra high (codex-su)', par=3, kind='codexvals', cmd='codex-su'),
  'codex_personal': dict(fam='openai', model='gpt-6-astra high (personal Codex)', par=2, kind='codex', home=HOME + '/.codex', cmd='codex'),
  'claude_stanford': dict(fam='anthropic', model='claude-opus-5-5 (Stanford Claude)', par=3, kind='claude', cmd='claude-stanford'),
  'claude_su':      dict(fam='anthropic', model='claude-opus-5-5 (claude-su)', par=2, kind='claude', cmd=HOME + '/at4007/claude-su-new'),
  'agy_carbon':     dict(fam='google', model='gemini-4-carbon-high (Antigravity, Google plan)', par=3, kind='agy', agy_model='gemini-4-carbon-high', cmd='agy'),
  'agy_neon':       dict(fam='google', model='gemini-4-neon-xhigh (Antigravity, Google plan)', par=2, kind='agy', agy_model='gemini-4-neon-xhigh', cmd='agy'),
}
FAMLANES = {'openai': ['codex_stanford', 'codex_su', 'codex_personal'], 'anthropic': ['claude_stanford', 'claude_su'], 'google': ['agy_carbon', 'agy_neon']}
FAMS = ['openai', 'anthropic', 'google']
for n, l in LANES.items():
    l['sem'] = threading.Semaphore(l['par']); l['dead_until'] = 0; l['fails'] = 0; l['n_ok'] = 0; l['n_call'] = 0
    l['present'] = A.dry or bool(shutil.which(l['cmd'], path=ENVP)) or os.path.exists(l['cmd'])
    if l.get('home') and not A.dry and not os.path.exists(l['home'] + '/auth.json'): l['present'] = False
    if not l['present']: log('lane absent:', n)
STATS = threading.Lock()

def run_lane(name, prompt, timeout, wd):
    l = LANES[name]; env = dict(os.environ); env['PATH'] = ENVP
    ofile = os.path.join(wd, 'last_%s.out' % name)
    if A.dry:
        time.sleep(random.random() * 0.2)
        return 0, MOCK_ANSWER(prompt), ''
    if l['kind'] in ('codex', 'codexvals'):
        env.pop('OPENAI_API_KEY', None)
        if l['kind'] == 'codex': env['CODEX_HOME'] = l['home']
        c = [l['cmd']] + CODEX + ['-C', wd, '--output-last-message', ofile, '-']
        if os.path.exists(ofile): os.remove(ofile)
        p = subprocess.run(c, input=prompt, capture_output=True, text=True, timeout=timeout, env=env, cwd=wd)
        out = open(ofile).read() if os.path.exists(ofile) else ''
        return p.returncode, out, p.stderr[-3000:] + p.stdout[-1500:]
    if l['kind'] == 'claude':
        c = [l['cmd'], '-p', '--model', 'claude-opus-5-5', '--max-turns', '30', '--output-format', 'text']
        p = subprocess.run(c, input=prompt, capture_output=True, text=True, timeout=timeout, env=env, cwd=wd)
        return p.returncode, p.stdout, p.stderr[-3000:]
    if l['kind'] == 'agy':
        env['HOME'] = AGYHOME
        pr = prompt + '\n\nNOTE: no tools are available in this session. Do not run commands, code or search; reason by hand and follow the answer format exactly.'
        c = [l['cmd'], '--dangerously-skip-permissions', '--model', l['agy_model']] + (['--effort', 'high'] if 'neon' not in l['agy_model'] else []) + ['--print-timeout', '%ds' % timeout, '-p=' + pr]
        p = subprocess.run(c, capture_output=True, text=True, timeout=timeout + 60, env=env, cwd=wd)
        return p.returncode, p.stdout, p.stderr[-3000:]
    raise SystemExit('kind')

def MOCK_ANSWER(prompt):
    lean = "import Mathlib\nnamespace PA\n-- @@core\nnoncomputable abbrev answer : ℝ := 1\ntheorem statement : answer = 1 := by sorry\n-- @@nonvac\nexample : True := trivial\nend PA"
    return "===LEAN===\n%s\n===JSON===\n{\"own_answer\": \"1\", \"verdict\": \"correct\", \"faithful\": true, \"key_correct\": true, \"evidence\": \"mock\"}\n===END===" % lean

def call(item_dir, tag, prompt, fam_pref, avoid_fams=(), timeout=1800):
    """cached LLM call with failover; returns (text, lane) or (None, None). tag names the cache file."""
    cf_ = os.path.join(item_dir, tag + '.txt'); mf = os.path.join(item_dir, tag + '.meta.json')
    if os.path.exists(cf_) and os.path.getsize(cf_) > 0 and os.path.exists(mf):
        return open(cf_).read(), json.load(open(mf))['lane']
    order = []
    for f in fam_pref:
        order += [n for n in FAMLANES[f] if n not in order]
    order = [n for n in order if LANES[n]['fam'] not in avoid_fams]
    wd = os.path.abspath(os.path.join(item_dir, 'run_' + tag)); os.makedirs(wd, exist_ok=True)
    giveup = time.time() + 5400
    while time.time() < min(giveup, DEADLINE):
        tried = False
        for n in order:
            l = LANES[n]
            if not l['present'] or time.time() < l['dead_until']: continue
            tried = True
            t = time.time()
            with l['sem']:
                try:
                    rc, out, err = run_lane(n, prompt, timeout, wd)
                except subprocess.TimeoutExpired:
                    rc, out, err = 124, '', 'timeout'
                except Exception as e:
                    rc, out, err = 125, '', 'exc %s' % e
            with STATS: l['n_call'] += 1
            lim = bool(ERRPAT.search(err or '')) or (rc != 0 and bool(ERRPAT.search(out or '')))
            good = rc == 0 and out and ('===END===' in out or '"verdict"' in out)
            if good:
                with STATS: l['n_ok'] += 1; l['fails'] = 0
                open(cf_, 'w').write(out); json.dump(dict(lane=n, model=l['model'], seconds=int(time.time() - t), rc=rc), open(mf, 'w'))
                log(item_dir.split('/')[-1], tag, 'ok', n, '%ds' % (time.time() - t))
                return out, n
            with STATS:
                l['fails'] += 1
                if lim:
                    l['dead_until'] = time.time() + 900 * min(l['fails'], 4)
                    mm = re.search(r'resets (\d{1,2})(?::(\d\d))?\s*([ap]m)', (out or '') + (err or ''))
                    if mm:
                        hh = int(mm.group(1)) % 12 + (12 if mm.group(3) == 'pm' else 0); tt = time.localtime(); tg = time.mktime((tt.tm_year, tt.tm_mon, tt.tm_mday, hh, int(mm.group(2) or 0), 0, 0, 0, -1))
                        if tg < time.time(): tg += 86400
                        l['dead_until'] = tg + 120
                elif l['fails'] >= 4: l['dead_until'] = time.time() + 900
            log(item_dir.split('/')[-1], tag, 'FAIL', n, 'rc=%s lim=%s %ds %s' % (rc, lim, time.time() - t, (err or '')[-160:].replace('\n', ' ')))
            open(os.path.join(item_dir, tag + '.fail.log'), 'a').write('%s rc=%s lim=%s\n%s\n---\n' % (n, rc, lim, (err or '')[-1500:]))
        if not tried: time.sleep(60)
    return None, None

# ---------------- parsing ----------------
def parse(txt):
    lean = None; js = None
    m = re.search(r'===LEAN===\s*(.*?)\s*===JSON===', txt, re.S)
    if m:
        lean = m.group(1).strip()
        lean = re.sub(r'^```(?:lean4?|lean)?\s*\n', '', lean); lean = re.sub(r'\n```\s*$', '', lean)
    m = re.search(r'===JSON===\s*(.*?)\s*===END===', txt, re.S) or re.search(r'===JSON===\s*(.*)$', txt, re.S)
    body = m.group(1) if m else txt
    i = body.find('{'); j = body.rfind('}')
    if i >= 0 and j > i:
        try: js = json.loads(body[i:j + 1])
        except Exception:
            try: js = json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', body[i:j + 1]))
            except Exception: js = None
    return lean, js

# ---------------- compile ----------------
LEANCMD = None
def lean_cmd():
    global LEANCMD
    if LEANCMD is None:
        LEANCMD = ['lake', 'env', 'lean', '-j1']; LEANENV = None
        try:
            env = dict(os.environ, PATH=ENVP + ':' + HOME + '/.elan/bin')
            lp = subprocess.run(['lake', 'env', 'printenv', 'LEAN_PATH'], cwd=A.lean_project, capture_output=True, text=True, timeout=300, env=env).stdout.strip()
            lb = subprocess.run(['lake', 'env', 'which', 'lean'], cwd=A.lean_project, capture_output=True, text=True, timeout=300, env=env).stdout.strip()
            if lp and lb and os.path.exists(lb): LEANCMD = [lb, '-j1']; os.environ['AT4240_LEAN_PATH'] = lp
        except Exception: pass
        log('lean command', LEANCMD)
    return LEANCMD
CSEM = threading.Semaphore(A.compile_par)
def regions_of(lean):
    cur = None; out = []
    for ln in lean.split('\n'):
        m = re.match(r'\s*--\s*@@(\w+)', ln)
        if m: cur = m.group(1)
        out.append(cur or 'pre')
    return out  # region name per line (index = line-1)

def compile_lean(item_dir, tag, lean):
    f = os.path.join(item_dir, tag + '.lean'); open(f, 'w').write(lean + '\n')
    cache = os.path.join(item_dir, tag + '.compile.json')
    if os.path.exists(cache): return json.load(open(cache))
    reg = regions_of(lean)
    rep = dict(file=tag + '.lean', sha256=hashlib.sha256(lean.encode()).hexdigest(), errors=[], regions={}, forbidden=[])
    names = sorted(set(r for r in reg if r != 'pre'))
    if 'core' not in names:
        rep.update(ok=False, core_ok=False, summary='missing `-- @@core` marker'); return rep
    if re.search(r'native_decide|\baxiom\b|sorryAx|\bunsafe\b|implemented_by|extern', re.sub(r'--.*', '', lean)): rep['forbidden'] = ['native_decide/axiom/unsafe found']
    if A.dry:
        rep.update(ok=True, core_ok=True, summary='MOCK ok', regions={n: 'ok' for n in names}); json.dump(rep, open(cache, 'w')); return rep
    with CSEM:
        t = time.time()
        try:
            cmd = lean_cmd(); ev = dict(os.environ, PATH=ENVP + ':' + HOME + '/.elan/bin')
            if 'AT4240_LEAN_PATH' in os.environ: ev['LEAN_PATH'] = os.environ['AT4240_LEAN_PATH']
            p = subprocess.run(cmd + [os.path.abspath(f)], cwd=A.lean_project, capture_output=True, text=True, timeout=900, env=ev)
            out = p.stdout + p.stderr
        except subprocess.TimeoutExpired:
            rep.update(ok=False, core_ok=False, summary='compile timeout 900 s'); return rep
    blocks = re.split(r'\n(?=\S+:\d+:\d+: (?:error|warning|info))', out)
    st = {n: 'ok' for n in names}; sorries = {n: 0 for n in names}; errs = []
    for b in blocks:
        m = re.match(r'\S+:(\d+):\d+: (error|warning|info): (.*)', b, re.S)
        if not m: continue
        ln = int(m.group(1)); r = reg[ln - 1] if 0 < ln <= len(reg) else 'pre'
        r = 'core' if r == 'pre' else r
        if m.group(2) == 'error':
            errs.append('line %d [%s]: %s' % (ln, r, b.strip()[:700])); st[r] = 'error'
        elif "declaration uses 'sorry'" in b or 'declaration uses `sorry`' in b:
            sorries[r] = sorries.get(r, 0) + 1
    for n in names:
        if n != 'core' and sorries.get(n, 0) and st[n] == 'ok': st[n] = 'sorry'
    core_sorry = sorries.get('core', 0)
    core_ok = st['core'] == 'ok' and core_sorry == 1 and not rep['forbidden']
    others = ', '.join('%s=%s' % (k, v) for k, v in st.items() if k != 'core' and v != 'ok')
    rep.update(errors=errs[:30], regions=st, core_sorries=core_sorry, core_ok=core_ok, ok=all(v == 'ok' for v in st.values()) and core_ok, seconds=int(time.time() - t),
               summary=('core compiles with exactly 1 sorry (the statement)' if core_ok else 'core does NOT compile cleanly (errors=%d, sorries in core=%d%s)' % (len(errs), core_sorry, ', forbidden constructs' if rep['forbidden'] else '')) +
                       ('; other regions not ok: ' + others if others else '; all other regions ok'))
    json.dump(rep, open(cache, 'w'))
    return rep

# ---------------- item pipeline ----------------
def sha(s): return hashlib.sha256((s or '').encode()).hexdigest()[:16]

def verdict_of(j):
    v = (j or {}).get('verdict', 'unresolved')
    return v if isinstance(v, str) else 'unresolved'

def run_item(it, idx):
    kind = it['kind']; name = it['item']; d = os.path.join(A.out, name); os.makedirs(d, exist_ok=True)
    fin = os.path.join(d, 'final.json')
    if os.path.exists(fin): return json.load(open(fin))
    wf = FAMS[idx % 3]; rf = FAMS[(idx + 1) % 3]; af = FAMS[(idx + 2) % 3]
    block = P.orig_block(it) if kind == 'orig' else P.tmpl_block(it)
    wprompt = P.writer_orig(it) if kind == 'orig' else P.writer_tmpl(it)
    stages = []; t0 = time.time()
    def note(tag, lane): stages.append(dict(stage=tag, lane=lane, model=LANES[lane]['model'], family=LANES[lane]['fam']))
    txt, lane = call(d, 'w0', wprompt, [wf, rf, af])
    if txt is None: return dict(item=name, status='pending', reason='no writer lane available')
    note('w0', lane); lean, wj = parse(txt)
    def compile_loop(prefix, lean, wj, lane):
        rep = None
        for k in range(3):
            if not lean: rep = dict(ok=False, core_ok=False, errors=['no ===LEAN=== block in the answer'], regions={}, summary='no Lean file returned')
            else: rep = compile_lean(d, '%s_c%d' % (prefix, k), lean)
            if rep.get('core_ok') or k == 2: break
            fam = LANES[lane]['fam']
            txt, ln = call(d, '%s_fix%d' % (prefix, k + 1), P.fix_prompt(kind, block, lean or '', rep, wj), [fam] + [f for f in FAMS if f != fam])
            if txt is None: break
            note('%s_fix%d' % (prefix, k + 1), ln); l2, j2 = parse(txt); lane = ln
            if l2: lean = l2
            if j2: wj = j2
        return lean, wj, rep, lane
    lean, wj, rep, wlane = compile_loop('a', lean, wj, lane)
    wfam = LANES[wlane]['fam']
    rtxt, rlane = call(d, 'r1', P.reader_prompt(kind, block, lean or '', rep), [f for f in (rf, af, wf) if f != wfam], avoid_fams=(wfam,))
    if rtxt is None: return dict(item=name, status='pending', reason='no reader lane available (other family)')
    note('r1', rlane); _, rj = parse(rtxt); rj = rj or {}
    revised = False; reader_final = rj; rfam = LANES[rlane]['fam']
    need_rev = (rj.get('faithful') is False) or (verdict_of(rj) in ('vacuous', 'over_constrained') and rj.get('defect_location') in ('formalization', 'generator')) or (not rep.get('core_ok'))
    if need_rev:
        txt, ln = call(d, 'rev1', P.revise_prompt(kind, block, lean or '', rep, rj), [wfam, rfam, [f for f in FAMS if f not in (wfam, rfam)][0]])
        if txt is not None:
            note('rev1', ln); l2, j2 = parse(txt)
            if l2:
                lean2, wj2, rep2, wlane2 = compile_loop('b', l2, j2 or wj, ln)
                if rep2.get('core_ok') or not rep.get('core_ok'):
                    lean, wj, rep, wlane = lean2, wj2, rep2, wlane2; revised = True
                    wfam = LANES[wlane]['fam']
                    rtxt2, rlane2 = call(d, 'r2', P.reader_prompt(kind, block, lean, rep), [f for f in (rf, af, wf) if f != wfam], avoid_fams=(wfam,))
                    if rtxt2 is not None:
                        note('r2', rlane2); _, rj2 = parse(rtxt2); reader_final = rj2 or reader_final; rfam = LANES[rlane2]['fam']
    rescued = False
    if not rep.get('core_ok') and lean:
        # rescue: two more fix rounds from a different family; a statement that never compiles cannot be called correct
        pre_lean = lean
        lean3, wj3, rep3, wlane3 = compile_loop('z', lean, wj, [n for n in FAMLANES[[f for f in FAMS if f != wfam][0]] if LANES[n]['present']][0] if any(LANES[n]['present'] for n in FAMLANES[[f for f in FAMS if f != wfam][0]]) else wlane)
        if rep3.get('core_ok'):
            lean, wj, rep, wlane = lean3, wj3, rep3, wlane3; rescued = True; revised = True
            wfam = LANES[wlane]['fam']
            rtxt3, rlane3 = call(d, 'r3', P.reader_prompt(kind, block, lean, rep), [f for f in (rf, af, wf) if f != wfam], avoid_fams=(wfam,))
            if rtxt3 is not None:
                note('r3', rlane3); _, rj3 = parse(rtxt3); reader_final = rj3 or reader_final; rfam = LANES[rlane3]['fam']
    wv = verdict_of(wj); rv = verdict_of(reader_final)
    adj = None
    need_adj = rv in ('wrong_key', 'unresolved') or wv != rv
    if need_adj:
        afam = [f for f in FAMS if f not in (wfam, rfam)] + [rfam, wfam]
        atxt, alane = call(d, 'adj2' if rescued else 'adj', P.adjudicator_prompt(kind, block, lean or '', rep, wj or {}, reader_final), afam, timeout=2400)
        if atxt is not None:
            note('adj', alane); _, aj = parse(atxt); adj = aj or {}
    av = verdict_of(adj) if adj is not None else None
    if adj is not None:
        final_v = av if av in (wv, rv) else 'unresolved'
        if av == 'unresolved' and wv == rv: final_v = rv
    else:
        final_v = rv
    uncompiled_verdict = None
    if not rep.get('core_ok'):
        uncompiled_verdict = final_v; final_v = 'unresolved'
    skey = it.get('key') if kind == 'orig' else it['original']['key']
    res = dict(item=name, kind=kind, status='done', final_verdict=final_v, writer_verdict=wv, reader_verdict=rv, adjudicator_verdict=av, revised=revised, rescued=rescued, uncompiled_judgment=uncompiled_verdict,
               defect_location=(adj or reader_final).get('defect_location'), own_answers=dict(writer=(wj or {}).get('own_answer'), reader=reader_final.get('own_answer'), adjudicator=(adj or {}).get('own_answer')),
               stored_key=skey, compile=dict(core_ok=rep.get('core_ok'), ok=rep.get('ok'), summary=rep.get('summary'), regions=rep.get('regions'), sha256=rep.get('sha256'), seconds=rep.get('seconds')),
               instances_flagged=(adj or reader_final).get('instances_flagged') or [], fidelity_issues=reader_final.get('fidelity_issues'),
               evidence=dict(writer=(wj or {}).get('evidence'), reader=reader_final.get('evidence'), adjudicator=(adj or {}).get('evidence')),
               assumptions=(wj or {}).get('assumptions'), side_issues=list(dict.fromkeys(((wj or {}).get('side_issues') or []) + (reader_final.get('side_issues') or []) + ((adj or {}).get('side_issues') or []))),
               hashes=dict(source=it.get('source_sha') or sha(json.dumps(it.get('original'), sort_keys=True)), key=sha(str(skey)), lean=rep.get('sha256')),
               stages=stages, seconds=int(time.time() - t0), finished=time.strftime('%FT%T%z'))
    if kind == 'tmpl':
        res['instance_regions'] = {k: v for k, v in (rep.get('regions') or {}).items() if k.startswith(('inst_', 'key_'))}
        res['edge_notes'] = (wj or {}).get('edge_notes')
    open(os.path.join(d, 'lean_final.lean'), 'w').write((lean or '') + '\n')
    json.dump(res, open(fin, 'w'), indent=1)
    with LOGL:
        open(os.path.join(A.out, 'results.jsonl'), 'a').write(json.dumps(res) + '\n')
    return res

def main():
    os.makedirs(A.out, exist_ok=True)
    items = []
    for g in range(100): items.append(json.load(open('%s/tmpl/G%03d.json' % (A.pack, g))))
    ors = [json.load(open(A.pack + '/orig/' + fn)) for fn in os.listdir(A.pack + '/orig')]
    items += sorted(ors, key=lambda x: x['index'])
    if A.only:
        keep = set(A.only.split(',')); items = [i for i in items if i['item'] in keep]
    if A.skip_file:
        sk = set(open(A.skip_file).read().split()); items = [i for i in items if i['item'] not in sk]
    if A.limit: items = items[:A.limit]
    log('items', len(items), 'workers', A.workers, 'lanes present', [n for n, l in LANES.items() if l['present']])
    def prog():
        c = {}
        for fn in os.listdir(A.out):
            f = os.path.join(A.out, fn, 'final.json')
            if os.path.exists(f):
                v = json.load(open(f))['final_verdict']; c[v] = c.get(v, 0) + 1
        json.dump(dict(t=time.strftime('%FT%T%z'), done=sum(c.values()), verdicts=c, lanes={n: dict(calls=l['n_call'], ok=l['n_ok'], dead_until=l['dead_until']) for n, l in LANES.items()}), open(os.path.join(A.out, 'progress.json'), 'w'))
    with cf.ThreadPoolExecutor(A.workers) as ex:
        futs = {ex.submit(run_item, it, i): it['item'] for i, it in enumerate(items)}
        for fu in cf.as_completed(futs):
            try:
                r = fu.result(); log('ITEM', futs[fu], r.get('status'), r.get('final_verdict'), r.get('reason', ''))
            except Exception as e:
                import traceback; log('ITEM EXC', futs[fu], e, traceback.format_exc()[-800:])
            prog()
    prog(); log('DRIVER_DONE')
if A.compile:
    import tempfile
    d = tempfile.mkdtemp(); r = compile_lean(d, 'f', open(A.compile).read())
    print(r['summary']); print(json.dumps(r['regions'])); print('\n'.join(r['errors'][:12]))
else:
    main()
