import json,glob,os,gzip,collections,sys
X='/workspace/pa-sanity-05dec/pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/'
bad=[];stats=collections.Counter();notes=[]
files=sorted(glob.glob(X+'**/*',recursive=True))
for p in files:
    if os.path.isdir(p): continue
    rel=p[len(X):]
    if p.endswith('.json'):
        try: json.load(open(p)); stats['json_ok']+=1
        except Exception as e: bad.append((rel,'invalid JSON: '+str(e)[:80]))
    elif p.endswith('.jsonl') or p.endswith('.jsonl.gz'):
        op=gzip.open if p.endswith('.gz') else open
        try: lines=op(p,'rt').read().split('\n')
        except Exception as e: bad.append((rel,'unreadable '+str(e)[:60])); continue
        if lines and lines[-1]=='': lines=lines[:-1]
        else: notes.append((rel,'no trailing newline'))
        rows=[]
        for i,l in enumerate(lines):
            try: rows.append(json.loads(l))
            except Exception: bad.append((rel,f'invalid JSON line {i+1}/{len(lines)}')); break
        stats['jsonl']+=1
        if 'snap_eval' in rel and '_seed' in rel:
            c=collections.Counter(r.get('split') for r in rows); ids=collections.Counter((r.get('split'),r.get('id')) for r in rows)
            dup=[k for k,v in ids.items() if v>1]
            if c!={'original':100,'variation':100} or dup: bad.append((rel,f'rows {dict(c)} dups {len(dup)}'))
            else: stats['seedfile_ok']+=1
        elif 'a09_probe' in rel:
            if len(rows)!=200: bad.append((rel,f'probe rows {len(rows)} != 200'))
            else: stats['probe_ok']+=1
        else: notes.append((rel,f'{len(rows)} rows (no expected count rule)'))
    elif p.endswith('.tmp'): bad.append((rel,'.tmp partial file committed'))
# summaries vs seed files
for s in glob.glob(X+'expt_v1/results/snap_eval_04Dec2026/*_summary.json'):
    cell=os.path.basename(s)[:-13]; d=json.load(open(s))
    for seed,cnt in d.get('seeds',{}).items():
        f=X+f'expt_v1/results/snap_eval_04Dec2026/{cell}_seed{seed}.jsonl'
        if not os.path.exists(f): bad.append((os.path.basename(s),f'seed {seed} file missing')); continue
        rows=[json.loads(l) for l in open(f) if l.strip()]
        rc={sp:sum(r['exact_match'] for r in rows if r['split']==sp) for sp in ('original','variation')}
        if rc!=cnt: bad.append((os.path.basename(s),f'seed {seed} summary {cnt} != recomputed {rc}'))
        else: stats['summary_match']+=1
print(json.dumps({'n_files':len(files),'stats':stats,'bad':bad,'notes':notes[:40]},indent=1))
json.dump({'stats':stats,'bad':bad,'notes':notes},open('out/c6_files.json','w'),indent=1)
