import json,os
R='/workspace/pa-sanity-05dec/pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/snap_eval_04Dec2026/'
def acc(c):
    p=R+c+'_summary.json'
    if not os.path.exists(p): return None
    s=json.load(open(p))['seeds']; n=len(s)
    return (round(sum(v['original'] for v in s.values())/n,1), round(sum(v['variation'] for v in s.values())/n,1))
for fam,base,eps in [('LC','base',['e1','e2','e3','e4','e5','e6','e7','e8','e10','conv']),('MC','base',['e1','e2','e3','e4','e5','e6','e7','e8','e10','conv']),('L14B','E14-base',['e1','e2','e3','e4','e5','e6','e7','e8','e10','conv']),('L15B','B15-base',['e1','e2','e3','e4','e5','e6','e7','e8','e10','conv'])]:
    for suf,lab in (('T','train-template'),('','4-shot harness')):
        b=acc(base+suf) if base!='E14-base' else acc('E14T-base' if suf=='T' else 'E14-base')
        print(fam,lab,'base',b,' '.join(f"{e}:{acc(fam+'-'+e+suf)}" for e in eps))
