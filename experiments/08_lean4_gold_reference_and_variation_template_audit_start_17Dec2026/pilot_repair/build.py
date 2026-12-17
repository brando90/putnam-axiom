"""Rebuild the pilot from pinned, tracked sources. No model or notebook needed."""
import hashlib,json,os,re,sys,time
from pathlib import Path
import record
from inventory import ROOT,LOG,repo,v1,git,data,dual
from record import run
lean=ROOT/'lean'
checker=ROOT/'lean_check.py'
expected='ed061341d1067c52ee961676648e91f8fb4cec270c9dfefaba9e0c24472a8a43'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def decls(src):
    assert not re.search(r'\b(?:axiom|sorry|admit|unsafe|native_decide|example|opaque|implemented_by|extern)\b|#eval|guard_msgs|^#',src,re.M)
    names=[]
    ns=None
    for line in src.splitlines():
        if line.startswith('namespace '):ns=line.split()[1]
        m=re.match(r'^(?:noncomputable )?(?:theorem|lemma|def|abbrev) (\w+)',line)
        if m:
            assert ns
            names.append(ns+'.'+m[1])
    assert names and len(names)==len(set(names))
    return names
def compile_file(path,tag):
    names=decls(path.read_text())
    args=[sys.executable,str(checker),'--project','lean','--file',path.name,'--timeout','180']
    for n in names:args+=['--decl',n]
    c=run(tag,args,limit=195)
    r=json.loads(c.stdout or '{}')
    if c.returncode or r.get('outcome')!='passed':
        print(r.get('output_tail',c.stderr.decode()),r.get('problems'),flush=True)
        raise RuntimeError(tag)
    assert set(r['axioms'])==set(names)
    assert all(set(a)<={'propext','Classical.choice','Quot.sound'} for a in r['axioms'].values())
    print(tag,len(names),'declarations passed',flush=True)
    return dict(sha256=sha(path),names=names,seconds=receipt(tag)['elapsed_s'])
def receipt(tag):return json.loads((record.LOG/(tag+'.json')).read_text())
def replay():
    # These scripts write diagnostics into the new run directory only.
    os.environ['PILOT_LOG']=str(record.LOG)
    os.environ['VARIATION_GUARD_LOG']=str(record.LOG/'override.log')
    uv=['uv','run','--python','3.12','--with','numpy==2.5.5','--with','sympy==1.14.0','python']
    gen=run('generator',uv+[str(ROOT/'generator.py')],cwd=repo)
    assert gen.returncode==0,gen.stderr
    for name in ['generator_cases.jsonl','generator_summary.json']:
        assert (LOG/name).read_bytes()==(record.LOG/name).read_bytes(),name
    for tag,file in [('numeric_v','numeric_v.py'),('orig_numeric','numeric_o.py'),('zero_numeric','../expt_v1/scripts/check_zero_function.py')]:
        c=run(tag,uv+[file])
        assert c.returncode==0,c.stderr
        prev=json.loads(json.loads((LOG/(tag+'.json')).read_text())['stdout'])
        curr=json.loads(c.stdout)
        if tag=='orig_numeric':
            for d in (prev,curr):
                for r in d.values():r.pop('seconds',None)
        assert curr==prev,tag
    print('generator, independent arithmetic and zero evidence reproduced',flush=True)
def main():
    if not __debug__:raise RuntimeError('Assertions are required')
    assert sha(checker)==expected
    assert (lean/'lean-toolchain').read_text().strip()=='leanprover/lean4:v4.22.0'
    record.LOG=LOG/time.strftime('rebuild_%Y%m%d_%H%M%S')
    record.LOG.mkdir(exist_ok=False)
    if not (lean/'.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean').exists():
        c=run('cache',['lake','exe','cache','get'],cwd=lean,limit=1800)
        assert c.returncode==0,c.stderr
    pins={}
    for p in json.loads((lean/'lake-manifest.json').read_text())['packages']:
        d=lean/'.lake/packages'/p['name']
        pins[p['name']]=git('-C',str(d),'rev-parse','HEAD').decode().strip()
        assert pins[p['name']]==p['rev'] and not git('-C',str(d),'status','--porcelain','--untracked-files=no')
    assert pins['mathlib']=='79e94a093aff4a60fb1b1f92d9681e407124c2ca'
    data()
    report={'pins':pins,'checker':sha(checker),'files':{},'source':git('rev-parse','HEAD').decode().strip()}
    replay()
    zero=v1/'lean/PutnamAxiom/Resume_1947_2_Zero.lean'
    def combined(tag,paths):
        dest=lean/('Replay'+tag+'.lean')
        text='import Mathlib\n'+'\n'.join(re.sub(r'^import [^\n]*','',p.read_text(),flags=re.M) for p in paths)
        with dest.open('x') as f:f.write(text)
        try:return compile_file(dest,tag)
        finally:dest.unlink()
    report['files']['Zero']=combined('Zero',[zero])
    primary=[lean/f'P{i:02}.lean' for i in range(1,33)]
    assert sorted(lean.glob('P??.lean'))==primary
    for f in primary:
        report['files'][f.stem]=compile_file(f,f.stem)
    # Rebuild the unedited independent definitions and subsequent proofs
    # alongside the primary lemmas needed by the equivalence arguments.
    for tag,items,extra in [('DualO',[24,28,29,30,32],[]),('DualV',[2,6,10,11,13,19],['Bridge19.lean'])]:
        paths=[primary[i-1] for i in items]+[lean/(tag+'.lean')]+[lean/p for p in extra]
        report['files'][tag]=combined(tag,paths)
        assert {n[:3] for n in report['files'][tag]['names'] if n.startswith('D')}=={f'D{i:02}' for i in items}
    assert not git('status','--porcelain','--','data','src/variations','src/generate_variations.py')
    report['pilot']=32
    report['dual']=dual
    (record.LOG/'build.json').write_text(json.dumps(report,indent=1)+'\n')
    print(record.LOG)
if __name__=='__main__':main()
