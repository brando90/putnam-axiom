import json, sys, glob, importlib.util, os, collections, multiprocessing as mp
B='/workspace/pa-sanity-05dec/'; R=B+'exp04/expt_v1/results/snap_eval_04Dec2026/'
spec=importlib.util.spec_from_file_location('u',B+'p3/pa_task/utils.py'); U=importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
D=B+'p2/data/'
o=json.load(open(D+'Putnam-AXIOM_Variations_v4/original.json')); v=json.load(open(D+'Putnam-AXIOM_Variations_v4/test.json'))
ans=lambda s: U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(s)))
GO={f"{r['year']}_{r['id']}":ans(r['solution']) for r in o}
GV={(f"{r['year']}_{r['id']}",str(r['variation'])):ans(r['solution']) for r in v}
same={k for k in GO if GO[k]==GV[(k,'1')]}
def extract(text):
    try: return U.ground_truth_boxed_answer(text), 'boxed'
    except Exception: return U.get_generated_answer(text), 'fallback'
def work(path):
    rows=[json.loads(l) for l in open(path)]
    out=[]
    for r in rows:
        a,how=extract(r['output'])
        em=int(U.is_equiv(a,r['gold_answer']))
        eqo = int(U.is_equiv(a,GO[r['id']])) if r['split']=='variation' else None
        out.append(dict(id=r['id'],split=r['split'],em_stored=r['exact_match'],em_re=em,pred=a,how=how,eq_orig_gold=eqo,
             finish=r.get('finish_reason'),ntok=r.get('n_tokens'),same_ans=r['id'] in same))
    return os.path.basename(path), out
if __name__=='__main__':
    cells=sys.argv[1:]
    paths=[p for c in cells for p in sorted(glob.glob(R+c+'_seed*.jsonl'))]
    with mp.Pool(16) as pool: res=dict(pool.map(work,paths))
    json.dump(res,open(B+'out/regrade_'+'_'.join(cells)[:80]+'.json','w'))
    for c in cells:
        agg=collections.defaultdict(list)
        for p,rows in res.items():
            if not p.startswith(c+'_seed'): continue
            for r in rows: agg[r['split']].append(r)
        line={'cell':c}
        for s,rows in agg.items():
            n=len(rows); line[s]=round(100*sum(r['em_re'] for r in rows)/n,1)
            line[s+'_mismatch_stored']=sum(r['em_re']!=r['em_stored'] for r in rows)
            line[s+'_cap']=round(100*sum(r['finish']=='length' for r in rows)/n,1)
            line[s+'_fallback']=round(100*sum(r['how']=='fallback' for r in rows)/n,1)
            if s=='variation':
                sa=[r for r in rows if r['same_ans']]; da=[r for r in rows if not r['same_ans']]
                line['var_sameAns']=round(100*sum(r['em_re'] for r in sa)/len(sa),1)
                line['var_diffAns']=round(100*sum(r['em_re'] for r in da)/len(da),1)
                line['var_diffAns_predicts_ORIG_answer']=round(100*sum(r['eq_orig_gold'] for r in da)/len(da),1)
            else:
                sa=[r for r in rows if r['same_ans']]; da=[r for r in rows if not r['same_ans']]
                line['orig_on_sameAns_ids']=round(100*sum(r['em_re'] for r in sa)/len(sa),1)
                line['orig_on_diffAns_ids']=round(100*sum(r['em_re'] for r in da)/len(da),1)
        print(json.dumps(line))
