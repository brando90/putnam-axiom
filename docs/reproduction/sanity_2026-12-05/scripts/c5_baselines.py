import json,random,importlib.util,collections
B='/workspace/pa-sanity-05dec/'
spec=importlib.util.spec_from_file_location('u',B+'p3/pa_task/utils.py'); U=importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
D=B+'p2/data/'
o=json.load(open(D+'Putnam-AXIOM_Variations_v4/original.json')); v=[r for r in json.load(open(D+'Putnam-AXIOM_Variations_v4/test.json')) if str(r['variation'])=='1']
ans=lambda s: U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(s)))
res={}
for name,rows in (('original',o),('variation',v)):
    G=[ans(r['solution']) for r in rows]
    sc=lambda outs: sum(U.process_results({'answer':g},[t])['exact_match'] for g,t in zip(G,outs))
    r={}
    r['empty']=sc(['']*len(G))
    r['problem_copy']=sc([x['problem'] for x in rows])
    for c in ['0','1','2','-1','\\frac{1}{2}','n','x','\\infty','[invalidanswer]']:
        r[f'const_boxed[{c}]']=sc([f'\\boxed{{{c}}}']*len(G))
    rnd=random.Random(0); sh=[]
    for t in range(20):
        perm=G[:]; rnd.shuffle(perm); sh.append(sc([f'\\boxed{{{p}}}' for p in perm]))
    r['shuffled_key_boxed_mean20']=sum(sh)/len(sh); r['shuffled_key_max']=max(sh)
    r['gold_boxed_selfcheck']=sc([f'\\boxed{{{g}}}' for g in G])
    r['gold_raw_solution']=sc([x['solution'] for x in rows])
    r['gold_only_in_reasoning_then_wrong_box']=sc([f'we get {g} hmm. \\boxed{{12345}}' for g in G])
    r['gold_unboxed_final_answer_line']=sc([f'Final Answer: The final answer is ${g}$. I hope it is correct.' for g in G])
    r['gold_truncated_box']=sc([f'\\boxed{{{g}' for g in G])
    res[name]=r
    res[name+'_gold_not_self_equiv']=[(x.get('year'),x['id'],g) for x,g in zip(rows,G) if not U.process_results({'answer':g},[f'\\boxed{{{g}}}'])['exact_match']]
    res[name+'_answer_type']=collections.Counter(x.get('answer_type') for x in rows)
print(json.dumps(res,indent=1))
json.dump(res,open(B+'out/c5_baselines.json','w'),indent=1)
