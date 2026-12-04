from itertools import product
from functools import lru_cache
from fractions import Fraction

ZERO=(0,0)
def pure(k,r): return (k,r) if r else ZERO
def add(x,y):
    i,a=x; j,b=y
    if i==j: return pure(i,a+b)
    return pure(i,a-b) if a>=b else pure(j,b-a)
def mul(x,y): return pure((x[0]+y[0])%3,x[1]*y[1])
def dist(x,y): return abs(x[1]-y[1]) if x[0]==y[0] else x[1]+y[1]
def conv(x,y): return tuple(sum(x[i]*y[(k-i)%3] for i in range(3)) for k in range(3))
def reduce(x):
    k=max(range(3),key=x.__getitem__)
    return pure(k,max(0,2*x[k]-sum(x)))
def coherence_squared(x):
    a,b,c=x
    return Fraction(a*a+b*b+c*c-a*b-b*c-c*a,sum(x)**2)
@lru_cache(None)
def outcomes(xs):
    if len(xs)==1:return frozenset(xs)
    return frozenset(add(a,b) for i in range(1,len(xs)) for a in outcomes(xs[:i]) for b in outcomes(xs[i:]))
def run():
    vals=[ZERO]+[(i,r) for i in range(3) for r in range(1,9)]
    count=0
    for x,y,z in product(vals,repeat=3):
        assert mul(x,add(y,z))==add(mul(x,y),mul(x,z))
        assert mul(mul(x,y),z)==mul(x,mul(y,z))
        a,b,c=x[1],y[1],z[1]
        expected=2*max(0,min(a,b,c,a+c-b)) if len({x[0],y[0],z[0]})==3 else 0
        assert dist(add(add(x,y),z),add(x,add(y,z)))==expected,(x,y,z,expected)
        count+=1
    print('Pure triples checked:',count)
    states=list(product(range(5),repeat=3)); count=0
    for x,y in product(states,repeat=2):
        z=conv(x,y)
        if reduce(x)==ZERO: assert reduce(z)==ZERO
        if sum(x) and sum(y): assert coherence_squared(z)==coherence_squared(x)*coherence_squared(y)
        for k in range(3):
            t=sum(x)-2*x[k]; h=max(0,t)+1
            probe=tuple(h if i==k else 0 for i in range(3))
            assert reduce(tuple(a+b for a,b in zip(x,probe)))==pure(k,h-t)
        count+=1
    print('Extended pairs checked:',count)
    x=(9,1,0); y=(1,0,0)
    for n in range(1,100):
        y=conv(y,x)
        if reduce(y)==ZERO: print('First zero power of (9,1,0):',n);break
    print('Fixed-order outcomes for +3,-3,|3:', sorted(outcomes(((0,3),(1,3),(2,3)))))
if __name__=='__main__':run()