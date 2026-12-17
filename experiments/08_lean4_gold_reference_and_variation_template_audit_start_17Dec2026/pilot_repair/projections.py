"""Check the Python oracle against explicit translations of the Lean functions.

A diagnostic for transcription errors, not a formal proof of the renderer.
Read parameters from the actual generator calls. The independent comparator
in generator.py instead reads the problem text and the emitted answer.
"""
from collections import Counter
from fractions import Fraction as Q
import json, sys
import sympy as s
from inventory import ids, LOG

def project(i,p):
    if i==1:return (p['m'],3**2*3)
    if i==2:return 4
    if i==3:return (2,p['a'])  # signed area only
    if i==4:return 0  # corrected function at zero anchor value
    if i==5:
        assert p['r']==1
        return 0
    if i==6:return 8+9+11+12
    if i==7:return Q(4*2**2*5**2,3*(2+5))
    if i in (8,9):return 0
    if i==10:return (p['n'],[2**(m-1) for m in range(1,8)])
    if i==11:return sum(Q(1,(6-x)**2) for x in (3,5,4))  # counterexample only
    if i==12:return 4*p['x']**2  # attained value, not a certified maximum
    if i==13:return 3  # middle of 5,3,2
    if i==14:
        def answer(a,b,c):
            t=min(a,b,c)
            return (a*b*c*t-Q((a*b+a*c+b*c)*t**2,2)+Q((a+b+c)*t**3,3)-Q(t**4,4))/(a*b*c)
        return [str(answer(*v)) for v in [(1,2,3),(2,1,3),(3,2,1),(2,2,2)]]
    if i==15:return int(s.isprime(p['base']**2+1))
    if i==16:
        a,b=p['m'],p['n']
        return s.simplify(s.Rational(a,3)*s.sqrt(s.Rational(2*a,3*b)))
    if i==17:
        r,h=p['r'],p['h']
        return s.radsimp(s.sqrt(2)*r*h/(h+s.sqrt(2)*r)).expand()
    if i==18:return (p['area']*(7-3*s.sqrt(5))/4).expand()
    if i==19:
        x,y=p['x'],p['y']
        d,r=divmod(2**x*5**y*101-max(x,y),4)
        return 2*d*(d-1)+(r+1)*d
    if i==20:
        n=p['n']
        return 2*((n+6)//7)+2*(n in {2,3,4,6,11,13,18})
    if i==23:
        def weekday(y):return (365*(y-1)+y//4+y//400-y//100+333+p['day'])%7
        return Q(sum(weekday(y)==2 for y in range(2000,2400)),400)
    if i==29:return 8
    if i==30:return 1
    raise ValueError(i)

def main():
    if not __debug__:raise RuntimeError('Assertions required')
    counts=Counter()
    path=(LOG/sys.argv[1] if len(sys.argv)==2 else LOG)/'generator_cases.jsonl'
    for line in path.read_text().splitlines():
        c=json.loads(line)
        if c['kind']=='frozen':continue
        i=ids.index(c['id'])+1
        if c['result']=='ambiguous':
            assert 'two roles' in c['evidence']
            counts['ambiguous']+=1
            continue
        p=c['params']
        if c['result']=='infeasible':
            assert i==5 and p['r']**6>p['r']**2
            counts['infeasible']+=1
            continue
        rhs=c['evidence'].rsplit(' vs ',1)[1]
        assert str(project(i,p))==rhs,(i,c,project(i,p))
        counts['signed only' if i==3 else 'witness only' if i in (11,12) else 'answer probe']+=1
    assert sum(counts.values())==559
    print(json.dumps(counts,sort_keys=True))
if __name__=='__main__':main()
