#!/usr/bin/env python3
"""Independent offline Experiment 11 post-fix verification, 12-28-2026.
Only writes beneath /tmp/pa_exp11_postfix_qa_1228. Statistical analyses are
independent implementations; only the specified scorer and proposal applicator
are reused. Seed order is retained to enable exact bootstrap comparisons.
"""
import collections,csv,gzip,hashlib,importlib.util,importlib.metadata,json,os,random,re,statistics,subprocess,sys,time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr,kendalltau
sys.dont_write_bytecode=True
ROOT=Path('/Users/brandomiranda/putnam-axiom')
OUT=Path('/tmp/pa_exp11_postfix_qa_1228')
EXP=ROOT/'experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026'
RES=EXP/'expt_v1/results'
checks=collections.defaultdict(lambda:{'cells':0,'mismatches':[]})
summary={'as_of':'12-28-2026','tier':'1 model, 1 stage','checks':checks}
start=time.monotonic()
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(ROOT),*args],text=True)
def blob(ref,path):return git('show',f'{ref}:{path}')
def ck(section,identity,a,b):
 checks[section]['cells']+=1
 same=abs(float(a)-float(b))<1e-8 if isinstance(a,(int,float)) and not isinstance(a,bool) else a==b
 if not same:checks[section]['mismatches'].append({'at':str(identity),'computed':a,'stored':b})
def compare(section,a,b,path=''):
 if isinstance(a,dict) and isinstance(b,dict):
  ck(section,path+'/fields',sorted(a),sorted(b))
  for k in a.keys()&b.keys():compare(section,a[k],b[k],path+'/'+k)
 elif isinstance(a,list) and isinstance(b,list):
  ck(section,path+'/length',len(a),len(b))
  for i,(x,y) in enumerate(zip(a,b)):compare(section,x,y,path+f'/{i}')
 else:ck(section,path,a,b)
def read_csv(p):
 with p.open() as h:return list(csv.DictReader(h))
def gz(p):
 with gzip.open(p,'rt') as h:return [json.loads(s) for s in h if s.strip()]
def box(s):
 starts=list(re.finditer(r'\\boxed\{',s))
 if not starts:return None
 start=starts[-1].end();level=1
 for i in range(start,len(s)):
  if s[i]=='{':level+=1
  elif s[i]=='}':level-=1
  if level==0:return s[start:i]
 raise ValueError('unclosed reference box')
def norm(s):return ' '.join(s.split())
def pct(x):return round(float(np.mean(x))*100,2)
def ci(x):return [round(float(v),2) for v in np.quantile(x,[.025,.975])]
def save(): (OUT/'verify_exp11_postfix.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
summary['commit']=git('rev-parse','0c4e988').strip();summary['audit_commit']=git('rev-parse','9ce5bf2').strip()
summary['git_status_before']=git('status','--porcelain=v1')
ck('provenance','HEAD',git('rev-parse','HEAD').strip(),summary['commit'])
summary['versions']={p:importlib.metadata.version(p) for p in ['numpy','sympy','scipy','math-verify','antlr4-python3-runtime']}
summary['python']=sys.version
paths=['data/Putnam_AXIOM_Original_v3.json','data/Putnam-AXIOM_Variations_v4/test.json']
datasets={k:[json.loads(blob(ref,p)) for p in paths] for k,ref in [('K0','0c4e988'),('K1','9ce5bf2')]}
patch_dir=OUT/'k2_proposals';patch_dir.mkdir(exist_ok=True)
proposal='experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals'
for name in ['apply_proposals_dryrun.py','patches.json']:(patch_dir/name).write_text(blob('9ce5bf2',f'{proposal}/{name}'))
(patch_dir/'audit_originals.json').write_text(json.dumps(datasets['K1'][0]))
applied=subprocess.run([sys.executable,str(patch_dir/'apply_proposals_dryrun.py'),'--data',str(patch_dir/'audit_originals.json'),'--out',str(patch_dir/'patched_originals.json')],capture_output=True,text=True,check=True)
(patch_dir/'apply_log.txt').write_text(applied.stdout+applied.stderr)
datasets['K2']=[json.loads((patch_dir/'patched_originals.json').read_text()),datasets['K1'][1]]
keys={K:{**{'O:'+x['id']:x for x in ds[0]},**{f'V:{i:03d}':x for i,x in enumerate(ds[1])}} for K,ds in datasets.items()}
front=ROOT/'experiments/02_frontier_models_original_vs_variations_nov2026'
ext=ROOT/'experiments/03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/expt_v1'
tasks={r['key']:r for r in gz(front/'data/tasks.jsonl.gz')}
ck('provenance','task_count',len(tasks),1022)
for k,t in tasks.items():
 for field in ['problem','solution']:ck('archive_vs_released',k+'/'+field,t[field],keys['K0'][k][field])
for p in paths:ck('provenance','original_pin/'+p,blob('9cf2872',p),blob('0c4e988',p))
meta={k:{K:{'key_changed':box(keys[K][k]['solution'])!=box(keys['K0'][k]['solution']),'text_same':norm(keys[K][k]['problem'])==norm(keys['K0'][k]['problem'])} for K in ['K1','K2']} for k in keys['K0']}
orig=[k for k in keys['K0'] if k.startswith('O:')];var=[k for k in keys['K0'] if k.startswith('V:')]
matched_o=[k for k in orig if tasks[k]['matched100']]
matched_v=[k for k in var if int(datasets['K0'][1][int(k[2:])]['variation'])==1]
ck('provenance','matched_orig',len(matched_o),100);ck('provenance','matched_var',len(matched_v),100)
count_detail={};count_rank={}
for K in ['K1','K2']:
 count_detail[K]={};cr={}
 for label,scope in [('orig',orig),('var',var),('matched_orig',matched_o),('matched_var',matched_v)]:
  changed={k for k in scope if meta[k][K]['key_changed']};text={k for k in scope if not meta[k][K]['text_same']}
  count_detail[K][label]={'items':len(scope),'key_changed':len(changed),'text_changed':len(text),'both_changed':len(changed&text),'key_changed_comparable':len(changed-text),'comparable':len(scope)-len(text)}
  cr[label+'_key_changed']=len(changed);cr[label+'_text_changed']=len(text)
 count_rank[K]=cr
summary['key_counts']=count_detail
slots=read_csv(RES/'slot_scores.csv');strings={'panel','model','model_id','thinking_effort','split','key'}
for r in slots:
 for f in r:
  if f not in strings:r[f]=int(r[f])
by=collections.defaultdict(list)
for r in slots:
 by[r['panel'],r['model'],r['split']].append(r)
 for K in ['K1','K2']:
  for f in ['key_changed','text_same']:ck('slot_classification',f"{r['panel']}/{r['model']}/{r['key']}/{f}_{K}",r[f+'_'+K],int(meta[r['key']][K][f]))
ck('slot_classification','total',len(slots),10154)
ck('slot_classification','unique_slots',len({(r['panel'],r['model'],r['key']) for r in slots}),len(slots))
# Independent summary reconstruction; all bootstrap calls in declared seed order.
rng=np.random.default_rng(20261220);computed=[]
for (panel,model,split),rs in sorted(by.items()):
 row={'panel':panel,'model':model,'thinking_effort':rs[0]['thinking_effort'],'split':split,'n_slots':len(rs),'acc_K0_all_pct':pct([r['mv_K0'] for r in rs])}
 for K in ['K1','K2']:
  ok=[r for r in rs if meta[r['key']][K]['text_same']]
  old=np.asarray([r['mv_K0'] for r in ok],dtype=float);new=np.asarray([r['mv_'+K] for r in ok],dtype=float);diff=new-old
  draws=rng.integers(len(ok),size=(10000,len(ok)));lo,hi=ci(diff[draws].mean(axis=1)*100)
  vals={'n_text_changed_excluded':len(rs)-len(ok),'n_comparable':len(ok),'n_key_changed_comparable':sum(meta[r['key']][K]['key_changed'] for r in ok),'acc_old_on_comparable_pct':pct(old),'acc_new_on_comparable_pct':pct(new),'delta_pp':pct(diff),'delta_ci95_lo':lo,'delta_ci95_hi':hi,'flips_fail_to_pass':int(sum(diff>0)),'flips_pass_to_fail':int(sum(diff<0))}
  row.update({K+'_'+f:v for f,v in vals.items()})
 computed.append(row)
stored=read_csv(RES/'model_summary.csv')
for r in stored:
 for f in r:
  if f not in strings:r[f]=float(r[f])
compare('model_summary',computed,stored);summary['model_summary_recomputed']=computed
# Reconstruct template identity from pinned data and ratio bootstrap.
cluster={f'V:{i:03d}':f"{v['year']}_{v['id']}" for i,v in enumerate(datasets['K0'][1])}
for i in range(100):ck('template_identity',str(i),len({cluster[f'V:{j:03d}'] for j in range(i*5,i*5+5)}),1)
rng=np.random.default_rng(20261220);cl=[]
for (panel,model,split),rs in sorted(by.items()):
 if panel!='B_full':continue
 for K in ['K1','K2']:
  groups={}
  for r in rs:
   if not meta[r['key']][K]['text_same']:continue
   g=cluster.get(r['key'],r['key']);groups.setdefault(g,[]).append(r['mv_'+K]-r['mv_K0'])
  sums=np.array([sum(v) for v in groups.values()],dtype=float);ns=np.array([len(v) for v in groups.values()],dtype=float)
  draws=rng.integers(len(groups),size=(10000,len(groups)));lo,hi=ci(100*np.sum(sums[draws],axis=1)/np.sum(ns[draws],axis=1))
  cl.append({'model':model,'split':split,'key_set':K,'n_slots':int(ns.sum()),'n_clusters':len(groups),'delta_pp':round(float(100*sums.sum()/ns.sum()),2),'cluster_ci95_lo':lo,'cluster_ci95_hi':hi})
stored=read_csv(RES/'cluster_bootstrap_full.csv')
for r in stored:
 for f in r:
  if f not in ['model','split','key_set']:r[f]=float(r[f])
compare('cluster_bootstrap_full',cl,stored);summary['cluster_bootstrap_recomputed']=cl
rank={}
for panel in ['A_matched100','B_full']:
 for split in ['orig','var']:
  for K in ['K1','K2']:
   rs=[r for r in computed if r['panel']==panel and r['split']==split]
   old=[r[K+'_acc_old_on_comparable_pct'] for r in rs];new=[r[K+'_acc_new_on_comparable_pct'] for r in rs]
   order=lambda field:[r['model'] for r in sorted(rs,key=lambda r:-r[K+field])]
   rank[f'{panel}/{split}/{K}']={'n_models':len(rs),'spearman':round(float(spearmanr(old,new).statistic),4),'kendall':round(float(kendalltau(old,new).statistic),4),'max_abs_delta_pp':round(max(abs(r[K+'_delta_pp']) for r in rs),2),'order_changed':order('_acc_old_on_comparable_pct')!=order('_acc_new_on_comparable_pct')}
stored=json.loads((RES/'rank_stability.json').read_text())
compare('rank_counts',count_rank,stored['counts']);compare('rank_stability',rank,stored['rank_stability']);summary['rank_recomputed']=rank
summary['stored_rank_provenance']={k:stored[k] for k in ['main_sha','audit_sha']}
ck('provenance','rank_audit_pin',stored['audit_sha'],summary['audit_commit'])
per_item=collections.defaultdict(list)
for r in slots:
 if r['eligible']:per_item[r['panel'],r['key']].append(r)
cons={};cons_rows=[]
for panel in ['A_matched100','B_full']:
 for K in ['K1','K2']:
  counts=[]
  for (p,k),rs in per_item.items():
   if p!=panel or not all(meta[k][K].values()):continue
   a=sum(r['mv_K0'] for r in rs);b=sum(r['mv_'+K] for r in rs);counts.append((k,a,b))
   cons_rows.append({'panel':panel,'key_set':K,'key':k,'n_models':len(rs),'n_match_old_key':a,'n_match_K1_key':b if K=='K1' else '', 'n_match_K2_key':b if K=='K2' else '', 'old_key':box(keys['K0'][k]['solution']), 'draft_key':box(keys[K][k]['solution'])})
  cons[panel+'/'+K]={'changed_and_comparable_items':len(counts),'originals':sum(k.startswith('O:') for k,a,b in counts),'variations':sum(k.startswith('V:') for k,a,b in counts),'draft_key_matched_by_more_models':sum(b>a for k,a,b in counts),'ties':sum(a==b for k,a,b in counts),'old_key_matched_by_more_models':sum(a>b for k,a,b in counts),'old_wins_items':[k for k,a,b in counts if a>b],'originals_matched_by_no_model_under_either_key':sum(k.startswith('O:') and a==b==0 for k,a,b in counts)}
compare('consensus_by_keyset',cons,json.loads((RES/'consensus_by_keyset.json').read_text()))
stored=read_csv(RES/'changed_keys_model_consensus.csv')
for r in stored:
 for f in ['n_models','n_match_old_key','n_match_K1_key','n_match_K2_key']:
  if r[f]!='':r[f]=int(r[f])
compare('changed_keys_model_consensus',cons_rows,stored);summary['consensus_recomputed']=cons
lookup={(r['model'],r['key']):r for r in slots if r['panel']=='A_matched100'}
models=sorted({r['model'] for r in slots if r['panel']=='A_matched100'})
pairs=[('O:'+cluster[v],v) for v in matched_v]
for o,v in pairs:ck('pair_identity',v,o in matched_o,True)
rng=np.random.default_rng(20261220);paired={'pairs_total':len(pairs)};selection={}
for K in ['K1','K2']:
 kept=[(o,v) for o,v in pairs if meta[o][K]['text_same'] and meta[v][K]['text_same']]
 excluded=[p for p in pairs if p not in kept];paired[K+'_pairs_both_comparable']=len(kept);table=[];degenerate=[]
 for model in models:
  def differences(scope,ks):return np.array([lookup[model,o]['mv_'+ks]-lookup[model,v]['mv_'+ks] for o,v in scope],dtype=float)
  old=differences(kept,'K0');new=differences(kept,K);draws=rng.integers(len(kept),size=(10000,len(kept)))
  table.append({'model':model,'thinking_effort':lookup[model,kept[0][0]]['thinking_effort'],'drop_old_pp':pct(old),'drop_old_ci95':ci(old[draws].mean(axis=1)*100),'drop_new_pp':pct(new),'drop_new_ci95':ci(new[draws].mean(axis=1)*100)})
  if np.all(new==0):degenerate.append(model)
  selection[K+'/'+model]={'all_old_pp':pct(differences(pairs,'K0')),'retained_old_pp':pct(old),'excluded_old_pp':pct(differences(excluded,'K0'))}
 paired[K+'_per_model']=table
 for label in ['old','new']:paired[K+'_median_drop_'+label+'_pp']=round(statistics.median(x['drop_'+label+'_pp'] for x in table),2)
 paired[K+'_models_with_positive_new_drop_ci_excluding_0']=sum(x['drop_new_ci95'][0]>0 for x in table)
 summary[K+'_degenerate_models']=degenerate
 summary[K+'_selection_medians']={f:statistics.median(selection[K+'/'+m][f] for m in models) for f in ['all_old_pp','retained_old_pp','excluded_old_pp']}
compare('paired_drop_matched100',paired,json.loads((RES/'paired_drop_matched100.json').read_text()))
summary['paired_recomputed']=paired;summary['selection_per_model']=selection
# Independently select original raw record (first successful retry) for every slot.
logs={};raw_inventory={}
for model in models:
 candidates=[p for p in [front/'data/raw_outputs'/f'{model}.jsonl.gz',ext/'data/raw_outputs'/f'{model}.jsonl.gz'] if p.exists()]
 if len(candidates)!=1:raise ValueError(candidates)
 p=candidates[0];records=gz(p);chosen={}
 for r in records:
  prev=chosen.get(r['key'])
  if prev is None or not prev['ok']:chosen[r['key']]=r
 logs[model]=chosen
 raw_inventory[model]={'path':str(p),'records':len(records),'unique_keys':len(chosen),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'model_effort_pairs':sorted({(r['model'],str(r.get('effort'))) for r in chosen.values()})}
for r in slots:
 raw=logs[r['model']][r['key']];identity='/'.join(str(r[f]) for f in ['panel','model','key'])
 eligible=int(bool(raw['ok'] and not raw.get('tool_violation') and (raw.get('output') or '').strip()))
 ck('raw_metadata',identity+'/eligible',eligible,r['eligible'])
 effort=raw.get('effort') or ('n/a (non-reasoning)' if r['model'] in ['gpt4o','qwen2math7b'] else 'default (unset)')
 ck('raw_metadata',identity+'/effort',effort,r['thinking_effort']);ck('raw_metadata',identity+'/model',raw['model'],r['model_id'])
summary['raw_inventory']=raw_inventory
# Stratify before rescoring: all matched and full changed-comparable items,
# plus random representatives per model/split/change state and failures.
chooser=random.Random(20261228);sample={};reasons=collections.defaultdict(list)
def add(r,reason):
 ident=(r['panel'],r['model'],r['key']);sample[ident]=r;reasons[ident].append(reason)
for panel in ['A_matched100','B_full']:
 items=sorted({r['key'] for r in slots if r['panel']==panel and any(all(meta[r['key']][K].values()) for K in ['K1','K2'])})
 for key in items:add(chooser.choice([r for r in slots if r['panel']==panel and r['key']==key]),'all_changed_comparable_items')
for group,rs in sorted(by.items()):
 for state in ['changed_comparable','unchanged_comparable','excluded']:
  pool=[r for r in rs if ('excluded' if not meta[r['key']]['K1']['text_same'] else 'changed_comparable' if meta[r['key']]['K1']['key_changed'] else 'unchanged_comparable')==state]
  if pool:add(chooser.choice(pool),'/'.join(group)+'/'+state)
for r in slots:
 if not r['eligible']:add(r,'ineligible')
 if r['key']=='O:1947_12' and r['model']=='sonnet55':add(r,'K2_old_wins')
spec=importlib.util.spec_from_file_location('independent_requested_scorer',ROOT/'src/lm_evaluation_harness/tasks/putnam_axiom/utils.py')
utils=importlib.util.module_from_spec(spec);spec.loader.exec_module(utils)
ck('scorer_controls','correct',int(utils.score_math_verify(r'\boxed{2}',r'\boxed{2}',require_boxed=True)),1)
ck('scorer_controls','incorrect',int(utils.score_math_verify(r'\boxed{3}',r'\boxed{2}',require_boxed=True)),0)
ck('scorer_controls','box_required',int(utils.score_math_verify('2',r'\boxed{2}',require_boxed=True)),0)
sample_results=[]
print('Aggregate checks done; re-scoring',len(sample),'stratified slots',flush=True);save()
for i,(ident,r) in enumerate(sorted(sample.items())):
 raw=logs[r['model']][r['key']];text=raw.get('output') or '';position=text.find('Problem:')
 if position>=0 and '\\boxed' in text[:position]:text=text[:position]
 result={'panel':r['panel'],'model':r['model'],'key':r['key'],'reasons':reasons[ident],'raw_output_sha256':hashlib.sha256((raw.get('output') or '').encode()).hexdigest()}
 for K in ['K0','K1','K2']:
  # No author's K0-copy shortcut: independently score each supplied gold.
  actual=int(utils.score_math_verify(text,keys[K][r['key']]['solution'],require_boxed=True)) if r['eligible'] else 0
  result['mv_'+K]=actual;ck('sample_rescore','/'.join(ident)+'/'+K,actual,r['mv_'+K])
 sample_results.append(result)
 if (i+1)%20==0:print('re-scored',i+1,'/',len(sample),flush=True)
summary['sample']={'seed':20261228,'slots':len(sample),'unique_model_item_outputs':len({(r['model'],r['key']) for r in sample.values()}),'panel_counts':dict(collections.Counter(r['panel'] for r in sample.values())),'matched_changed_comparable_items':len({r['key'] for r in sample.values() if r['panel']=='A_matched100' and any(all(meta[r['key']][K].values()) for K in ['K1','K2'])}),'full_changed_comparable_items':len({r['key'] for r in sample.values() if r['panel']=='B_full' and any(all(meta[r['key']][K].values()) for K in ['K1','K2'])}),'results':sample_results}
# Explicitly distinguish direct eligible rescoring from forced-zero checks.
eligible_sample=[r for r in sample.values() if r['eligible']]
summary['sample'].update({'eligible_slots':len(eligible_sample),'ineligible_zero_checks':len(sample)-len(eligible_sample),'direct_scorer_calls':3*len(eligible_sample),'unique_eligible_model_item_outputs':len({(r['model'],r['key']) for r in eligible_sample})})
for panel,minimum in [('A_matched100',10),('B_full',30)]:
 covered={r['key'] for r in eligible_sample if r['panel']==panel and any(all(meta[r['key']][K].values()) for K in ['K1','K2'])}
 summary['sample'][panel+'_direct_changed_item_coverage']=len(covered)
 ck('sample_requirements',panel+'/changed_items_minimum',len(covered)>=minimum,True)
ck('sample_requirements','eligible_slots_minimum',len(eligible_sample)>=80,True)
# Provenance: compare every reviewed source/artifact and raw archive with target git blobs.
reviewed=list(EXP.rglob('*'))+[ROOT/'paper_latex_and_notes/mega_tech_report/results/11_old_vs_corrected_key_rescoring_of_archived_outputs.tex',ROOT/'src/lm_evaluation_harness/tasks/putnam_axiom/utils.py']+[ROOT/p for p in paths]+[Path(x['path']) for x in raw_inventory.values()]+[front/'data/tasks.jsonl.gz']
hashes={}
for path in reviewed:
 if not path.is_file():continue
 rel=str(path.relative_to(ROOT))
 tracked=subprocess.run(['git','--no-optional-locks','-C',str(ROOT),'show','0c4e988:'+rel],capture_output=True,check=True).stdout
 digest=hashlib.sha256(path.read_bytes()).hexdigest();hashes[rel]=digest
 ck('pinned_file_hashes',rel,digest,hashlib.sha256(tracked).hexdigest())
summary['source_sha256']=hashes
# Incorporate the separately implemented document mapping and Exp07 comparisons.
docpath=OUT/'document_audit.py'
subprocess.run([sys.executable,str(docpath)],capture_output=True,text=True,check=True)
doc=json.loads((OUT/'document_audit.json').read_text())
summary['documentation']={'numeric_table_scalars':doc['numeric_table_scalar_values'],'table_mismatches':doc['table_mismatches'],'effort_cells':sum(isinstance(x['observed'],str) for x in doc['table_checks']),'raw_effort_records':sum(r['raw_records'] for r in doc['raw_effort']),'exp07_comparisons':len(doc['exp07_reproduction'])}
for item in doc['table_checks']:ck('document_mapping',str(item['line'])+'/'+item['claim'],item['passed'],True)
for item in doc['exp07_reproduction']:ck('exp07_reproduction',item['model']+'/'+item['split'],item['measured'],item['expected'])
summary['residual_findings']=[{'severity':'Minor','title':'Post-QA revision timestamp conflicts with commit chronology','paths':{'PROTOCOL.md':12,'results.md':3},'claimed':'12-20-2026 21:05 CST','fix_commit_time':git('show','-s','--format=%cI','0c30147').strip(),'target_commit_time':git('show','-s','--format=%cI','0c4e988').strip()},{'severity':'Minor','title':'Standalone second-pass rerun blanks draft-key text','path':'expt_v1/scripts/analyze_consensus_and_clusters.py','lines':[21,40,51,54],'evidence':json.loads((OUT/'consensus_rerun_sandbox/evidence.json').read_text())}]
summary['prior_findings_disposition']={**{f'Major {i}':'Resolved' for i in range(1,4)},**{f'Minor {i}':'Resolved' for i in range(1,5)},'Timestamp':'Partially resolved; revision time inconsistent, runtime not independently established'}
summary['verdict']='MERGE'
summary['git_status_after']=git('status','--porcelain=v1');ck('provenance','unchanged_git_status',summary['git_status_after'],summary['git_status_before'])
summary['duration_seconds']=round(time.monotonic()-start,3)
summary['total_check_cells']=sum(v['cells'] for v in checks.values());summary['total_mismatches']=sum(len(v['mismatches']) for v in checks.values());save()
print(json.dumps({'counts':count_detail,'checks':{k:{'cells':v['cells'],'mismatches':len(v['mismatches'])} for k,v in checks.items()},'sample':{k:v for k,v in summary['sample'].items() if k!='results'},'duration_seconds':summary['duration_seconds']},indent=2))
