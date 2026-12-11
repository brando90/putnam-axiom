#!/usr/bin/env python3
"""Build key overrides + change classification from final data. usage: make_keys.py VAR.json ORIG522.json OUT_PREFIX"""
import json,gzip,sys,types
R='<repo>/experiments/02_frontier_models_original_vs_variations_nov2026'
sys.modules['datasets']=types.SimpleNamespace(Dataset=object)
import importlib.util
spec=importlib.util.spec_from_file_location('pau',R+'/code/pax_utils.py'); u=importlib.util.module_from_spec(spec); spec.loader.exec_module(u)
var=json.load(open(sys.argv[1])); o522=json.load(open(sys.argv[2]))
T={}
for l in gzip.open(R+'/data/tasks.jsonl.gz','rt'):
    t=json.loads(l); T[t['key']]=t
raw=lambda s:u.remove_boxed(u.last_boxed_only_string(s))
keys={};cls={}
def handle(k,prob,sol):
    t=T[k]
    try: new=raw(sol)
    except Exception: new=None
    old=raw(t['solution'])
    ntext = prob.strip()!=t['problem'].strip()
    nkey = u.normalize_final_answer(new)!=u.normalize_final_answer(old) if new is not None else True
    if nkey and new is not None: keys[k]=new
    cls[k]=dict(text_changed=ntext,key_changed=nkey)
for i,r in enumerate(var): handle(f"V:{i:03d}",r['problem'],r['solution'])
for r in o522: 
    k='O:'+r['id']
    if k in T: handle(k,r['problem'],r['solution'])
json.dump(keys,open(sys.argv[3]+'_keys.json','w'),indent=0); json.dump(cls,open(sys.argv[3]+'_cls.json','w'))
print('key overrides',len(keys),'text changed',sum(c['text_changed'] for c in cls.values()),'key-only (text unchanged)',sum(1 for c in cls.values() if c['key_changed'] and not c['text_changed']))
