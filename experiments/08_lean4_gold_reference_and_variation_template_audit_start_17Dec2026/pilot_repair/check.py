"""Compile selected modules. Keep all attempts, hashes and exact commands."""
from record import *
import re
from concurrent.futures import ThreadPoolExecutor
def check(path):
    bs=path.read_bytes()
    name=path.stem
    assert re.fullmatch('[DP][0-9]{2}',name)
    decls=re.findall(r'^(?:noncomputable )?(?:theorem|lemma|def|abbrev) (\w+)',bs.decode(),re.M)
    assert decls and ('namespace '+name+'\n') in bs.decode()
    checker=ROOT/'lean_check.py'
    assert not re.search(rb'\b(?:axiom|sorry|admit|unsafe|native_decide|example|opaque|implemented_by|extern)\b|#eval|guard_msgs',bs)
    n=1+len(list(LOG.glob(name+'_[0-9].json')))
    assert n<=5
    tag=name+'_'+str(n)
    c=run(tag,['python3',str(checker),'--project','lean','--file',path.name,'--timeout','110']+
          [y for x in decls for y in ('--decl',name+'.'+x)],limit=120)
    f=LOG/(tag+'.json')
    rec=json.loads(f.read_text())
    rec['sha256']=hashlib.sha256(bs).hexdigest()
    rec['checker']=hashlib.sha256(checker.read_bytes()).hexdigest()
    if c.stdout:rec['stdout']=json.loads(c.stdout)
    f.write_text(json.dumps(rec,ensure_ascii=False,indent=1)+'\n')
    print(tag,rec['elapsed_s'],rec['exit'],rec['stdout'].get('output_tail',rec['stdout'].get('problems')) if c.returncode and c.stdout else c.stderr.decode(),flush=True)
    return c.returncode
if __name__=='__main__':
    paths=[Path('lean')/(s+'.lean') for s in sys.argv[1:]] or sorted((ROOT/'lean').glob('[DP]??.lean'))
    with ThreadPoolExecutor(max_workers=1) as pool:sys.exit(int(any(list(pool.map(check,paths)))))
