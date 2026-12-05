import json,glob,os,collections
R='/workspace/pa-sanity-05dec/pr8/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/snap_eval_04Dec2026/'
cells=sorted({os.path.basename(p).rsplit('_seed',1)[0] for p in glob.glob(R+'*_seed2.jsonl')})
rank=collections.Counter(); n=0; rows_out=[]
for c in cells:
  caps=[];accs=[]
  for s in (0,1,2):
    rr=[json.loads(l) for l in open(R+f'{c}_seed{s}.jsonl')]
    caps.append(sum(r['finish_reason']=='length' for r in rr)/2); accs.append(sum(r['exact_match'] for r in rr)/2)
  if min(caps)<20: continue  # only long-output (base-like) cells, where the cap matters
  n+=1; rank[caps.index(max(caps))]+=1
  rows_out.append((c,[round(x) for x in caps],accs))
for r in rows_out: print(r)
print('long-output cells',n,'seed with the MOST cap hits:',dict(rank))
