#!/usr/bin/env python3
"""Re-score experiment 02 raw outputs under legacy (Minerva-era) or v2 grader, optional key overrides.
usage: rescore.py --grader legacy|v2 [--keys keys.json] --out out.json
CPU only. No API calls."""
import argparse, gzip, json, sys, types, importlib.util, glob, os, multiprocessing as mp, re
R='<repo>/experiments/02_frontier_models_original_vs_variations_nov2026'
sys.modules['datasets']=types.SimpleNamespace(Dataset=object)
spec=importlib.util.spec_from_file_location('pau',R+'/code/pax_utils.py'); u=importlib.util.module_from_spec(spec); spec.loader.exec_module(u)
ap=argparse.ArgumentParser(); ap.add_argument('--grader',default='v2'); ap.add_argument('--keys',default=''); ap.add_argument('--out',required=True)
ap.add_argument('--models',default=''); ap.add_argument('--workers',type=int,default=4)
a=ap.parse_args()
TASKS={}
for l in gzip.open(R+'/data/tasks.jsonl.gz','rt'):
    t=json.loads(l); TASKS[t['key']]=t
OV=json.load(open(a.keys)) if a.keys else {}   # key -> corrected normalised? no: raw latex answer
NORM=u.normalize_final_answer if a.grader=='v2' else u.normalize_final_answer_minerva
EQ=u.is_equiv if a.grader=='v2' else u.is_equiv_minerva
def cut(out):
    i=out.find('Problem:')
    return out[:i] if i>=0 and '\\boxed' in out[:i] else out
def get_gen(text):
    return NORM(u.get_unnormalized_answer(text))
def score_one(rec):
    t=TASKS[rec['key']]
    raw = OV[rec['key']] if rec['key'] in OV else u.remove_boxed(u.last_boxed_only_string(t['solution']))
    ref=NORM(raw)
    out=cut(rec.get('output') or '')
    try:
        ans=NORM(u.remove_boxed(u.last_boxed_only_string(out))); box=True
    except Exception:
        ans=get_gen(out); box=False
    strict=bool(EQ(ans,ref)); relaxed=strict or (ans==ref and ans!='[invalidanswer]')
    return {'key':rec['key'],'set':rec['set'],'snapshot':rec['snapshot'],'matched100':rec['matched100'],'strict':strict,'relaxed':relaxed,'boxed':box,'answer':ans,'ref':ref}
if __name__=='__main__':
    res={}
    files=sorted(glob.glob(R+'/data/raw_outputs/*.jsonl.gz'))
    if a.models: files=[f for f in files if os.path.basename(f).split('.')[0] in a.models.split(',')]
    for f in files:
        name=os.path.basename(f).split('.')[0]
        recs={}
        for l in gzip.open(f,'rt'):
            try: r=json.loads(l)
            except Exception: continue
            if r.get('ok') and r['key'] in TASKS: recs[r['key']]=r
        with mp.Pool(a.workers) as p: rows=p.map(score_one,list(recs.values()),chunksize=8)
        res[name]={x['key']:x for x in rows}
        print(name,len(rows),flush=True)
    json.dump(res,open(a.out,'w'))
