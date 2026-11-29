from fractions import Fraction as F
from random import Random
from itertools import combinations
r=Random(3592)
checks=0
for _ in range(1000):
    # Rational synthetic affine costs, including coincident lines.
    L=[(r.randrange(-8,9),r.randrange(-8,9),i) for i in range(r.randrange(2,17))]
    def choose(a):
        return min(L,key=lambda z:(z[0]+a*z[1],z[1],z[2]))
    cuts=sorted({F(0),F(20)}|{F(b-a,m-n) for (a,m,_),(b,n,_) in combinations(L,2)
                             if m!=n and 0<F(b-a,m-n)<20})
    wins=[]
    for x,y in zip(cuts,cuts[1:]):
        assert choose(x)==choose((x+y)/2)
        wins.append(choose(x))
        checks+=1
    compressed=[v for i,v in enumerate(wins) if i==0 or v!=wins[i-1]]
    assert all(a[1]>b[1] for a,b in zip(compressed,compressed[1:]))
    assert len(compressed)<=len(L)
print(checks,'exact affine-envelope interval/tie checks')
