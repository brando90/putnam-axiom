import json,random,importlib.util
B='/workspace/pa-sanity-05dec/'
R=B+'pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/snap_eval_04Dec2026/'
spec=importlib.util.spec_from_file_location('u',B+'p3/pa_task/utils.py'); U=importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
def ext(t):
    try: return U.ground_truth_boxed_answer(t),'boxed'
    except Exception: return U.get_generated_answer(t),'fallback'
rnd=random.Random(20261205)
picks=[]
def take(cell,split,cond,k):
    rows=[json.loads(l) for l in open(R+cell+'_seed0.jsonl')]
    rows=[r for r in rows if r['split']==split and cond(r)]
    for r in rnd.sample(rows,min(k,len(rows))): picks.append((cell,r))
take('LC-convT','original',lambda r:r['exact_match']==1,2); take('LC-convT','original',lambda r:r['exact_match']==0,2)
take('LC-convT','variation',lambda r:r['exact_match']==1,1); take('LC-convT','variation',lambda r:r['exact_match']==0,2)
take('baseT','original',lambda r:r['finish_reason']=='length',2); take('baseT','original',lambda r:r['exact_match']==1,1)
take('base','original',lambda r:r['finish_reason']=='stop' and r['exact_match']==0,2); take('base','variation',lambda r:r['exact_match']==1,1)
take('E14T-ck800','original',lambda r:r['exact_match']==1,1); take('E14T-ck800','variation',lambda r:r['exact_match']==0,1)
take('LC-conv','original',lambda r:r['exact_match']==0,2)
out=[]
for cell,r in picks:
    a,how=ext(r['output'])
    out.append(dict(cell=cell,split=r['split'],id=r['id'],finish=r['finish_reason'],ntok=r['n_tokens'],gold=r['gold_answer'],pred=a,how=how,em=r['exact_match'],tail=r['output'][-260:]))
# Eric P base (his own logged outputs, rep0)
E=[json.loads(l) for l in open(B+'p2/eric_ro/out/rep0_org.jsonl')]
o=json.load(open(B+'p2/data/Putnam-AXIOM_Variations_v4/original.json'))
for i in rnd.sample(range(len(E)),2):
    gold=U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(o[i]['solution'])))
    assert o[i]['problem'] in E[i]['prompt']
    a,how=ext(E[i]['output']); out.append(dict(cell='EricP-base-rep0',split='original',id=f"{o[i]['year']}_{o[i]['id']}",finish=E[i]['finish'],ntok=None,gold=gold,pred=a,how=how,em=int(U.is_equiv(a,gold)),tail=E[i]['output'][-260:]))
json.dump(out,open(B+'out/c4_handcheck_dump.json','w'),indent=1)
for i,x in enumerate(out): print(f"#{i+1} {x['cell']} {x['split']} {x['id']} fin={x['finish']} ntok={x['ntok']} gold={x['gold']!r} pred={x['pred']!r} via={x['how']} em={x['em']}\n   TAIL {x['tail']!r}")
