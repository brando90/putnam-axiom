from second import *
import time,shlex,datetime
def now():return datetime.datetime.now().astimezone().isoformat()
def main():
    d=Path('/tmp/putnam-rr-1217')
    args=['claude','-p','--safe-mode','--dangerously-skip-permissions','--no-session-persistence','--tools','','--model','claude-opus-5-5','--effort','high','--output-format','json']
    env={k:os.environ[k] for k in ['PATH','HOME','USER','LANG','TMPDIR'] if k in os.environ}
    env['CLAUDE_CONFIG_DIR']=os.path.expanduser('~/.claude-su')
    def meta(text):
        return {'cwd':str(d),'command':'CLAUDE_CONFIG_DIR=~/.claude-su '+shlex.join(args),'sha256':hashlib.sha256(text.encode()).hexdigest()}
    rec=meta(prompt()+'\n')
    rec.update(start='2026-12-17T13:31:50.061899-06:00',timeout_s=285,outcome='TimeoutExpired, no response returned',stdin='python3 second.py')
    (LOG/'second_timeout.json').write_text(json.dumps(rec,indent=1))
    text='''Independently formalize these 11 questions. Only write Lean 4.22 Mathlib definitions, no proofs, no discussion. One namespace Dxx per item. In each give def Spec (candidate : ...) : Prop that is faithful to the full mathematical question, plus def gold and def wrong of the candidate type (use noncomputable for real division). Avoid tautologies and assumptions of the answer. Include all conditions and domain. The keys may be incorrect; if broken variable names record your interpretation in a short Lean comment. Keep each concise. Output only Lean, no tools.\n'''+prompt().split('\n',1)[1]+'\n'
    (LOG/'blinded_input.txt').write_text(text)
    rec=meta(text)
    rec.update(start=now(),timeout_s=142,stdin='logs/lean_gold_check/blinded_input.txt',profile='Stanford subscription via native Claude. /usage 15% session used at 13:36 Central, no weekly figure. Picker on private refreshed copy, Vals 100% weekly used, personal not signed in.')
    start=time.monotonic()
    try:
        c=subprocess.run(args,env=env,cwd=d,input=text,capture_output=True,text=True,timeout=142)
        rec.update(exit=c.returncode)
        o=json.loads(c.stdout or '{}')
        rec.update({k:o[k] for k in ['modelUsage','result','is_error','duration_ms','num_turns'] if k in o})
    except subprocess.TimeoutExpired:rec['outcome']='TimeoutExpired'
    rec.update(end=now(),elapsed_s=round(time.monotonic()-start,2))
    print(rec.get('exit'),str(rec.get('modelUsage'))[:300],str(rec.get('result'))[:300])
    with (LOG/'second.json').open('x') as f:json.dump(rec,f,ensure_ascii=False,indent=1)
if __name__=='__main__':raise SystemExit('Historical subscription dispatch only. Run build.py to replay locally.')
