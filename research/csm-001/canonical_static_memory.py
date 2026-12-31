"""WP57 explicit contour bounds and bounded odd-mode retention certificates.
The polynomial constants are intentionally conservative; no simulation or
numeric hydrodynamic limit is inferred from them.
"""
from fractions import Fraction as F
from math import comb,isqrt
from itertools import combinations

def polynomial_sum(poly,q):
    """sum_{r>=0} poly(r)*q^r via Newton forward differences."""
    q=F(q)
    if not 0<=q<1:raise ValueError("geometric parameter outside [0,1)")
    vals=[F(poly(i)) for i in range(7)]
    ans=F(0)
    for j in range(7):
        ans+=vals[0]*q**j/(1-q)**(j+1)
        vals=[b-a for a,b in zip(vals,vals[1:])]
    # All uses have degree <= 6.
    return ans

def constants():
    q=F(19,20)
    if q**10<F(1,2):raise ArithmeticError("decay envelope")
    C2=324*polynomial_sum(lambda r:(2*r+1)**2,q)
    C4=324*19*polynomial_sum(lambda r:(2*r+1)**6,q)
    bad=3*polynomial_sum(lambda r:r**6,F(1,2))
    # |M|=absolute spin sum, Y uses up bits, and ||b||_inf<=2/sqrt(m).
    return 4*C2+bad,C2+bad,16*C4+bad

def sqrt_up(x,scale=10**12):
    x=F(x)
    if x<0:raise ValueError("negative square")
    r=isqrt(x.numerator*scale**2//x.denominator)
    return F(r+(r*r*x.denominator<x.numerator*scale**2),scale)

def canonical_bounds(A):
    A=F(A)
    if A<1024:raise ValueError("only certified sufficiently-low-temperature range")
    V,U2,U4=constants()
    c=1/(1+A**4)
    ratio=4*(4*sqrt_up(2*V)+6)*(1+A**4)/A**2
    v=1/(2*(1+A**8)**2)
    chi_hi=2*ratio*U2
    fourth=16*ratio*U4
    return v,chi_hi,fourth,fourth/v**2,ratio

def bad_probability(n,A):
    A=F(A)
    if type(n) is not int or n<4 or n%2 or A<1024:raise ValueError("invalid torus/temperature")
    r=16/A
    return min(F(1),2*n*n*r**((n+3)//4)/(1-r))

def bounded_witness(H,rho):
    """Use a supplied rigorously lower-bounded rho in (0,1].
    Clipping threshold chosen rationally; binary channel mean clip(Z)/(2L).
    """
    H,rho=F(H),F(rho)
    if H<1 or not 0<rho<=1:raise ValueError("invalid standardized moments")
    L=4*sqrt_up(H)/rho
    return L,rho/(8*L*L),rho/(16*L*L)

def cut_components(n,bits):
    """Dual connected components of primal disagreeing bonds.
    Dual vertices are plaquette lower-left indices on the torus.
    """
    if type(n) is not int or n<4 or len(bits)!=n*n or any(x not in (0,1) for x in bits):
        raise ValueError("invalid spin configuration")
    def ix(r,c):return (r%n)*n+c%n
    edges=set()
    for r in range(n):
        for c in range(n):
            if bits[ix(r,c)]!=bits[ix(r,c+1)]:
                edges.add(tuple(sorted((ix(r-1,c),ix(r,c)))))
            if bits[ix(r,c)]!=bits[ix(r+1,c)]:
                edges.add(tuple(sorted((ix(r,c-1),ix(r,c)))))
    adj={}
    for a,b in edges:
        adj.setdefault(a,set()).add(b);adj.setdefault(b,set()).add(a)
    if any(len(v)%2 for v in adj.values()):raise ArithmeticError("dual graph not even")
    remaining=set(adj);out=[]
    while remaining:
        todo=[remaining.pop()];vs=set(todo)
        while todo:
            for j in adj[todo.pop()]:
                if j not in vs:
                    remaining.remove(j);vs.add(j);todo.append(j)
        out.append(tuple(sorted(e for e in edges if e[0] in vs)))
    return tuple(sorted(out))

def gas(polymers):
    """Exact finite hard-core fixture: (vertex set, fill sites, activity)."""
    P=[(set(v),set(f),F(w)) for v,f,w in polymers]
    if any(w<0 for v,f,w in P):raise ValueError("negative activity")
    weights={}
    for mask in range(1<<len(P)):
        seen=set();w=F(1)
        for i,(v,f,a) in enumerate(P):
            if mask>>i&1:
                if seen&v:w=0;break
                seen|=v;w*=a
        if w:weights[mask]=w
    Z=sum(weights.values())
    return {x:w/Z for x,w in weights.items()}

def connected(polymers,a,b,i,j):
    nodes=[(k,c) for c,x in enumerate((a,b)) for k in range(len(polymers)) if x>>k&1]
    todo=[u for u in nodes if i in polymers[u[0]][1]]
    seen=set(todo)
    while todo:
        u=todo.pop()
        if j in polymers[u[0]][1]:return True
        for v in nodes:
            if v not in seen and set(polymers[u[0]][0])&set(polymers[v[0]][0]):
                seen.add(v);todo.append(v)
    return False

def reflection(n,weights):
    return tuple(weights[((-r)%n)*n+c] for r in range(n) for c in range(n))
