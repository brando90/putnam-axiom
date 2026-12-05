import json, difflib, collections, sys
B='/workspace/pa-sanity-05dec/'
D=B+'p2/data/'
o=json.load(open(D+'Putnam-AXIOM_Variations_v4/original.json')); v=json.load(open(D+'Putnam-AXIOM_Variations_v4/test.json'))
P={f"{r['year']}_{r['id']}":r['problem'] for r in o}
V={f"{r['year']}_{r['id']}":r['problem'] for r in v if str(r['variation'])=='1'}
ratio={k:difflib.SequenceMatcher(None,P[k],V[k]).ratio() for k in P}
res=json.load(open(B+'out/'+sys.argv[1]))
for cell in sys.argv[2:]:
    acc=collections.defaultdict(lambda: collections.defaultdict(list))
    for p,rows in res.items():
        if not p.startswith(cell+'_seed'): continue
        for r in rows: acc[r['id']][r['split']].append(r)
    hi=[k for k in P if ratio[k]>=0.95]
    same=[k for k in hi if acc[k]['variation'][0]['same_ans']]
    f=lambda ks,s: round(100*sum(r['em_re'] for k in ks for r in acc[k][s])/max(1,sum(len(acc[k][s]) for k in ks)),1)
    print(cell,'n_hi',len(hi),'n_hi_sameAns',len(same),'orig_acc_on_those',f(same,'original'),'var_acc_on_those',f(same,'variation'))
    k='1970_A6'; print('  1970_A6 identical text: orig',[r['em_re'] for r in acc[k]['original']],'var',[r['em_re'] for r in acc[k]['variation']])
    for k in same[:6]:
        print('  ',k,round(ratio[k],3),'O',[r['em_re'] for r in acc[k]['original']],'V',[r['em_re'] for r in acc[k]['variation']], 'predsV',[r['pred'][:30] for r in acc[k]['variation']])
