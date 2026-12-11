import json,gzip,sys,importlib.util,types
R='<repo>/experiments/02_frontier_models_original_vs_variations_nov2026'
spec=importlib.util.spec_from_file_location('cpb',R+'/code/compute_paired_bootstrap.py'); cpb=importlib.util.module_from_spec(spec); spec.loader.exec_module(cpb)
T=[json.loads(l) for l in gzip.open(R+'/data/tasks.jsonl.gz','rt')]
m100=[t['key'] for t in T if t['set']=='orig' and t['matched100']]
m100_fix=['O:1976_A3' if k=='O:1976_A4' else k for k in m100]
print('group48 key in m100:', [k for k in m100 if '1976' in k], 'idx',[i for i,k in enumerate(m100) if '1976' in k])
cls=json.load(open('r2_cls.json'))
new=json.load(open(sys.argv[1])); old=json.load(open('v2.json')); leg=json.load(open('legacy.json'))
def S(res,m): return {k:bool(r['strict']) for k,r in res[m].items()}
out={}
for m in new:
    a=S(leg,m); b=S(old,m); c=S(new,m)
    row={}
    for name,rows in (('legacy',a),('v2_oldkeys',b),('v2_newkeys',c)):
        st=cpb.compute_paired_stats(m100,rows,[1],n_boot=4000,seed=0)
        row[name]=dict(orig100=st['orig_100'],var1=st['var'],drop=st['paired_drop'],ci=[round(st['ci_lo'],1),round(st['ci_hi'],1)],b=st['mcnemar']['b_orig_only'],c=st['mcnemar']['c_var_only'])
    st=cpb.compute_paired_stats(m100_fix,c,[1],n_boot=4000,seed=0)
    row['v2_newkeys_fixpair']=dict(orig100=st['orig_100'],var1=st['var'],drop=st['paired_drop'],ci=[round(st['ci_lo'],1),round(st['ci_hi'],1)],b=st['mcnemar']['b_orig_only'],c=st['mcnemar']['c_var_only'],p=st['mcnemar']['p_val'])
    # 5-snapshot mean
    st5=cpb.compute_paired_stats(m100_fix,c,[1,2,3,4,5],n_boot=4000,seed=0); row['v2_newkeys_fixpair_5snap']=dict(orig100=st5['orig_100'],var5=st5['var'],drop=st5['paired_drop'],ci=[round(st5['ci_lo'],1),round(st5['ci_hi'],1)])
    # clean pairs: drop pairs where original or snap-1 variation text changed
    keep=[i for i,k in enumerate(m100_fix) if not cls.get(k,{}).get('text_changed') and not cls.get(f"V:{5*i:03d}",{}).get('text_changed')]
    import numpy as np
    d=[(100.0 if c.get(m100_fix[i],False) else 0.0)-(100.0 if c.get(f"V:{5*i:03d}",False) else 0.0) for i in keep]
    rng=np.random.default_rng(0); idx=rng.integers(0,len(d),size=(4000,len(d))); bm=np.array(d)[idx].mean(axis=1)
    row['clean_pairs']=dict(n=len(keep),drop=float(np.mean(d)),ci=[round(float(np.percentile(bm,2.5)),1),round(float(np.percentile(bm,97.5)),1)])
    row['orig_all']=[sum(v for k,v in a.items() if k.startswith('O:')),sum(v for k,v in b.items() if k.startswith('O:')),sum(v for k,v in c.items() if k.startswith('O:'))]
    row['var_all']=[sum(v for k,v in a.items() if k.startswith('V:')),sum(v for k,v in b.items() if k.startswith('V:')),sum(v for k,v in c.items() if k.startswith('V:'))]
    flagged=[25,60,85,165,170,195,240,310,335,405,455,495]
    row['flagged12_snap1']={'legacy':sum(a.get(f'V:{i:03d}',0) for i in flagged),'v2_newkeys':sum(c.get(f'V:{i:03d}',0) for i in flagged)}
    out[m]=row
json.dump(out,open(sys.argv[2],'w'),indent=1)
for m,r in out.items(): print(m,json.dumps(r)[:900],'\n')
