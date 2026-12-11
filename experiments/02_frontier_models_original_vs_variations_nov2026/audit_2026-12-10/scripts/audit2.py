import sys, re, json, importlib.util, types
sys.modules['datasets']=types.SimpleNamespace(Dataset=object)
spec=importlib.util.spec_from_file_location('pau','repo/src/lm_evaluation_harness/tasks/putnam_axiom/utils.py')
pau=importlib.util.module_from_spec(spec); spec.loader.exec_module(pau)
def load(p):
    if p.endswith('.parquet'):
        import pandas as pd; return pd.read_parquet(p).to_dict('records')
    return json.load(open(p))
def variants(raw):
    v={}
    v['nospace']=raw.replace(' ','')
    v['noleftright']=re.sub(r'\\(left|right)(?![A-Za-z])\s*','',raw)
    v['dfrac']=raw.replace('\\frac','\\dfrac')
    return v
def audit(rows, norm, eq):
    out=[]
    for i,r in enumerate(rows):
        row={'i':i,'id':f"{r.get('year','')}_{r.get('id','')}"}
        sol=r['solution']
        try: raw=pau.remove_boxed(pau.last_boxed_only_string(sol))
        except Exception as e: row['err']='no boxed'; out.append(row); continue
        row['raw']=raw; key=norm(raw); row['key']=key
        row['self']=bool(eq(key,key))
        row['wrong_plus1']=bool(eq(norm('\\left('+raw+'\\right)+1'),key))   # must be False
        row['wrong_plus1_direct']=bool(eq(norm(raw+'+1'),key))
        row['wrong_times2']=bool(eq(norm('2\\left('+raw+'\\right)'),key))
        bad=[]
        for n,x in variants(raw).items():
            if x!=raw and not eq(norm(x),key): bad.append(n)
        row['variant_rejects']=bad
        out.append(row)
    return out
if __name__=='__main__':
    p,outp,mode=sys.argv[1:4]
    rows=load(p)
    norm,eq=(pau.normalize_final_answer,pau.is_equiv) if mode=='v2' else (pau.normalize_final_answer_minerva,pau.is_equiv_minerva)
    o=audit(rows,norm,eq); json.dump(o,open(outp,'w'))
    print(mode,p,len(o),'noboxed',sum('err' in x for x in o),'selffail',[x['i'] for x in o if 'err' not in x and not x['self']][:40],
      '\n wrong+1 accepted',[x['i'] for x in o if x.get('wrong_plus1')][:40],'\n wrong+1 direct accepted',[x['i'] for x in o if x.get('wrong_plus1_direct')][:40],'\n wrong*2 accepted',[x['i'] for x in o if x.get('wrong_times2')][:40],
      '\n variant rejects',sum(bool(x.get('variant_rejects')) for x in o))
