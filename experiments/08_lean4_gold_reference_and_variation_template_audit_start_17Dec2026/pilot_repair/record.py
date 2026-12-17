"""Run a foreground command with a timestamped, lossless receipt."""
import subprocess,sys,time,datetime,json,shlex,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
import os
LOG=Path(os.environ.get('PILOT_LOG',ROOT/'logs/lean_gold_check'))
def run(tag,args,cwd=ROOT,limit=180):
    def now():return datetime.datetime.now().astimezone().isoformat(timespec='milliseconds')
    LOG.mkdir(parents=True,exist_ok=True)
    assert not (ROOT.parent/'expt_v1/logs/lean_gold_check/STOP').exists()
    stamp=now()
    start=time.monotonic()
    try:
        c=subprocess.run(args,capture_output=True,cwd=cwd,timeout=limit)
    except subprocess.TimeoutExpired as e:
        c=subprocess.CompletedProcess(args,124,e.stdout or b'',e.stderr or b'')
    out={'start':stamp,'end':now(),'elapsed_s':round(time.monotonic()-start,3),'cwd':str(cwd),'command':shlex.join(args),'timeout_s':limit,'exit':c.returncode,'stdout':c.stdout.decode(errors='replace'),'stderr':c.stderr.decode(errors='replace')}
    with (LOG/(tag+'.json')).open('x') as f:json.dump(out,f,indent=1,ensure_ascii=False)
    return c
if __name__=='__main__':
    c=run(sys.argv[1],sys.argv[2:])
    sys.stdout.buffer.write(c.stdout);sys.stderr.buffer.write(c.stderr)
    sys.exit(c.returncode)
