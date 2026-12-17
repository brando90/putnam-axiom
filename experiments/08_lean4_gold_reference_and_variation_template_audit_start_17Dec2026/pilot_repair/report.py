"""Render or verify the dated pilot ledger from the public, immutable receipts."""
from collections import Counter
import csv, io, json, math, re, sys
from build import sha, decls, lean, expected, checker
from inventory import LOG, ROOT, ids, rows, pilot, key, dual, git, v1, manifest
from judgments import review
from second import prompt

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
RUN = LOG/'rebuild_20261217_134908'
def read(n, base=LOG):
    return json.loads((base/(n+'.json')).read_text())
def output(n, base=LOG):
    r = read(n,base)
    assert r['exit']==0 and r['command'] and r['start']
    return json.loads(r['stdout'])
def dump(x):
    return json.dumps(x,ensure_ascii=False,indent=2)+'\n'
def emit(name,s):
    path=ROOT/name
    if sys.argv[1:]==['--write']:
        path.write_text(s)
    assert path.read_bytes()==s.encode(), name

def validate(base):
    b=read('build',base)
    assert b['dual']==dual and b['pilot']==32 and b['checker']==sha(checker)==expected
    assert b['pins']=={p['name']:p['rev'] for p in json.loads((lean/'lake-manifest.json').read_text())['packages']}
    assert set(b['files'])=={'Zero','DualV','DualO'}|{f'P{i:02}' for i in range(1,33)}
    for tag,f in b['files'].items():
        r=output(tag,base)
        assert r['outcome']=='passed' and r['exit_code']==0 and not r['problems']
        assert set(r['axioms'])==set(f['names'])==set(r['declarations'])
        assert all(set(a)<={'propext','Classical.choice','Quot.sound'} for a in r['axioms'].values())
        if tag.startswith('P'):
            path=lean/(tag+'.lean')
            assert sha(path)==f['sha256'] and decls(path.read_text())==f['names']
        else:
            others={'Zero':[v1/'lean/PutnamAxiom/Resume_1947_2_Zero.lean'],
                    'DualO':[lean/f'P{i:02}.lean' for i in (24,28,29,30,32)]+[lean/'DualO.lean'],
                    'DualV':[lean/f'P{i:02}.lean' for i in (2,6,10,11,13,19)]+[lean/'DualV.lean',lean/'Bridge19.lean']}
            src='import Mathlib\n'+'\n'.join(re.sub(r'^import [^\n]*','',p.read_text(),flags=re.M) for p in others[tag])
            import hashlib
            assert hashlib.sha256(src.encode()).hexdigest()==f['sha256'] and decls(src)==f['names']
    for name in ['generator_summary.json','generator_cases.jsonl']:
        assert (LOG/name).read_bytes()==(base/name).read_bytes()
    for n in ('numeric_v','orig_numeric','zero_numeric'):
        a,c=output(n),output(n,base)
        if n=='orig_numeric':
            for d in (a,c):
                for x in d.values():x.pop('seconds',None)
        assert a==c
    assert output('zero_numeric',base)['outcome']=='counterexample'
    return b

def blinded():
    r=read('second')
    assert r['exit']==0 and not r['is_error'] and '--effort high' in r['command']
    assert set(r['modelUsage'])=={'claude-opus-5-5'}
    assert sha(LOG/'blinded_input.txt')==r['sha256']
    assert (LOG/'blinded_input.txt').read_text().splitlines()[1:]==prompt().splitlines()[1:]
    for i in dual:
        d=f'D{i:02}'
        block=r['result'].split('namespace '+d)[1].split('end '+d)[0].strip()
        assert 'def Spec' in block and block in (lean/('DualO.lean' if i>20 else 'DualV.lean')).read_text()

def time_log(i):
    tag=f'P{i:02}'
    prior='\n'.join(output('prior_times')['primary_invocations'])
    history=re.findall(r'\[(PASSED|FAILED)\] '+tag+r'_\S+ \(([0-9.]+)s\)',prior)
    assert history and float(history[-1][1])==float(rows[i-1]['budget_used_sec'])
    extra={1:'chord1 chord2',3:'deltoid3 deltoid4',4:'class1 class2 class3 class4',
           5:'axial1',7:'ring2 ring3',10:'step3',11:'unbounded1',14:'expectation1 survival2 survival3',
           16:'cubic1 cubic2',17:'cone1 cone2',18:'triangle1',19:'digits1 digits2',
           20:'small20 small20b'}
    files=sorted(LOG.glob(tag+'_*.json'))+sorted(LOG.glob('orig_'+tag+'_cycle*.json'))
    tags=[p.stem for p in files]+extra.get(i,'').split()
    attempts=[read(n) for n in tags]
    assert 0<len(tags)<=5
    failures=sum(v['exit']!=0 for v in attempts)+sum(s=='FAILED' for s,t in history)
    duration=sum(float(t) for s,t in history)+sum(a.get('seconds',a.get('elapsed_s')) for a in attempts)
    assert failures<=5 and duration<=600
    return len(history),round(sum(float(t) for s,t in history),3),tags,failures,round(duration,3)

def build_rows(b):
    num={**output('numeric_v'),**output('orig_numeric')}
    vt=json.loads(read('numeric_v')['stderr'].split('numeric_v_elapsed_s ')[1])
    assert list(num)==ids and len(review)==len(ids)==32
    summary=read('generator_summary')
    cases=[json.loads(l) for l in (LOG/'generator_cases.jsonl').read_text().splitlines()]
    assert len(cases)==674 and set(summary)=={c['id'] for c in cases}
    ledger=[]
    fixes=[]
    for i,k,rs in pilot():
        tag=f'P{i:02}'
        keys={s.get('variation','original'):key(s) for s in rs}
        n=num[k]
        if 'rows' in n:
            assert keys=={r['set']:r['key'] for r in n['rows']}
            controls=[r['control'] for r in n['rows']]
        else:
            assert list(keys.values())==n['boxes']
            controls=[n['control']]
        status={'AGREES':'PROVED' if i!=3 else 'FORMALIZED_UNPROVED','CONTRADICTED':'DISAGREES',
                'OPEN':'UNFORMALIZABLE','AMBIGUOUS':'UNFORMALIZABLE'}[n['outcome']]
        decl,note,fix=review[i-1]
        f=b['files'][tag]
        assert {tag+'.'+decl,tag+'.negative',tag+'.Spec'}<=set(f['names'])
        if status=='PROVED':
            assert {tag+'.witness',tag+'.solves'}<=set(f['names'])
            assert all('rejected' in c for c in controls)
        alt='outside draw'
        if i in dual:
            d=f'D{i:02}.'
            names=set(b['files']['DualV' if i<=20 else 'DualO']['names'])
            assert {d+'Spec',d+'gold',d+'wrong'}<=names
            assert {d+'rejects',d+'negative',d+'rejects_literal'} & names
            if status=='PROVED':
                assert d+'accepts' in names
                alt='accepts frozen and rejects control'
            else:
                assert {d+'refutes',d+'rejects_literal'} & names
                alt='rejects frozen and control'
                if i in (6,13):
                    assert d+'accepts_rebound' in names
                    alt+=' after explicit name check, accepts rebound formula'
                if i==19:alt+=' for set 1 only'
        scope=rows[i-1]['scope']
        gen=summary.get(k)
        assert bool(gen)==('variation' in scope or i==29)
        if gen:
            for kind in ('sample','edge','frozen'):
                actual=[c for c in cases if c['id']==k and c['kind']==kind]
                assert Counter(c['result'] for c in actual)==gen[kind]
                assert len(actual)=={'sample':20,'edge':len(actual),'frozen':5}[kind]>0
                if kind=='frozen' and i!=29:
                    assert [c['key'] for c in actual]==[keys[str(j)] for j in range(1,6)]
        prior_count,prior_s,tags,failures,duration=time_log(i)
        numerical_s=vt[k] if k in vt else n['seconds']
        source='numeric_v' if k in vt else 'orig_numeric'
        evidence='logs/lean_gold_check/'+source+'.json'
        if status=='DISAGREES':
            assert fix
            fixes.append(dict(id=k,scope=scope,frozen=keys,counterexample=note,
                proposed_fix=fix,review_only=True,lean=f'lean/{tag}.lean',receipt=evidence,
                arithmetic={a:v for a,v in n.items() if a not in ('correction','evidence','seconds')}))
        ledger.append(dict(id=k,status=status,scope=scope,answer=json.dumps(keys,ensure_ascii=False),
            budget_used_sec=duration,prior_compile_s=prior_s,prior_invocations=prior_count,
            repair_invocations=len(tags),failed_compiles_total=failures,repair_receipts=' '.join(tags),
            independent_s=numerical_s,clean_recheck_s=f['seconds'],paid_api_usd='0.00',
            negative_control_result=tag+'.negative proved. Arithmetic '+ ' | '.join(dict.fromkeys(controls)),
            independent_check_result=n['outcome'],independent_log=evidence,
            dual_formalization_result=alt,thinking_effort='high (Opus second statement)' if i in dual else 'n/a (deterministic checks)',
            lean_file='lean/'+tag+'.lean',lean_evidence=tag+'.'+decl,
            template_checks=json.dumps(gen) if gen else 'original only',notes=note))
    return ledger,fixes

def interval(x,n):
    def solve(m,target):
        a,b=0,1
        for _ in range(60):
            p=(a+b)/2
            if sum(math.comb(n,j)*p**j*(1-p)**(n-j) for j in range(m+1))>target:a=p
            else:b=p
        return (a+b)*50
    return f'{solve(x-1,.975):.2f}% to {solve(x,.025):.2f}%'

def main():
    assert sys.argv[1:] in ([],['--write']) or len(sys.argv)==3 and sys.argv[1]=='--replay'
    b=validate(RUN)
    assert b['source']==read('before_build')['stdout'].strip()
    for n in ['before_build','after_build','clean_build','inventory_final']:
        assert read(n)['exit']==0
    if len(sys.argv)==3:
        other=validate(LOG/sys.argv[2])
        assert all(f['sha256']==other['files'][t]['sha256'] for t,f in b['files'].items())
    assert output('projections1')=={'ambiguous':8,'answer probe':462,'infeasible':23,'signed only':22,'witness only':44}
    assert read('guard')['exit']==1 and '198 failing rows' in read('guard')['stdout']
    assert read('guardtest')['exit']==0 and 'FAIL' not in read('guardtest')['stdout']
    assert len(output('prior_times')['primary_invocations'])==75
    assert read('after_build')['stdout']==read('before_build')['stdout']
    blinded()
    ledger,fixes=build_rows(b)
    counts=Counter(r['status'] for r in ledger)
    assert counts==dict(PROVED=10,FORMALIZED_UNPROVED=1,DISAGREES=18,UNFORMALIZABLE=3)
    assert sum(len(json.loads(r['answer'])) for r in ledger)==123
    assert len(fixes)==counts['DISAGREES']
    buf=io.StringIO()
    w=csv.DictWriter(buf,fieldnames=ledger[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(ledger)
    emit('results.csv',buf.getvalue())
    emit('corrections.json',dump(fixes))
    from narrative import render
    emit('REPORT.md',render(b,ledger,counts,interval,read))
    csv_rows=list(csv.DictReader((ROOT/'results.csv').open()))
    assert all(all(v and 'TODO' not in v for v in r.values()) for r in csv_rows)
    displayed=re.findall(r'^### P\d+ · (\w+) · (\w+)$',(ROOT/'REPORT.md').read_text(),re.M)
    assert displayed==[(r['id'],r['status']) for r in csv_rows]
    assert Counter(s for k,s in displayed)==counts
    assert [x['id'] for x in read('corrections',ROOT)]==[k for k,s in displayed if s=='DISAGREES']
    print('Report and CSV',dict(counts),'with',len(fixes),'review-only corrections')
    print('32 primary, 11 secondary, 1 linked counterexample. All 10 positive records have witnesses and rejected controls.')
    print('Template gate FAIL. See REPORT.md for the exact missing proofs and domain failures.')
    print('Prior plus repair primary compile seconds',sum(r['budget_used_sec'] for r in ledger),
          'maximum',max(r['budget_used_sec'] for r in ledger),'maximum failed compiles',max(r['failed_compiles_total'] for r in ledger))
    for f in ['results.csv','corrections.json','REPORT.md']: print(sha(ROOT/f),f)
if __name__=='__main__':main()
