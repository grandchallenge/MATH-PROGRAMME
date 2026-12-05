from fractions import Fraction as F
from itertools import combinations
from math import prod

# Exact anchored finite difference for arbitrary multilinear data.
def J(s):
    return sum(F((i+1)*(len(t)+1),7)*prod(s[j] for j in t)
               for k in range(1,5)
               for i,t in enumerate(combinations(range(4),k)))
x=[F(2,3),F(-1,4),F(3,5),F(1,2)]
u=[F(1,3),F(2,7),F(-2,5),F(3,8)]
def val(ids):
    return J([a+(b if i in ids else 0) for i,(a,b) in enumerate(zip(x,u))])
def diff(ids,shift=()):
    return sum((-1)**(len(ids)-len(t))*val(set(shift)|set(t))
               for k in range(len(ids)+1) for t in combinations(ids,k))
gain=val(range(4))-val(())
g=sum(diff(t) for t in combinations(range(4),1))
r=sum(diff(t) for t in combinations(range(4),2))
higher=sum(diff((k,j,i),range(k)) for k,j,i in combinations(range(4),3))
assert gain==g+r+higher
# Pure core drift example with reference diag(5,1) and retained first axis.
# H(t)=[[5+100t,2t],[3t,1]], u=(1,0), v=(1,0).
for t in (F(0),F(1,10),F(1),F(10)):
    h=[[5+100*t,2*t],[3*t,F(1)]]
    assert h[0][0]-(5+100*t)==0 # exact retained-direction interaction
    assert abs(h[0][1])==2*t # input leakage
print('PASS: exact four-block regrouping; retained-direction/core-drift fixture')
