import json,glob,os
R='/workspace/pa-sanity-05dec/pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/snap_eval_04Dec2026/'
sig=['\\cos^2 \\left(\\frac{\\pi}{2n}','area is numerically equal to twice the perimeter','bisectors of the external angles','\\sum_{r=0}^{\\lfloor (n-1)/2 \\rfloor}']
for c in ['base','LC-e1','LC-e10','LC-conv','MC-conv','E14-base','E14-ck800','baseT','LC-convT','E14T-ck800']:
  n=0;hit=0;split={'original':0,'variation':0}
  for s in (0,1,2):
    for r in map(json.loads,open(R+f'{c}_seed{s}.jsonl')):
      n+=1
      if any(x in r['output'] for x in sig) and r['id'] not in ('1965_A1','1965_A2','1965_B1','1965_B3'): hit+=1; split[r['split']]+=1
  print(c,'outputs quoting a few-shot problem text:',hit,'/',n, split)
