"""Exact integer finite-controller synthesis on the WP43C six-site ring.

Two binary memory cells; deterministic prescriptions; per-reading and
nonzero-field prices, not KL or physical energy. Common-clock skeleton.
"""
import itertools as it
from fractions import Fraction as F
import numpy as np
import controlled_feedback_transport as ring

STATES=ring.STATES
D=512 # sensor denominator 4 times transition denominator 128
ACTIONS=(-1,0,1)
SENSORS=("none","sign","magnitude")
C=np.array([ring.coordinate(x)**2 for x in STATES],dtype=np.int64)
P=np.array([[[int(128*ring.skeleton(x,u).get(y,0)) for y in STATES]
             for x in STATES] for u in ACTIONS],dtype=np.int64)
K=np.array([[[4,0] for x in STATES],
            [[int(4*ring.sensor(x)[-1]),int(4*ring.sensor(x)[1])] for x in STATES],
            [[4*int(abs(ring.coordinate(x))<2),4*int(abs(ring.coordinate(x))>=2)] for x in STATES]],dtype=np.int64)
OPTIONS=[(s,f) for s in range(3) for f in it.product(range(2),repeat=2)
         if s or f[0]==f[1]]
FIELDS=list(it.product(range(3),repeat=2))

def stage(mass, opts, fields, P=P, K=K):
    """Mass numerators, output denominator multiplied by D; exact costs in counts."""
    new=np.zeros_like(mass); read=act=0
    for cell,(s,f) in enumerate(opts):
        if s:read+=int(mass[cell].sum())
        for z,j in enumerate(f):
            q=mass[cell]*K[s,:,z]
            new[j]+=q@P[fields[j]]
            if ACTIONS[fields[j]]:act+=int(q.sum())
    return new,read,act # read denom old mass; act denom 4*old mass

def terminal_table(fields, sense_cost, act_cost, P=P, K=K, pd=128, kd=4):
    # Objective units: 100*terminal square + prices in cents, integer scale pd*kd.
    rows=[]
    for s,f in OPTIONS:
        row=np.zeros(len(STATES),dtype=np.int64)
        for z,j in enumerate(f):
            row+=K[s,:,z]*(100*(P[fields[j]]@C)+pd*act_cost*int(ACTIONS[fields[j]]!=0))
        if s:row+=pd*kd*sense_cost
        rows.append(row)
    return np.array(rows)

def solve(sense_cost=10,act_cost=10,allow=(0,1,2),first_allow=None,last_allow=None,forget=False,
          adaptive=True, initial=None, P=P, K=K, pd=128, kd=4):
    """Exact two-stage minimum over all specified deterministic one-bit controllers.
    Costs integer hundredths of squared-coordinate reward.
    With forget=True reset the first-stage memory after acting.
    """
    first_allow=allow if first_allow is None else first_allow
    last_allow=allow if last_allow is None else last_allow
    mass=np.zeros((2,len(STATES)),dtype=np.int64)
    mass[0]=1 if initial is None else initial
    den=int(mass.sum()); best=None
    D=pd*kd
    if den*D*D*(100*int(C.max())+2*(sense_cost+act_cost))>=2**63:
        raise OverflowError("integer enumeration exceeds int64")
    allowed=[i for i,(s,f) in enumerate(OPTIONS) if s in last_allow]
    tables=[terminal_table(a,sense_cost,act_cost,P,K,pd,kd) for a in FIELDS]
    for i,opt in enumerate(OPTIONS):
        if opt[0] not in first_allow:continue
        for a in FIELDS:
            q,r,c=stage(mass,(opt,(0,(0,0))),a,P,K)
            if forget:q=np.stack((q.sum(axis=0),np.zeros(len(STATES),dtype=np.int64)))
            price=D*(D*sense_cost*r+pd*act_cost*c)
            for b,tab in zip(FIELDS,tables):
                scores=q@tab.T
                if adaptive:
                    j,k=[min(allowed,key=lambda v:int(scores[h,v])) for h in range(2)]
                else:
                    # Require identical sensor choice, but memory updates can differ.
                    pairs=[(j,k) for j in allowed for k in allowed if OPTIONS[j][0]==OPTIONS[k][0]]
                    j,k=min(pairs,key=lambda jk:int(scores[0,jk[0]]+scores[1,jk[1]]))
                val=int(scores[0,j]+scores[1,k])+price
                if best is None or val<best[0]:
                    best=(val,opt,a,(OPTIONS[j],OPTIONS[k]),b,q.copy(),r,c)
    val,opt,a,opts,b,q,r,c=best
    final,r1,c1=stage(q,opts,b,P,K)
    loss=F(int(final.sum(axis=0)@C),den*D*D)
    reads=F(r,den)+F(r1,den*D)
    acts=F(c,kd*den)+F(c1,kd*den*D)
    objective=loss+F(sense_cost,100)*reads+F(act_cost,100)*acts
    assert objective==F(val,100*den*D*D)
    return dict(objective=objective,loss=loss,reads=reads,acts=acts,
                first=opt,fields0=tuple(ACTIONS[j] for j in a),
                second=opts,fields1=tuple(ACTIONS[j] for j in b),
                occupancy=q,terminal=final)

def evaluate(policy, sense_cost, act_cost, initial=None):
    """Exact true-model evaluation of a prescribed two-stage controller."""
    mass=np.zeros((2,len(STATES)),dtype=np.int64)
    mass[0]=1 if initial is None else initial
    den=int(mass.sum())
    q,r,c=stage(mass,(policy["first"],(0,(0,0))),tuple(ACTIONS.index(u) for u in policy["fields0"]))
    final,r1,c1=stage(q,policy["second"],tuple(ACTIONS.index(u) for u in policy["fields1"]))
    loss=F(int(final.sum(axis=0)@C),den*D*D)
    return loss+F(sense_cost,100)*(F(r,den)+F(r1,den*D))+F(act_cost,100)*(F(c,4*den)+F(c1,4*den*D))

def calibrated(seed,n):
    """Supervised synthetic row samples, not observation-only identification."""
    if not 1<=n<=1024:raise ValueError("bounded sample count")
    rng=np.random.default_rng(seed)
    pp=np.array([[rng.multinomial(n,row/128) for row in a] for a in P],dtype=np.int64)
    kk=np.array([[rng.multinomial(n,row/4) for row in a] for a in K],dtype=np.int64)
    return pp,kk

def calibration_trial(seed,n,sense_cost=10,act_cost=10):
    pp,kk=calibrated(seed,n)
    learned=solve(sense_cost,act_cost,P=pp,K=kk,pd=n,kd=n)
    return evaluate(learned,sense_cost,act_cost), learned
