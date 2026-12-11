import json,gzip,numpy as np
R='<repo>/experiments/02_frontier_models_original_vs_variations_nov2026'
T=[json.loads(l) for l in gzip.open(R+'/data/tasks.jsonl.gz','rt')]
m100=['O:1976_A3' if k=='O:1976_A4' else k for k in [t['key'] for t in T if t['set']=='orig' and t['matched100']]]
cls=json.load(open('r2_cls.json')); new=json.load(open('v2_r2keys.json')); leg=json.load(open('legacy.json'))
tc=lambda k:cls.get(k,{}).get('text_changed',False); kc=lambda k:cls.get(k,{}).get('key_changed',False)
clean=[i for i in range(100) if not tc(m100[i]) and not tc(f"V:{5*i:03d}")]
cat={'key_only_var':[i for i in clean if kc(f"V:{5*i:03d}")], 'untouched_var':[i for i in clean if not kc(f"V:{5*i:03d}")]}
print('snap1 variation rows: text changed',sum(tc(f"V:{5*i:03d}") for i in range(100)),'key changed',sum(kc(f"V:{5*i:03d}") for i in range(100)),'orig(100) text changed',sum(tc(k) for k in m100),'key changed',sum(kc(k) for k in m100),'clean pairs',len(clean),{k:len(v) for k,v in cat.items()})
def drop(res,idx):
    idx=[i for i in idx if m100[i] in res and f'V:{5*i:03d}' in res]
    return np.mean([(res[m100[i]]['strict'])*100-(res[f"V:{5*i:03d}"]['strict'])*100 for i in idx])
for m in new:

    ex=[i for i in range(100) if i not in clean]
    print(m,'clean n=%d drop legacy %.1f -> new %.1f | excluded n=%d drop legacy %.1f -> new %.1f'%(len(clean),drop(leg[m],clean),drop(new[m],clean),len(ex),drop(leg[m],ex),drop(new[m],ex)))
old=json.load(open('v2.json'))
print('--- decomposition on the 68 clean pairs: legacy -> v2 grader (old keys) -> v2 grader + corrected keys')
for m in new:
    print(m,'%.1f -> %.1f -> %.1f'%(drop(leg[m],clean),drop(old[m],clean),drop(new[m],clean)))
kk=cat['key_only_var']; print('key-only var rows (group idx):',kk)
for m in ('astra62','opus55'):
    print(m,[(i,int(leg[m][f"V:{5*i:03d}"]['strict']),int(new[m][f"V:{5*i:03d}"]['strict'])) for i in kk])
