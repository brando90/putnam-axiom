import json,sys
R='/workspace/pa-sanity-05dec/pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/snap_eval_04Dec2026/'
def load(c,s): return {(r['split'],r['id']):r for r in map(json.loads,open(R+f'{c}_seed{s}.jsonl'))}
for a,b in [('base','A09_lr0-e1'),('baseT','A09_lr0-e1T'),('base','base'),('E14-base','E14H-base'),('E14G-base','E14T-base')]:
  for s in (0,1,2):
    try: A=load(a,s); Bc=load(b,s)
    except FileNotFoundError as e: print(a,b,s,'missing'); continue
    same=sum(A[k]['output']==Bc[k]['output'] for k in A); em=sum(A[k]['exact_match']==Bc[k]['exact_match'] for k in A)
    print(a,b,'seed',s,'identical_outputs',same,'/',len(A),'same_em',em, 'accA',sum(r['exact_match'] for r in A.values()),'accB',sum(r['exact_match'] for r in Bc.values()))
# seed spread for key cells
import statistics as st
for c in ['base','baseT','LC-convT','L14B-convT','E14T-ck800','E14T-base','LC-conv']:
  for sp in ('original','variation'):
    v=[sum(r['exact_match'] for r in map(json.loads,open(R+f'{c}_seed{s}.jsonl')) if r['split']==sp) for s in (0,1,2)]
    print(c,sp,v,'range',max(v)-min(v))
