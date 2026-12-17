"""Read canonical inputs, retaining the historical branches solely as comparators."""
import contextlib,csv,hashlib,io,json,os,random,sys,subprocess
from pathlib import Path
from record import ROOT,LOG
repo=ROOT.parents[2]
v1=ROOT.parent/'expt_v1'
manifest=json.loads((v1/'data/inventory_manifest.json').read_text())
rows=list(csv.DictReader((v1/'results/results.csv').open()))
assert len(rows)==33 and rows.pop()['id']=='1947_2'
ids=[r['id'] for r in rows]
assert len(set(ids))==32
dual=random.Random(20261217).sample(range(1,33),11)
def git(*args):return subprocess.check_output(['git','-C',repo,*args])
def key(s):
    x=s['solution'].rsplit(r'\boxed',1)[1].split('{',1)[1]
    d=0
    for i,c in enumerate(x):
        d+=(c=='{')-(c=='}')
        if d<0:return x[:i].strip()
    raise ValueError(s['id'])
def id_of(r):return r['year']+'_'+r['id'] if 'year' in r else r['id']
def data(check_refs=False):
    src={}
    for k,f in manifest['datasets'].items():
        if 'path' in f:b=(repo/f['path']).read_bytes()
        elif check_refs:
            ref=manifest['v5_branch_head' if k.startswith('v5') else 'audit_branch_head']
            b=git('show',ref+':'+f['ref'].split(':')[1])
        else:continue
        assert hashlib.sha256(b).hexdigest()==f['sha256'],k
        src[k]=json.loads(b)
        assert len(src[k])==f['count']
    return src
def guard():
    sys.path.insert(0,str(repo/'src'))
    import variation_guard
    os.environ['VARIATION_GUARD_LOG']=str(LOG/'override.log')
    path=repo/'data/Putnam-AXIOM_Variations_v4'
    # Authorized defect audit of immutable inputs only. No evaluation or release.
    assert len(variation_guard.require_clean(str(path/'test.json'),str(path/'original.json'),override=True))==198
def pilot():
    s=data()
    orig={id_of(r):r for r in s['main_original_v3']}
    var=s['main_variations_v4_test']
    for i,(k,r) in enumerate(zip(ids,rows),1):
        vs=[x for x in var if id_of(x)==k] if 'variation' in r['scope'] else []
        assert len(vs)==(5 if 'variation' in r['scope'] else 0)
        yield i,k,([orig[k]] if 'original' in r['scope'] else [])+vs
def main():
    guard()
    s=data(True)
    import generate_variations as g
    with contextlib.redirect_stdout(io.StringIO()):g.load_generators(repo/'data/Putnam_AXIOM_Original_v3.json')
    reg={y+'_'+i for y,d in g.PUTNAM_VARIATIONS.items() for i in d}
    v={id_of(r) for r in s['main_variations_v4_test']}
    assert len(reg)==105 and len(v)==100 and v<=reg
    print('base',manifest['repo_head_main'],'generator tree',git('rev-parse',manifest['repo_head_main']+':src/variations').decode().strip())
    assert not git('diff',manifest['repo_head_main'],'--','data','src/variations','src/generate_variations.py')
    print('hashes match', {k:len(a) for k,a in s.items()})
    print('registered',len(reg),'outside v4',sorted(reg-v),'dual',dual)
    for kind,base,other in [('original','main_original_v3','audit_branch_original_v3_draft'),('variation','main_variations_v4_test','audit_branch_variations_v4_1_draft')]:
        cohort={r['id'] for r in rows if kind in r['scope']}
        print(kind,'pilot',len(cohort))
        for label,cmp in [('box',lambda a,b:key(a)!=key(b)),('problem or box',lambda a,b:a['problem']!=b['problem'] or key(a)!=key(b)),('any field',lambda a,b:a!=b)]:
            changed=[]
            for a,b in zip(s[base],s[other]):
                assert id_of(a)==id_of(b) or (id_of(a),id_of(b))==('1976_A4','1976_A3')
                if cmp(a,b):changed.append(id_of(a))
            print(label,'rows',len(changed),'covered rows',sum(k in cohort for k in changed),'distinct',len(set(changed)),'covered',len(set(changed)&cohort),'missing',','.join(sorted(set(changed)-cohort)))
    hist=[ids.index(x.stem[8:])+1 for x in sorted((v1/'lean/PutnamAxiom').glob('Alt_P*.lean'))]
    print('historical',hist,'intersection',sorted(set(hist)&set(dual)))
    print('associated only',sorted((set(ids)&v)-cohort))
    for i,k,rs in pilot():print(f'P{i:02}',k,json.dumps([key(r) for r in rs],ensure_ascii=False))
if __name__=='__main__':main()
