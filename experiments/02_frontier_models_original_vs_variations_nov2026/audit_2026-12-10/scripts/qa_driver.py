#!/usr/bin/env python3
"""Run one QA lane over prompts.jsonl (group, prompt) with a thread pool; resumable. python3.8 safe."""
import argparse, json, os, subprocess, sys, threading, time, concurrent.futures as cf
ap=argparse.ArgumentParser()
ap.add_argument('--lane',required=True); ap.add_argument('--prompts',required=True); ap.add_argument('--out',required=True)
ap.add_argument('--workers',type=int,default=4); ap.add_argument('--timeout',type=int,default=1500)
ap.add_argument('--only',default=''); ap.add_argument('--limit',type=int,default=0)
a=ap.parse_args()
os.makedirs(a.out,exist_ok=True)
env=dict(os.environ); env['PATH']='/dfs/scratch0/brando9/bin:'+os.path.expanduser('~/.local/bin')+':'+env['PATH']
def cmd(lane,prompt,pf):
    if lane=='neon': return ['agy','-p',prompt,'--model','gemini-4-neon-xhigh']
    if lane=='carbon': return ['agy','-p',prompt,'--model','gemini-4-carbon-high']
    if lane=='opus_agy': return ['agy','-p',prompt,'--model','claude-opus-5-5-high']
    if lane=='astra': return ['codex-vals','exec','-m','gpt-6-astra','-c','model_reasoning_effort=xhigh','--skip-git-repo-check','--dangerously-bypass-approvals-and-sandbox','-']
    if lane=='astra_ultra': return ['codex-vals','exec','-m','gpt-6-astra','-c','model_reasoning_effort=ultra','--skip-git-repo-check','--dangerously-bypass-approvals-and-sandbox','-']
    if lane=='opus_adj': return [os.path.expanduser('~/at4007/claude-su-new'),'-p','--model','claude-opus-5-5','--max-turns','60','--dangerously-skip-permissions','--output-format','text']
    if lane=='opus': return ['claude-stanford','-p','--model','claude-opus-5-5','--max-turns','40','--output-format','text']
    raise SystemExit('lane')
items=[json.loads(l) for l in open(a.prompts)]
if a.only: keep=set(int(x) for x in a.only.split(',')); items=[i for i in items if i['group'] in keep]
if a.limit: items=items[:a.limit]
def run(it):
    g=it['group']; of=os.path.join(a.out,'g%03d.txt'%g)
    if os.path.exists(of) and os.path.getsize(of)>0 and '"group"' in open(of).read(): return g,'cached'
    pf=os.path.join(a.out,'g%03d.prompt'%g); open(pf,'w').write(it['prompt'])
    prompt=it['prompt']
    if a.lane in ('neon','carbon','opus_agy'): prompt+='\n\nNOTE: no tools are available in this session. Do not try to run commands, code or search; reason by hand and verify numerically in your head or on paper.'
    stdin=None; c=cmd(a.lane,prompt,pf)
    if a.lane.startswith('astra') or a.lane in ('opus','opus_adj'): stdin=prompt
    t=time.time()
    try:
        p=subprocess.run(c,input=stdin,capture_output=True,text=True,timeout=a.timeout,env=env,cwd=os.path.expanduser('~/at4007'))
        txt=p.stdout+('\n[stderr]\n'+p.stderr[-2000:] if p.returncode else '')
        open(of if '"group"' in p.stdout else of+'.bad','w').write(txt+('\n[stderr tail]\n'+p.stderr[-1500:]))
        return g,'ok rc=%d %ds len=%d'%(p.returncode,time.time()-t,len(p.stdout))
    except subprocess.TimeoutExpired:
        open(of+'.timeout','w').write('timeout'); return g,'timeout'
with cf.ThreadPoolExecutor(a.workers) as ex:
    for g,s in ex.map(run,items):
        print(time.strftime('%H:%M:%S'),a.lane,g,s,flush=True)
