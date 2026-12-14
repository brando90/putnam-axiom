import json,sys,numpy as np
EV=sys.argv[1]; A,B=sys.argv[2],sys.argv[3]
def load(c):
    d={}
    for s in (0,1,2):
        for l in open(f"{EV}/{c}_seed{s}.jsonl"):
            r=json.loads(l); d.setdefault((r["split"],r["id"]),[]).append(r["exact_match"])
    return d
a,b=load(A),load(B); out={}
for sp in ("original","variation"):
    ids=sorted(k for k in a if k[0]==sp and k in b)
    x=np.array([np.mean(a[k])-np.mean(b[k]) for k in ids])
    rng=np.random.default_rng(0); bs=[x[rng.integers(0,len(x),len(x))].mean() for _ in range(10000)]
    lo,hi=np.percentile(bs,[2.5,97.5]); out[sp]={"n":len(ids),"diff_pp":100*x.mean(),"ci95":[100*lo,100*hi]}
print(json.dumps({"A":A,"B":B,**out}))
