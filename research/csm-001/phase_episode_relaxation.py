"""WP52: explicit episode comparison budgets and finite reversible relaxation oracle."""
from fractions import Fraction as F
from math import isqrt

def sqrt_up(x,scale=10**18):
    x=F(x)
    if x<0:raise ValueError("nonnegative square required")
    k=isqrt(x.numerator*scale**2//x.denominator)
    if k*k*x.denominator<x.numerator*scale**2:k+=1
    return F(k,scale)

def finite_energy_constants(aligned):
    """A=exp(2 beta); each flipped spin changes at most four bonds."""
    A=F(aligned)
    if A<1:raise ValueError("ferromagnetic aligned weight required")
    return 1/(1+A**4),A**8

def centered_indicator(states,local,sign,plus,minus):
    plus,minus=F(plus),F(minus)
    if not 0<=plus<=1 or not 0<=minus<=1:raise ValueError("invalid phase probabilities")
    out=[]
    for x in states:
        s=sign(x)
        if s not in (-1,0,1):raise ValueError("invalid phase")
        out.append(F(int(bool(local(x))))-((1+s)*plus+(1-s)*minus)/2)
    return out

def apply(P,f):
    return [sum(F(a)*b for a,b in zip(row,f)) for row in P]

def reversible(P,pi):
    n=len(pi)
    return (n>0 and len(P)==n and sum(pi)==1 and min(pi)>0
        and all(len(r)==n and sum(r)==1 and min(r)>=0 for r in P)
        and all(pi[i]*P[i][j]==pi[j]*P[j][i] for i in range(n) for j in range(n)))

def relaxation_oracle(P,pi,indicators,steps):
    """Exact discrete reversible surrogate: sum of norms after steps.
    NOT a numerical evaluation of the continuous-time bilayer semigroup."""
    if not reversible(P,pi) or type(steps) is not int or steps<0 or any(len(f)!=len(pi) for f in indicators):
        raise ValueError("invalid reversible fixture")
    values=[]
    for f in indicators:
        v=list(map(F,f))
        for _ in range(steps):v=apply(P,v)
        values.append(sum(p*x*x for p,x in zip(pi,v)))
    return sum(map(sqrt_up,values)),tuple(values)

def episode_budget(initial,slip,prop,D,episodes,word_cap):
    """Joint TV and mean conditional TV; includes the latent initial phase.
    word_cap bounds number of possible words per episode for a fixed seed."""
    initial,slip,prop,D=map(F,(initial,slip,prop,D))
    if any(not 0<=x<=1 for x in (initial,slip,prop)) or D<0 or type(episodes) is not int or episodes<1 or type(word_cap) is not int or word_cap<1:
        raise ValueError("invalid episode contract")
    parts=[]
    for i in range(1,episodes):
        parts.append(min(F(1),2*prop+slip+sqrt_up(2*word_cap**i)*D/2))
    joint=min(F(1),initial+sum(parts))
    return joint,min(F(1),2*joint),tuple(parts)

def tv(p,q):
    return sum(abs(F(p.get(x,0))-F(q.get(x,0))) for x in set(p)|set(q))/2

def phase_belief(prior,likelihoods):
    """Each likelihood is the probability of a whole episode word given phase."""
    p=F(prior)
    if not 0<=p<=1:raise ValueError("invalid prior")
    for a,b in likelihoods:
        a,b=F(a),F(b)
        if not 0<=a<=1 or not 0<=b<=1:raise ValueError("invalid likelihood")
        w=p*a;v=(1-p)*b
        if w+v==0:raise ValueError("zero evidence")
        p=w/(w+v)
    return p

def surrogate(epsilon):
    """Four states: phase +/- and within-phase bit 0/1.
    Each step first resamples bit, then flips phase with probability epsilon.
    Uniform stationary reversible law; phase flip probability tends to zero."""
    e=F(epsilon)
    if not 0<=e<=F(1,2):raise ValueError("invalid epsilon")
    states=[(s,b) for s in (-1,1) for b in (0,1)]
    P=[[F(1,2)*(1-e if x[0]==y[0] else e) for y in states] for x in states]
    return states,P,[F(1,4)]*4
