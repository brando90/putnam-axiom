import json,csv,sys,collections
sys.path.insert(0,'work'); import status as S
base=json.load(open('work/var_base.json')); fin=json.load(open('work/var_r2.json'))
c1=json.load(open('work/changelog_r1.json')); c2=json.load(open('work/changelog_r2.json')); co=json.load(open('work/changelog_orig.json'))
lanes={l:S.load(f'out_{l}')[0] for l in ['astra','neon','carbon','opus']}
LN={'astra':'GPT-6 Astra xhigh (Codex, Vals account)','neon':'Gemini 4 Neon xhigh (Antigravity)','carbon':'Gemini 4 Carbon high (Antigravity)','opus':'Claude Opus 5.5 (Claude Code, Stanford grant)'}
def cat(txt):
    t=(txt or '').lower()
    for k,v in [('stale','stale letter in solution'),('mixed','letter in two roles / partial rename'),('rename','letter rename'),('constant','constant not propagated / arithmetic'),('key','key'),('collid','letter collision')]:
        if k in t: return v
    return 'other'
def trunc(s,n=160): s=(s or '').replace('\n',' '); return s if len(s)<=n else s[:n]+'…'
rows=[]
for e in c1['log']:
    rows.append(dict(row=e['row'],year=fin[e['row']]['year'],problem_id=fin[e['row']]['id'],type=fin[e['row']]['type'],field=e.get('field','problem+solution'),change=e['kind'],defects='; '.join(e.get('defects') or []),before=trunc(e.get('find')),after=trunc(e.get('replace')),round='1',fixer='Claude Opus 5.5 (Claude Code, Stanford grant) adjudicator'))
for e in c2:
    rows.append(dict(row=e['row'],year=fin[e['row']]['year'],problem_id=fin[e['row']]['id'],type=fin[e['row']]['type'],field='problem+solution',change=e['kind'],defects=e['note'],before=json.dumps(e['renames']),after='',round='2',fixer='deterministic letter rename (math segments only)'))
rows.sort(key=lambda r:(r['row'],r['round']))
w=csv.DictWriter(open('work/changelog_variations.csv','w',newline=''),fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
orows=[dict(id=e['id'],field=e['field'],why=trunc(e['why'],300),before=trunc(e['find']),after=trunc(e['replace']),source=e['src'].replace('qa/got/','')) for e in co['log']]
w=csv.DictWriter(open('work/changelog_originals.csv','w',newline=''),fieldnames=list(orows[0].keys())); w.writeheader(); w.writerows(orows)
changed={i for i,(a,b) in enumerate(zip(base,fin)) if a['problem']!=b['problem'] or a['solution']!=b['solution']}
# flagged but not changed
nf=[]
for i in range(500):
    if i in changed: continue
    fl={l:v[i] for l,v in lanes.items() if i in v and S.flag(v[i])}
    if fl:
        nf.append(dict(row=i,year=fin[i]['year'],problem_id=fin[i]['id'],lanes='; '.join(LN[l] for l in fl),issues=trunc(' | '.join((';'.join(v.get('text_issues') or [])+';'+';'.join(v.get('key_issues') or [])).strip(';') for v in fl.values()),400),decision='left unchanged (adjudicator: ok, or no defect confirmed by sympy / hand check)'))
if nf:
    w=csv.DictWriter(open('work/flagged_not_changed.csv','w',newline=''),fieldnames=list(nf[0].keys())); w.writeheader(); w.writerows(nf)
byk=collections.Counter(r['change'] for r in rows)
print('changed variation rows',len(changed),'log entries',len(rows),byk,'orig patches',len(orows),'orig ids',len({o['id'] for o in orows}),'flagged-not-changed',len(nf))
json.dump(sorted(changed),open('work/changed_rows.json','w'))
