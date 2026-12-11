#!/usr/bin/env python3
"""Build corrected originals. usage: build_orig.py --out100 f --out522 f [--adjvar dir] [--adjorig dir] ; logs to work/changelog_orig.json"""
import json,re,glob,argparse,copy
ap=argparse.ArgumentParser(); ap.add_argument('--out100',required=True); ap.add_argument('--out522',required=True)
ap.add_argument('--adjvar',action='append',default=[]); ap.add_argument('--adjorig',action='append',default=[]); ap.add_argument('--manual',default='work/manual_orig.json'); ap.add_argument('--log',default='work/changelog_orig.json'); a=ap.parse_args()
v4o=json.load(open('base/v4_original.json')); full=json.load(open('base/Original_v3.json'))
F={x['id']:x for x in full}
def last_json(t):
    for x in reversed(list(re.finditer(r'```json\s*(.*?)```',t,re.S))):
        try: return json.loads(x.group(1))
        except Exception: pass
log=[];skipped=[]
def apply(id_,patches,why,src):
    x=F[id_]
    for p in patches:
        t=x[p['field']]
        if t.count(p['find'])!=1: skipped.append((src,id_,'find count %d'%t.count(p['find']),p['find'][:70])); continue
        x[p['field']]=t.replace(p['find'],p['replace'],1)
        log.append(dict(id=id_,field=p['field'],find=p['find'],replace=p['replace'],why=why,src=src))
# 1. group-level original patches from the variation adjudicator
for d in a.adjvar:
    for f in sorted(glob.glob(d+'/g*.txt')):
        j=last_json(open(f).read())
        if not j: continue
        o=j.get('original',{}); g=j['group']; oid=f"{v4o[g]['year']}_{v4o[g]['id']}"
        if o.get('verdict') in ('fix','mispaired') and o.get('patches'): apply(oid,o['patches'],o.get('issue',''),f)
# 2. original adjudicator
for d in a.adjorig:
    for f in sorted(glob.glob(d+'/g*.txt')):
        j=last_json(open(f).read())
        if not j: continue
        for it in j.get('items',[]):
            if it.get('verdict')=='fix' and it.get('patches'): apply(it['id'],it['patches'],f"{it.get('class')}: {it.get('notes','')}",f)
import os
if os.path.exists(a.manual):
    for m in json.load(open(a.manual)): apply(m['id'],[m],m['why'],'manual')
# sync 'original_*' mirrors not needed. 100-set: same ids, group 48 re-paired to 1976_A3
o100=[]
for g,o in enumerate(v4o):
    oid=f"{o['year']}_{o['id']}"
    if g==48: oid='1976_A3'
    x=F[oid]; yy,ii=oid.split('_',1)
    o100.append(dict(year=yy,id=ii,problem=x['problem'],solution=x['solution'],answer_type=x['answer_type']))
json.dump(o100,open(a.out100,'w')); json.dump(full,open(a.out522,'w'))
json.dump(dict(log=log,skipped=skipped),open(a.log,'w'),indent=1); print('orig patches',len(log),'skipped',len(skipped)); [print(s) for s in skipped]
