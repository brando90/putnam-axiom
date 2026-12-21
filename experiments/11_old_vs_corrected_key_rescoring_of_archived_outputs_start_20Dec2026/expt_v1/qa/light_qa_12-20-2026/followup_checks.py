# Load the independent check's definitions and data, stopping before scorer sampling.
from pathlib import Path
exec(Path('independent_qa.py').read_text().split('sample=random.Random')[0])
# Compare every numeric table cell in the Markdown report to independently validated source tables.
report=(R/'RESULTS_old_vs_corrected_rescoring.md').read_text(); section=None; cells=0
for line in report.splitlines():
 if line.startswith('### Matched-100 variation'):section=('A_matched100','var')
 elif line.startswith('### Matched-100 original'):section=('A_matched100','orig')
 elif line.startswith('### Full set, variation'):section=('B_full','var')
 elif line.startswith('### Full set, original'):section=('B_full','orig')
 elif line.startswith('### Paired drop'):section='paired'
 if not line.startswith('| `'):continue
 columns=[x.strip() for x in line.strip('|').split('|')];model=columns[0].strip('`')
 if section=='paired':
  p=next(x for x in paired['K1_per_model'] if x['model']==model)
  expected=[p['drop_old_pp'],*p['drop_old_ci95'],p['drop_new_pp'],*p['drop_new_ci95']]
  actual=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',' '.join(columns[2:]))]
  assert actual==expected,(model,actual,expected)
 else:
  p=next(x for x in summaries if (x['panel'],x['split'],x['model'])==(*section,model))
  expected=[float(p['K1_'+x]) for x in ['n_comparable','n_key_changed_comparable','acc_old_on_comparable_pct','acc_new_on_comparable_pct','delta_pp','delta_ci95_lo','delta_ci95_hi','flips_fail_to_pass','flips_pass_to_fail']]
  actual=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',' '.join(columns[2:]))]
  assert actual==expected,(model,actual,expected)
 assert columns[1]==p['thinking_effort']
 cells+=len(actual)
extra={'markdown_numeric_cells':cells,'cluster_bootstraps':{},'gains':{},'zero_originals':{},'k2_sonnet_counterexample':{},'intervals':{}}
for panel in ['A_matched100','B_full']:
 rs=[r for r in rows if r['panel']==panel and r['model']=='opus55' and r['split']=='var' and int(r['text_same_K1'])]
 ch=[r for r in rs if int(r['key_changed_K1'])]
 extra['gains'][panel]={'all_n':len(rs),'changed_n':len(ch),'old_pass_changed':sum(int(r['mv_K0']) for r in ch),'new_pass_changed':sum(int(r['mv_K1']) for r in ch),'delta_changed_pp':100*statistics.mean(int(r['mv_K1'])-int(r['mv_K0']) for r in ch),'delta_all_comparable_pp':100*statistics.mean(int(r['mv_K1'])-int(r['mv_K0']) for r in rs)}
for m in sorted({r['model'] for r in rows if r['panel']=='B_full'}):
 rs=[r for r in rows if r['panel']=='B_full' and r['model']==m and r['split']=='var' and int(r['text_same_K1'])]
 clusters=collections.defaultdict(list)
 for r in rs:clusters[int(r['key'][2:])//5].append(int(r['mv_K1'])-int(r['mv_K0']))
 nc=len(clusters); cs=sorted(clusters.items()); sums=np.array([sum(v) for _,v in cs]); sizes=np.array([len(v) for _,v in cs]); rng=np.random.default_rng(20261220); idx=rng.integers(nc,size=(10000,nc)); boot=100*sums[idx].sum(axis=1)/sizes[idx].sum(axis=1)
 extra['cluster_bootstraps'][m]={'templates':nc,'rows':len(rs),'cluster_sizes':dict(collections.Counter(map(len,clusters.values()))),'delta_pp':round(float(sums.sum()/sizes.sum()*100),2),'ci95':[round(float(v),2) for v in np.quantile(boot,[.025,.975])],'clusters_with_identical_retained_row_deltas':sum(len(set(v))==1 for v in clusters.values())}
for K in ['K1','K2']:
 extra['zero_originals'][K]={'all_changed_comparable':consensus['B_full/'+K]['zero_orig'],'union_K1_eligible':[r['key'] for r in cons if r['panel']=='B_full' and r['key'].startswith('O:') and r['text_same_K1']=='1' and int(r['n_match_old'])==int(r['n_match_'+K])==0]}
# Directly recompute the concrete counterexample with no cached score shortcut.
rr=raw['sonnet55']['O:1947_12'];txt=rr['output'];i=txt.find('Problem:')
if i>=0 and '\\boxed' in txt[:i]:txt=txt[:i]
extra['k2_sonnet_counterexample']={'candidate_final':u.last_boxed_only_string(u.strip_thinking_trace(txt)), 'scores':{K:u.score_math_verify(txt,dd['O:1947_12']['solution'],require_boxed=True) for K,dd in [('K0',K0),('K1',K1),('K2',K2)]}}
for K in ['K1','K2']:
 per=paired[K+'_per_model'];extra['intervals'][K]={'strict_positive':sum(p['drop_new_ci95'][0]>0 for p in per),'zero_width':[p['model'] for p in per if p['drop_new_ci95']==[0,0]],'positive_point_estimates':sum(p['drop_new_pp']>0 for p in per),'negative_point_estimates':sum(p['drop_new_pp']<0 for p in per)}
(OUT/'followup_evidence.json').write_text(json.dumps(extra,indent=2)+'\n'); print(json.dumps(extra,indent=2))
