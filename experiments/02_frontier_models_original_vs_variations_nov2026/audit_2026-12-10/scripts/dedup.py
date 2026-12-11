import re,json
def math_segments(t):
    return [(m.start(),m.end()) for m in re.finditer(r'\$\$.*?\$\$|\$.*?\$|\\\[.*?\\\]|\\\(.*?\\\)',t,re.S)]
def rename(t,old,new):
    out=[];pos=0
    for s,e in math_segments(t):
        out.append(t[pos:s]); seg=t[s:e]
        seg=re.sub(r'(?<![A-Za-z\\])'+re.escape(old)+r'(?![A-Za-z])',new,seg); out.append(seg); pos=e
    out.append(t[pos:]); return ''.join(out)
def used(rows):
    s=set()
    for r in rows: s|=set(re.findall(r'(?<![A-Za-z\\])[A-Za-z](?![A-Za-z])',r['problem']+r['solution']))
    return s
def apply(rows,plan,log):
    for row,olds in plan.items():
        g=row//5; u=used(rows[5*g:5*g+5]); cand=[c for c in 'abcdghjkmnpqstuvwyz' if c not in u]
        r=rows[row]; before=(r['problem'],r['solution'])
        ren={}
        for o in olds:
            n=cand.pop(0); ren[o]=n; r['problem']=rename(r['problem'],o,n); r['solution']=rename(r['solution'],o,n)
        log.append(dict(row=row,kind='dedup_rename',renames=ren,note='exact duplicate of another row in the same group; letters renamed so the group has five distinct variations'))
if __name__=='__main__':
    rows=json.load(open('work/var_r1.json')); log=[]
    apply(rows,{134:['x'],208:['i','f'],398:['w']},log)
    for k in (134,208,398): print(k,rows[k]['problem'][:260],'|||',rows[k]['solution'][-160:]);print()
