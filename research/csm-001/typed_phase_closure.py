"""WP50 typed stochastic instruments and phase-sensitive dynamic closure.
Exact finite arithmetic, not a thermodynamic-limit computation.
"""
from fractions import Fraction as F

def tv(p,q):
    return sum(abs(F(p.get(x,0))-F(q.get(x,0))) for x in set(p)|set(q))/2

def push(law,c):
    out={}
    for x,v in law.items():
        k=c(x);out[k]=out.get(k,F(0))+v
    return out

def instrument_defect(row,coarse_row,c):
    """Rows are probability laws over (next state, output label)."""
    if any(v<0 for v in row.values()) or any(v<0 for v in coarse_row.values()) or sum(row.values())!=1 or sum(coarse_row.values())!=1:
        raise ValueError("normalized probability instruments required")
    return tv(push(row,lambda pair:(c(pair[0]),pair[1])),coarse_row)

def posterior_bound(joint,reference):
    """Actual-history mean conditional TV; arbitrary law on reference-null history."""
    histories={h for h,z in joint}|{h for h,z in reference}
    labels={z for h,z in joint}|{z for h,z in reference}
    if not labels or sum(joint.values())!=1 or sum(reference.values())!=1:raise ValueError("invalid joint laws")
    out=F(0)
    for h in histories:
        p={z:joint.get((h,z),F(0)) for z in labels};q={z:reference.get((h,z),F(0)) for z in labels}
        a,b=sum(p.values()),sum(q.values())
        if not a:continue
        if b:out+=a*tv({z:x/a for z,x in p.items()},{z:x/b for z,x in q.items()})
        else:out+=a # worst possible choice
    return out,min(F(1),2*tv(joint,reference))

def phase_channel(sign,amplitude,reveal):
    a,t=F(amplitude),F(reveal)
    if sign not in (-1,1) or not 0<=a<=1 or not 0<=t<=1:raise ValueError("invalid phase channel")
    return {"+":t*(F(1,2)+sign*a/6),"-":t*(F(1,2)-sign*a/6),"e":1-t}

def phase_filter(prior,amplitude,reveal,labels):
    p=F(prior)
    if not 0<=p<=1:raise ValueError("invalid prior")
    P=phase_channel(1,amplitude,reveal);Q=phase_channel(-1,amplitude,reveal)
    for z in labels:
        if z not in P:raise ValueError("invalid label")
        w=p*P[z];v=(1-p)*Q[z]
        if w+v==0:raise ValueError("zero evidence")
        p=w/(w+v)
    pred={z:p*P[z]+(1-p)*Q[z] for z in P}
    return p,pred

def band_budget(canonical,amplitude,epsilon,horizon,queries,reveal):
    """Canonical distribution over integer magnetization M, indexed by up count.
    epsilon>0, half-band includes its boundary; actual fresh anonymous queries.
    """
    a,e,T,t=map(F,(amplitude,epsilon,horizon,reveal))
    m=len(canonical)-1
    if m<2 or sum(canonical)!=1 or min(canonical)<0 or not 0<a<=1 or not 0<e<a or F(2,m)>e/2 or T<0 or type(queries) is not int or queries<0 or not 0<=t<=1:
        raise ValueError("invalid phase-band contract")
    b=sum(p for i,p in enumerate(canonical) if abs(F(abs(2*i-m),m)-a)>=e/2)
    bad=min(F(1),(1+m*T)*b)
    joint=min(F(1),bad+queries*t*e/6) if queries else F(0)
    return b,bad,joint,min(F(1),2*joint)

def saturated_budget(canonical,aligned,horizon,queries):
    """Special exact fully ordered initial states, on the square torus L>=4.
    Two broken four-bond stars per accepted rung; aligned=e^(2 beta).
    """
    T=F(horizon);A=F(aligned);m=len(canonical)-1
    from math import isqrt
    if m<16 or isqrt(m)**2!=m or isqrt(m)%2 or sum(canonical)!=1 or min(canonical)<0 or canonical[0]!=canonical[-1] or A<1 or T<0 or type(queries) is not int or queries<0:
        raise ValueError("invalid saturated reference")
    b=1-canonical[0]-canonical[-1]
    rate=F(m)/(1+A**8)
    joint=min(F(1),b+T*rate) if queries else F(0)
    return b,rate,joint,min(F(1),2*joint)
