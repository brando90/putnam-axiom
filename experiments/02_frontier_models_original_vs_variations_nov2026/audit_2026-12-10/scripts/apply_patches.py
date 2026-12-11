#!/usr/bin/env python3
"""Apply adjudicator patches (qa/got/out_adj_*/gNNN.txt) to var.parquet rows -> work/patched_var.json + work/changelog_round.json.
usage: apply_patches.py --base var_json_in --out var_json_out --adj dir [--adj dir2] [--round N]"""
import json,re,sys,glob,argparse,types,importlib.util
sys.modules['datasets']=types.SimpleNamespace(Dataset=object)
spec=importlib.util.spec_from_file_location('pau','<repo>/src/lm_evaluation_harness/tasks/putnam_axiom/utils.py')
pau=importlib.util.module_from_spec(spec); spec.loader.exec_module(pau)
ap=argparse.ArgumentParser(); ap.add_argument('--base',required=True); ap.add_argument('--out',required=True); ap.add_argument('--adj',action='append',required=True)
ap.add_argument('--round',default='1'); ap.add_argument('--log',default='work/changelog_round.json'); a=ap.parse_args()
rows=json.load(open(a.base))
def last_json(t):
    for x in reversed(list(re.finditer(r'```json\s*(.*?)```',t,re.S))):
        try: return json.loads(x.group(1))
        except Exception: pass
log=[]; skipped=[]
for d in a.adj:
    for f in sorted(glob.glob(d+'/g*.txt')):
        j=last_json(open(f).read())
        if not j: skipped.append((f,'unparsable')); continue
        for r in j.get('rows',[]):
            i=r['row']
            if r.get('verdict')!='fix': continue
            row=rows[i]; before=dict(problem=row['problem'],solution=row['solution'])
            w=r.get('replace_whole')
            if w:
                if w.get('problem'): row['problem']=w['problem']
                if w.get('solution'): row['solution']=w['solution']
                log.append(dict(row=i,kind='replace_whole',defects=r.get('defects'),round=a.round,src=f))
            for p in r.get('patches',[]):
                fld=p['field']; t=row[fld]
                if t.count(p['find'])!=1: skipped.append((f,i,'find count %d'%t.count(p['find']),p['find'][:80])); continue
                row[fld]=t.replace(p['find'],p['replace'],1)
                log.append(dict(row=i,kind='patch',field=fld,find=p['find'],replace=p['replace'],defects=r.get('defects'),round=a.round,src=f))
            try:
                got=pau.normalize_final_answer(pau.remove_boxed(pau.last_boxed_only_string(row['solution'])))
                want=pau.normalize_final_answer(r.get('key_new') or '')
                if r.get('key_new') and got!=want: skipped.append((f,i,'key mismatch after patch',got[:60],want[:60]))
            except Exception as e: skipped.append((f,i,'key extract fail',str(e)[:60]))
json.dump(rows,open(a.out,'w')); json.dump(dict(log=log,skipped=skipped),open(a.log,'w'),indent=1)
print('patches',len(log),'skipped',len(skipped))
for s in skipped[:40]: print(s)
