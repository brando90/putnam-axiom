import json, sys, difflib, collections, importlib.util, hashlib
sys.path.insert(0,'/workspace/pa-sanity-05dec/exp04/expt_v1/scripts')
from tokenizers import Tokenizer
B='/workspace/pa-sanity-05dec/'
D=B+'p2/data/'
spec=importlib.util.spec_from_file_location('u',B+'p3/pa_task/utils.py'); U=importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
import eval_generate as eg, eval_run_snap as ers
tr=json.load(open(D+'Putnam_AXIOM_Original_v3.json')); o=json.load(open(D+'Putnam-AXIOM_Variations_v4/original.json')); v=json.load(open(D+'Putnam-AXIOM_Variations_v4/test.json'))
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
out={'sha256':{k:sha(D+k) for k in ['Putnam_AXIOM_Original_v3.json','Putnam-AXIOM_Variations_v4/original.json','Putnam-AXIOM_Variations_v4/test.json']}}
tok=Tokenizer.from_file(B+'p3/tok/tokenizer.json')
tc=json.load(open(B+'p3/tok/tokenizer_config.json'))
out['tokenizer']={k:tc.get(k) for k in ['bos_token','eos_token','pad_token','add_bos_token','add_eos_token','padding_side','model_max_length']}
# training text = train_sft.prompt
import train_sft
texts=[train_sft.prompt(r) for r in tr]
lens=[len(tok.encode(t).ids)+1 for t in texts]  # +1 BOS
over=[(r['id'],l) for r,l in zip(tr,lens) if l>2003]
oid=[f"{r['year']}_{r['id']}" for r in o]
out['train_len']={'n':len(lens),'max':max(lens),'median':sorted(lens)[len(lens)//2],'n_over_2003':len(over),'over':over,'matched_over':[x for x in over if x[0] in set(oid)]}
out['train_example_repr']=repr(texts[0])
T={r['id']:r for r in tr}
# variations
V1=[r for r in v if str(r['variation'])=='1']
Ov={f"{r['year']}_{r['id']}":r for r in o}
ans=lambda s: U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(s)))
res=collections.defaultdict(list)
trainprobs={r['problem'].strip():r['id'] for r in tr}
for r in v:
    k=f"{r['year']}_{r['id']}"; snap=str(r['variation'])
    O=Ov[k]
    same_p = r['problem'].strip()==O['problem'].strip()
    try: ga=ans(r['solution']); go=ans(O['solution'])
    except Exception as e: ga=go=None
    same_a = ga==go
    ratio=difflib.SequenceMatcher(None,O['problem'],r['problem']).ratio()
    in_train = trainprobs.get(r['problem'].strip())
    res[snap].append(dict(id=k,same_problem=same_p,same_answer_str=same_a,ratio=ratio,verbatim_in_train=in_train,ga=ga,go=go))
summ={}
for s,rows in sorted(res.items()):
    rat=sorted(x['ratio'] for x in rows)
    summ[s]={'n':len(rows),'identical_problem_to_original':sum(x['same_problem'] for x in rows),'identical_normalized_answer':sum(x['same_answer_str'] for x in rows),
      'ratio_median':round(rat[len(rat)//2],3),'ratio_max':round(rat[-1],3),'n_ratio_ge_0.95':sum(x>=0.95 for x in rat),
      'verbatim_train_copies':[(x['id'],x['verbatim_in_train']) for x in rows if x['verbatim_in_train']],
      'same_answer_ids':[x['id'] for x in rows if x['same_answer_str']]}
out['variations']=summ
# near-dup variation vs ANY train problem (snapshot 1) - best ratio
best=[]
trp=[(r['id'],r['problem']) for r in tr]
for x,r in zip(res['1'],V1):
    b=max(((difflib.SequenceMatcher(None,r['problem'],p).quick_ratio(),i) for i,p in trp))
    best.append((x['id'],round(b[0],3),b[1]))
out['var1_best_train_quickratio_top5']=sorted(best,key=lambda t:-t[1])[:5]
out['var1_best_train_match_is_own_original']=sum(b[2]==b[0] for b in best)
# few-shot overlap
fs=U.list_fewshot_samples()
fsm=[]
for i,s in enumerate(fs):
    hits=[(r['id'], round(difflib.SequenceMatcher(None,s['problem'],r['problem']).ratio(),3)) for r in tr]
    h=max(hits,key=lambda t:t[1]); fsm.append({'shot':i,'best_train':h,'in_scored100':h[0] in set(oid)})
out['fewshot_vs_train']=fsm
# diff sample
samp=[]
for k in ['1938_1', oid[37], oid[71]]:
    O=Ov[k]; Vr=[r for r in V1 if f"{r['year']}_{r['id']}"==k][0]
    samp.append({'id':k,'orig':O['problem'][:400],'var1':Vr['problem'][:400],'gold_orig':ans(O['solution']),'gold_var1':ans(Vr['solution'])})
out['diff_sample']=samp
# prompts per format
p0=o[0]['problem']; samples=eg.load_fewshot() if False else fs
out['prompts']={'eric_train':repr(ers.eric_train_prompt(p0)),'harness_ours':repr(eg.build_prompt(p0,fs)[:600]+' ... '+eg.build_prompt(p0,fs)[-300:]),
  'harness_exact':repr(ers.harness_exact_prompt(p0,fs)[:600]+' ... '+ers.harness_exact_prompt(p0,fs)[-300:])}
ep=json.loads(open(B+'p2/eric_ro/out/rep0_org.jsonl').readline())['prompt']
out['prompts']['eric_P_logged']=repr(ep)
out['prompts']['eric_P_eq_desc_plus_doc']= ep == ("Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \nFinal Answer: The final answer is $\\boxed{answer}$."+U.doc_to_text({'problem':p0}))
# train text vs eric_train prompt prefix check
out['eric_train_prompt_is_prefix_of_train_text']=sum(train_sft.prompt(T[k]).startswith(ers.eric_train_prompt(T[k]['problem'])) for k in oid)
json.dump(out,open(B+'out/c1_data.json','w'),indent=1)
print(json.dumps({k:out[k] for k in ['sha256','tokenizer','train_len','variations','var1_best_train_quickratio_top5','var1_best_train_match_is_own_original','fewshot_vs_train','eric_train_prompt_is_prefix_of_train_text']},indent=1)[:9000])
