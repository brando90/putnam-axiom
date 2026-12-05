import json,glob,os,re
B='/workspace/pa-sanity-05dec/'
out={}
for d in sorted(glob.glob(B+'p3/runs/*')):
    n=os.path.basename(d); ts=sorted(glob.glob(d+'/ts_checkpoint-*.json'),key=lambda p:int(re.findall(r'(\d+)\.json',p)[0]))
    if not ts: continue
    h=json.load(open(ts[-1]))['log_history']
    L=[x for x in h if 'loss' in x]
    ep={}
    for x in L: ep.setdefault(int(-(-x['epoch']//1)) if x['epoch']>0 else 1,[]).append(x['loss'])
    em=[round(sum(v)/len(v),4) for k,v in sorted(ep.items())]
    nonmono=[i+1 for i in range(1,len(em)) if em[i]>em[i-1]*1.02]
    lrs=[x.get('learning_rate') for x in L]
    out[n]={'first_logged':(L[0]['step'],L[0]['loss']),'last_logged':(L[-1]['step'],L[-1]['loss']),'n_logs':len(L),'epoch_means':em,'epochs_up_gt2pct':nonmono,
            'lr_first_mid_last':(lrs[0],lrs[len(lrs)//2],lrs[-1]),'max_grad_norm':max((x.get('grad_norm') or 0) for x in L),'nan':any(x['loss']!=x['loss'] for x in L)}
for k,v in out.items(): print(k,json.dumps(v))
json.dump(out,open(B+'out/c7_curves.json','w'),indent=1)
for d in glob.glob(B+'p2/runs/*/stop_decision.json'): print(d.split('/')[-2], json.load(open(d)).get('decision'))
