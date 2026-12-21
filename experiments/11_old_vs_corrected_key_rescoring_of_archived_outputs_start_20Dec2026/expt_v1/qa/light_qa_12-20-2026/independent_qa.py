import csv,json,gzip,re,subprocess,random,importlib.util,importlib.metadata,sys,hashlib,copy,collections,statistics
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr,kendalltau
ROOT=Path('/Users/brandomiranda/putnam-axiom'); OUT=Path(__file__).resolve().parent
EXP=ROOT/'experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026'
R=EXP/'expt_v1/results'; F=ROOT/'experiments/02_frontier_models_original_vs_variations_nov2026'
A='9ce5bf2c32932a286de45682f19acbe1f99324dd'
def show(ref,path): return subprocess.check_output(['git','-C',str(ROOT),'show',f'{ref}:{path}'],text=True)
def gz(p):
 with gzip.open(p,'rt') as f: return [json.loads(x) for x in f if x.strip()]
def readcsv(p): return list(csv.DictReader(p.open()))
def norm(s): return ' '.join(s.split())
spec=importlib.util.spec_from_file_location('scorer',ROOT/'src/lm_evaluation_harness/tasks/putnam_axiom/utils.py'); u=importlib.util.module_from_spec(spec); spec.loader.exec_module(u)
def box(s):
 b=u.last_boxed_only_string(s)
 return u.remove_boxed(b) if b else None
T={x['key']:x for x in gz(F/'data/tasks.jsonl.gz')}
D={}
for k,path in [('orig','data/Putnam_AXIOM_Original_v3.json'),('var','data/Putnam-AXIOM_Variations_v4/test.json')]:
 D[k]=[json.loads(show(ref,path)) for ref in ['main',A]]
K1={'O:'+r['id']:r for r in D['orig'][1]}; K1.update({f'V:{i:03d}':r for i,r in enumerate(D['var'][1])})
K0={'O:'+r['id']:r for r in D['orig'][0]}; K0.update({f'V:{i:03d}':r for i,r in enumerate(D['var'][0])})
assert set(K0)==set(K1)==set(T)
assert all(T[k][f]==K0[k][f] for k in T for f in ['problem','solution'])
K2=copy.deepcopy(K1); patches=json.loads(show(A,'experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals/patches.json'))
for id,p in patches.items():
 if p['status']!='proposed_fix':continue
 for field in ['problem','solution']:
  for edit in p['patch'].get(field+'_edits',[]):
   assert edit['before'] in K2['O:'+id][field]
   K2['O:'+id][field]=K2['O:'+id][field].replace(edit['before'],edit['after'])
rows=readcsv(R/'slot_scores.csv'); summaries=readcsv(R/'model_summary.csv'); rank=json.loads((R/'rank_stability.json').read_text()); paired=json.loads((R/'paired_drop_matched100.json').read_text())
assert len(rows)==10154
assert len({(r['panel'],r['model'],r['key']) for r in rows})==len(rows)
meta={}
for K,data in [('K1',K1),('K2',K2)]:
 meta[K]={k:dict(text_same=int(norm(T[k]['problem'])==norm(data[k]['problem'])),key_changed=int(box(T[k]['solution'])!=box(data[k]['solution']))) for k in T}
 for r in rows:
  assert all(int(r[f'{f}_{K}'])==meta[K][r['key']][f] for f in ['text_same','key_changed']),r
counts={}
for K in meta:
 c={}
 for split,prefix in [('orig','orig'),('var','var')]:
  for matched in [False,True]:
   keys=[k for k,t in T.items() if t['set']==split and (not matched or (t['matched100'] if split=='orig' else int(k[2:])%5==0))]
   name=('matched_' if matched else '')+prefix
   c[name+'_key_changed']=sum(meta[K][k]['key_changed'] for k in keys)
   c[name+'_text_changed']=sum(1-meta[K][k]['text_same'] for k in keys)
 counts[K]=c
 assert c==rank['counts'][K],(c,rank['counts'][K])
# Independent aggregation, exact replay of documented bootstrap RNG ordering.
groups=collections.defaultdict(list)
for r in rows: groups[(r['panel'],r['model'],r['split'])].append(r)
rng=np.random.default_rng(20261220); mismatches=[]; computed=[]
for (panel,model,split),rs in sorted(groups.items()):
 s={'panel':panel,'model':model,'split':split,'thinking_effort':rs[0]['thinking_effort'],'n_slots':len(rs),'acc_K0_all_pct':round(100*statistics.mean(int(r['mv_K0']) for r in rs),2)}
 for K in ['K1','K2']:
  comp=[r for r in rs if int(r['text_same_'+K])]; old=np.array([int(r['mv_K0']) for r in comp]); new=np.array([int(r['mv_'+K]) for r in comp]); d=new-old
  b=d[rng.integers(len(d),size=(10000,len(d)))].mean(axis=1)*100
  vals=dict(n_text_changed_excluded=len(rs)-len(comp),n_comparable=len(comp),n_key_changed_comparable=sum(int(r['key_changed_'+K]) for r in comp),acc_old_on_comparable_pct=round(old.mean()*100,2),acc_new_on_comparable_pct=round(new.mean()*100,2),delta_pp=round(d.mean()*100,2),delta_ci95_lo=round(float(np.quantile(b,.025)),2),delta_ci95_hi=round(float(np.quantile(b,.975)),2),flips_fail_to_pass=int((d>0).sum()),flips_pass_to_fail=int((d<0).sum()))
  s.update({K+'_'+k:v for k,v in vals.items()})
 target=next(x for x in summaries if (x['panel'],x['model'],x['split'])==(panel,model,split))
 for k,v in s.items():
  if isinstance(v,(int,float)): assert float(target[k])==v,(model,k,target[k],v)
  else:assert target[k]==v
 computed.append(s)
for p in ['A_matched100','B_full']:
 for split in ['orig','var']:
  for K in ['K1','K2']:
   a=[x for x in computed if x['panel']==p and x['split']==split]; old=[x[K+'_acc_old_on_comparable_pct'] for x in a];new=[x[K+'_acc_new_on_comparable_pct'] for x in a]
   actual=dict(n_models=len(a),spearman=round(float(spearmanr(old,new).statistic),4),kendall=round(float(kendalltau(old,new).statistic),4),max_abs_delta_pp=max(abs(x[K+'_delta_pp']) for x in a),order_changed=sorted(range(len(a)),key=lambda i:-old[i])!=sorted(range(len(a)),key=lambda i:-new[i]))
   assert actual==rank['rank_stability'][f'{p}/{split}/{K}'],actual
vm=D['var'][0]; pairs=[(f"O:{vm[5*i]['year']}_{vm[5*i]['id']}",f'V:{5*i:03d}') for i in range(100)]
assert len(set(o for o,v in pairs))==100
assert set(o for o,v in pairs)=={k for k,t in T.items() if t['set']=='orig' and t['matched100']}
by={(r['model'],r['key']):r for r in rows if r['panel']=='A_matched100'}; models=sorted({m for m,k in by}); rng=np.random.default_rng(20261220); bias=[]
for K in ['K1','K2']:
 good=[(o,v) for o,v in pairs if meta[K][o]['text_same'] and meta[K][v]['text_same']];bad=[x for x in pairs if x not in good]
 assert len(good)==paired[K+'_pairs_both_comparable']==65
 for m in models:
  d0=np.array([int(by[m,o]['mv_K0'])-int(by[m,v]['mv_K0']) for o,v in good]);d1=np.array([int(by[m,o]['mv_'+K])-int(by[m,v]['mv_'+K]) for o,v in good]);idx=rng.integers(65,size=(10000,65))
  target=next(x for x in paired[K+'_per_model'] if x['model']==m)
  for label,d in [('old',d0),('new',d1)]:
   assert round(d.mean()*100,2)==target[f'drop_{label}_pp']
   assert [round(float(x),2) for x in np.quantile(d[idx].mean(axis=1)*100,[.025,.975])]==target[f'drop_{label}_ci95']
  if K=='K1':
   rec={'model':m,'old_drop_all100':100*statistics.mean(int(by[m,o]['mv_K0'])-int(by[m,v]['mv_K0']) for o,v in pairs),'old_drop_retained65':100*d0.mean(),'old_drop_excluded35':100*statistics.mean(int(by[m,o]['mv_K0'])-int(by[m,v]['mv_K0']) for o,v in bad),'new_drop_retained65':100*d1.mean(),'new_discordant_pairs':int((d1!=0).sum())}
   bias.append(rec)
# Reproduction of the thirty Experiment07 values.
e7=readcsv(next(ROOT.glob('experiments/07*/expt_v1/results/model_panel_replay.csv')))
for s in computed:
 if s['panel']=='A_matched100':assert s['acc_K0_all_pct']==float(next(x for x in e7 if x['slug']==s['model'])['mv_v2_'+s['split']+'_pct'])
cons=readcsv(R/'changed_keys_model_consensus.csv'); consensus={}
for r in cons:
 rs=[x for x in rows if x['panel']==r['panel'] and x['key']==r['key'] and int(x['eligible'])]
 assert len(rs)==int(r['n_models'])
 for K,field in [('K0','old'),('K1','K1'),('K2','K2')]: assert sum(int(x['mv_'+K]) for x in rs)==int(r['n_match_'+field])
for panel in ['A_matched100','B_full']:
 for K in ['K1','K2']:
  cs=[r for r in cons if r['panel']==panel and meta[K][r['key']]['text_same'] and meta[K][r['key']]['key_changed']]
  consensus[panel+'/'+K]={'n':len(cs),'draft_wins':sum(int(r['n_match_'+K])>int(r['n_match_old']) for r in cs),'ties':sum(int(r['n_match_'+K])==int(r['n_match_old']) for r in cs),'old_wins':sum(int(r['n_match_'+K])<int(r['n_match_old']) for r in cs),'zero_orig':[r['key'] for r in cs if r['key'].startswith('O:') and int(r['n_match_'+K])==int(r['n_match_old'])==0]}
 extra=[r['key'] for r in cons if r['panel']==panel and r['text_same_K1']=='1' and not meta['K1'][r['key']]['key_changed']]
 consensus[panel+'/K1_extras_in_union']=extra
# Per-model raw eligibility, identity and effort; random sampling is uniform over CSV rows.
raw={}; raw_meta=[]
for m in sorted({r['model'] for r in rows}):
 paths=list(ROOT.glob(f'experiments/02*/data/raw_outputs/{m}.jsonl.gz'))+list(ROOT.glob(f'experiments/03*/expt_v1/data/raw_outputs/{m}.jsonl.gz')); assert len(paths)==1
 logs=gz(paths[0]); selected={}
 for r in logs:
  if r['key'] not in selected or not selected[r['key']]['ok']:selected[r['key']]=r
 raw[m]=selected
 for r in [x for x in rows if x['model']==m]:
  rr=selected[r['key']];eligible=int(bool(rr['ok'] and not rr.get('tool_violation') and (rr.get('output') or '').strip())); assert int(r['eligible'])==eligible
  effort=rr.get('effort') or ('n/a (non-reasoning)' if m in ['gpt4o','qwen2math7b'] else 'default (unset)')
  assert r['model_id']==rr['model'] and r['thinking_effort']==effort,(m,r['key'])
 raw_meta.append({'model':m,'records':len(logs),'unique_keys':len(selected)})
sample=random.Random(20261221).sample(list(enumerate(rows,2)),60)
scored=[]
for n,(line,r) in enumerate(sample):
 rr=raw[r['model']][r['key']];text=rr.get('output') or '';pos=text.find('Problem:')
 if pos>=0 and '\\boxed' in text[:pos]: text=text[:pos]
 result={'line':line,'panel':r['panel'],'model':r['model'],'key':r['key'],'text_same_K1':int(r['text_same_K1']),'key_changed_K1':int(r['key_changed_K1'])}
 for K,data in [('K0',K0),('K1',K1)]:
  val=u.score_math_verify(text,data[r['key']]['solution'],require_boxed=True) if int(r['eligible']) else 0
  result[K+'_actual']=int(val);result[K+'_stored']=int(r['mv_'+K])
  if val!=int(r['mv_'+K]):mismatches.append(result.copy())
 scored.append(result)
 if (n+1)%10==0:print('scored',n+1,'of 60',flush=True)
(OUT/'sample_scores.json').write_text(json.dumps(scored,indent=2)+'\n')
evidence=dict(counts=counts,rows=len(rows),summary_rows=len(computed),classification_rows_checked=len(rows),summary_fields_checked=sum(len(x) for x in computed),bootstrap_summary_checks=88,paired_bootstrap_checks=60,score_sample_mismatches=mismatches,score_sample_eligible=sum(int(rows[x['line']-2]['eligible']) for x in scored),score_sample_direct_calls=2*sum(int(rows[x['line']-2]['eligible']) for x in scored),score_sample_eligibility_zero_comparisons=2*sum(not int(rows[x['line']-2]['eligible']) for x in scored),score_sample_changed=sum(x['key_changed_K1'] for x in scored),score_sample_excluded=sum(not x['text_same_K1'] for x in scored),consensus=consensus,selection_bias=bias,raw_metadata=raw_meta,packages={p:importlib.metadata.version(p) for p in ['numpy','sympy','scipy','math-verify','antlr4-python3-runtime']},file_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [R/'slot_scores.csv',R/'model_summary.csv',R/'rank_stability.json',R/'paired_drop_matched100.json',EXP/'results.md',R/'RESULTS_old_vs_corrected_rescoring.md']})
(OUT/'independent_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n'); print(json.dumps(evidence,indent=2))
