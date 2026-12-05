import json,difflib,statistics as st,sys
D='p2/data/'; R='exp04/expt_v1/results/snap_eval_04Dec2026/'
o=json.load(open(D+'Putnam-AXIOM_Variations_v4/original.json'))
S={f"{r['year']}_{r['id']}":r['solution'] for r in o}
for cell in sys.argv[1:]:
  try: rows=[json.loads(l) for s in (0,1,2) for l in open(R+f'{cell}_seed{s}.jsonl')]
  except FileNotFoundError: print(cell,'missing'); continue
  res={}
  for sp in ('original','variation'):
    rr=[r for r in rows if r['split']==sp]
    rat=[difflib.SequenceMatcher(None,r['output'].strip()[:3000],S[r['id']].strip()[:3000]).ratio() for r in rr]
    hi=[x>=0.8 for x in rat]
    res[sp]=dict(med_sim=round(st.median(rat),3), frac_recite_ge0_8=round(sum(hi)/len(rat),3),
       acc_recited=round(sum(r['exact_match'] for r,h in zip(rr,hi) if h)/max(1,sum(hi)),2),
       acc_not=round(sum(r['exact_match'] for r,h in zip(rr,hi) if not h)/max(1,len(hi)-sum(hi)),2))
  print(cell,json.dumps(res),flush=True)
