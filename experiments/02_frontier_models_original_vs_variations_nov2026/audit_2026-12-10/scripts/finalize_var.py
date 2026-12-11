import json,sys
sys.path.insert(0,'work'); import dedup
rows=json.load(open('work/var_r1.json')); log=[]
dedup.apply(rows,{134:['x'],208:['i','f'],398:['w']},log)
r=rows[288]; r['problem']=dedup.rename(r['problem'],'e','m'); r['solution']=dedup.rename(r['solution'],'e','m')
log.append(dict(row=288,kind='rename_letter',renames={'e':'m'},note="letter e collided with Euler's constant and was never declared (flagged by Gemini 4 Neon xhigh; key 0 unchanged)"))
import re
for i in range(345,350):
    r=rows[i]
    r['problem']=r['problem'].replace('probbality of of','probability of').replace('5$.(Here','5$. (Here')
    log.append(dict(row=i,kind='typo_fix',renames={},note="typo 'probbality of of' -> 'probability of'; missing space after '5$.' (flagged by Gemini 4 Carbon high)"))
r=rows[347]; r['problem']=dedup.rename(r['problem'],'P','X'); r['solution']=r['solution'].replace('P(P=n)','P(X=n)')
log.append(dict(row=347,kind='rename_letter',renames={'P':'X'},note='random variable P collided with the probability symbol P(.) (flagged by Gemini 4 Carbon high); key 0 unchanged'))
for i in range(425,430):
    rows[i]['problem']=rows[i]['problem'].replace('{{enumerate}}','{enumerate}')
    log.append(dict(row=i,kind='format_fix',renames={},note='template artifact: \\begin{{enumerate}} / \\end{{enumerate}} had doubled braces; fixed to single braces (problem text only)'))
json.dump(rows,open('work/var_r2.json','w')); json.dump(log,open('work/changelog_r2.json','w'),indent=1)
for k in (134,208,288,398): print(k,rows[k]['problem'][:200].replace('\n',' '),'||',rows[k]['solution'][-120:].replace('\n',' '))
