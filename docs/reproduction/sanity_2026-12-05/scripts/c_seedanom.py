import json,statistics as st,collections,sys
R='/workspace/pa-sanity-05dec/pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/snap_eval_04Dec2026/'
for c in sys.argv[1:]:
  for s in (0,1,2):
    rows=[json.loads(l) for l in open(R+f'{c}_seed{s}.jsonl')]
    for sp in ('original','variation'):
      rr=[r for r in rows if r['split']==sp]
      print(c,s,sp,'acc',sum(r['exact_match'] for r in rr),'cap',sum(r['finish_reason']=='length' for r in rr),'med_tok',st.median(r['n_tokens'] for r in rr),'fin',dict(collections.Counter(r['finish_reason'] for r in rr)), 'boxed',sum('\\boxed' in r['output'] for r in rr))
