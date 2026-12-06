"""WP43D finite-law and Gaussian reference diagnostics; not a limit replay."""
from collections import defaultdict
from fractions import Fraction as F
from math import log, sqrt, exp, erf, pi
import controlled_feedback_transport as ctl


def kl(p,q):
    ans=0.
    for k,x in p.items():
        if x:
            y=q.get(k,0)
            if not y:return float("inf")
            ans+=float(x)*log(float(x/y))
    return ans


def entropy(p):
    return -sum(float(x)*log(float(x)) for x in p.values() if x)


def binary_kl(p,q):
    if not 0<=p<=1 or not 0<q<1:raise ValueError("interior baseline")
    return kl({0:1-p,1:p},{0:1-q,1:q})


def ceiling(q,budget):
    if not 0<q<1 or budget<0:raise ValueError("valid budget and baseline")
    if budget>=-log(q):return 1.
    lo,hi=q,1.
    for _ in range(60):
        m=(lo+hi)/2
        if binary_kl(m,q)<=budget:lo=m
        else:hi=m
    return lo


def path_laws(steps=2, feedback=True, sensing=True):
    """Full finite common-clock skeleton: seed sign, state path, label word."""
    P,P0,base=defaultdict(F),defaultdict(F),defaultdict(F)
    for seed in (-1,1):
        for x in ctl.STATES:
            mass=F(1,2*len(ctl.STATES))
            def walk(path,word,p,p0,q):
                if len(word)==steps:
                    key=(seed,path,word)
                    P[key]+=p;P0[key]+=p0;base[path]+=q
                    return
                state=path[-1]
                sensor=ctl.sensor(state) if sensing else {0:F(1)}
                for z,k in sensor.items():
                    u=z if feedback and sensing else seed
                    a=ctl.skeleton(state,u)
                    b=ctl.skeleton(state,0)
                    for y,v in b.items():
                        walk(path+(y,),word+(z,),p*k*a[y],p0*k*v,q*k*v)
            walk((x,),(),mass,mass,mass)
    return dict(P),dict(P0),dict(base)


def accounting(steps=2,feedback=True,sensing=True):
    P,P0,base=path_laws(steps,feedback,sensing)
    hist=defaultdict(F);physical=defaultdict(F)
    prefix=defaultdict(F);label=defaultdict(F)
    for (r,x,z),p in P.items():
        hist[r,z]+=p;physical[x]+=p
        for i in range(steps):
            prefix[r,z[:i]]+=p;label[r,z[:i],z[i]]+=p
    # Product reference on P's supported atoms; it also has off-support atoms
    # in more general zero-probability examples. KL uses only P support.
    R={(r,x,z):base[x]*hist[r,z] for r,x,z in P}
    joint_prod={(r,x,z):physical[x]*hist[r,z] for r,x,z in P}
    information=0.
    for (r,x,z),p in P.items():
        for i in range(steps):
            k=ctl.sensor(x[i])[z[i]] if sensing else F(1)
            m=label[r,z[:i],z[i]]/prefix[r,z[:i]]
            information+=float(p)*log(float(k/m))
    return {"P":P,"P0":P0,"base":base,"hist":dict(hist),"physical":dict(physical),
            "R":R,"A":kl(P,P0),"I":information,"total":kl(P,R),
            "path_KL":kl(physical,base),"path_MI":kl(P,joint_prod)}


def compression(P):
    """Full seed/label word and compressed seed-only history, terminal state."""
    full=defaultdict(F);coarse=defaultdict(F)
    hf=defaultdict(F);hc=defaultdict(F)
    for (r,x,z),p in P.items():
        target=int(ctl.coordinate(x[-1])>0)
        full[r,z,target]+=p;coarse[r,target]+=p
        hf[r,z]+=p;hc[r]+=p
    deficit=sum(float(p)*log(float((p/hf[r,z])/(coarse[r,y]/hc[r])))
                for (r,z,y),p in full.items())
    vf=sum(max(full.get((r,z,y),0) for y in (0,1)) for r,z in hf)
    vc=sum(max(coarse.get((r,y),0) for y in (0,1)) for r in hc)
    tv=sum(abs(full.get((r,z,y),0)-hf[r,z]*coarse.get((r,y),0)/hc[r])
           for r,z in hf for y in (0,1))/2
    return deficit,vf,vc,tv


def phi(x):return .5*(1+erf(x/sqrt(2)))


def one_shot(t=.5,chi=.25,rate_time=1.,u=1.,panels=4096):
    if panels%2 or panels<2 or not 0<t<=1 or chi<=0 or rate_time<=0:
        raise ValueError("valid Simpson panels and positive parameters")
    a=2*t/3;v=t-t*t/9;rho=exp(-rate_time)
    def h(p):
        return -(p*log(p) if p else 0)-((1-p)*log(1-p) if p<1 else 0)
    def integrand(w):return exp(-w*w/2)/sqrt(2*pi)*h(phi(a*sqrt(chi/v)*w))
    width=20/panels
    ent=width/3*sum((1 if i in (0,panels) else 4 if i%2 else 2)*integrand(-10+i*width)
                    for i in range(panels+1))
    I=log(2)-ent
    A=chi*rate_time*u*u
    passive=rho*a*chi/sqrt(a*a*chi+v)*sqrt(2/pi)
    displacement=2*chi*u*(1-rho)
    gramian=chi*(1-rho*rho)
    return dict(I=I,A=A,passive=passive,displacement=displacement,
                achieved=passive+displacement,
                combined=sqrt(2*chi*(I+A)),
                split=sqrt(2*chi*I)+sqrt(2*gramian*A),
                optimal_one_shot=passive+sqrt(2*gramian*A))
