"""Exact integer finite-controller synthesis on the WP43C six-site ring.

Two binary memory cells; deterministic prescriptions; per-reading and
nonzero-field prices, not KL or physical energy. Common-clock skeleton.
Only the Python standard library is required.
"""
import itertools as it
from fractions import Fraction as F
from random import Random
from bisect import bisect_right
from itertools import accumulate
import controlled_feedback_transport as ring

STATES=ring.STATES
N=len(STATES)
D=512
ACTIONS=(-1,0,1)
SENSORS=("none","sign","magnitude")
C=[ring.coordinate(x)**2 for x in STATES]
P=[[[int(128*ring.skeleton(x,u).get(y,0)) for y in STATES]
    for x in STATES] for u in ACTIONS]
K=[[[4,0] for x in STATES],
   [[int(4*ring.sensor(x)[-1]),int(4*ring.sensor(x)[1])] for x in STATES],
   [[4*int(abs(ring.coordinate(x))<2),4*int(abs(ring.coordinate(x))>=2)] for x in STATES]]
OPTIONS=[(s,f) for s in range(3) for f in it.product(range(2),repeat=2)
         if s or f[0]==f[1]]
FIELDS=list(it.product(range(3),repeat=2))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def stage(mass, opts, fields, P=P, K=K):
    """Mass numerators; output denominator multiplied by the row denominators."""
    new=[[0]*N for _ in range(2)]; read=act=0
    for cell,(s,f) in enumerate(opts):
        if s:read+=sum(mass[cell])
        for z,j in enumerate(f):
            q=[a*row[z] for a,row in zip(mass[cell],K[s])]
            for i,a in enumerate(q):
                if a:
                    for k,p in enumerate(P[fields[j]][i]):
                        new[j][k]+=a*p
            if ACTIONS[fields[j]]:act+=sum(q)
    return new,read,act

def terminal_table(fields,sense_cost,act_cost,P=P,K=K,pd=128,kd=4):
    """Objective units: 100*terminal square plus prices, scaled by pd*kd."""
    future=[[100*dot(row,C)+pd*act_cost*int(ACTIONS[a]!=0)
             for row in P[a]] for a in fields]
    return [[K[s][i][0]*future[f[0]][i]+K[s][i][1]*future[f[1]][i]
             +pd*kd*sense_cost*int(bool(s)) for i in range(N)] for s,f in OPTIONS]

def initial_mass(initial):
    w=[1]*N if initial is None else list(initial)
    if len(w)!=N or any(not isinstance(x,int) or x<0 for x in w) or not sum(w):
        raise ValueError("initial must be nonnegative integer weights")
    return [w,[0]*N]

def solve(sense_cost=10,act_cost=10,allow=(0,1,2),first_allow=None,last_allow=None,
          forget=False,adaptive=True,initial=None,P=P,K=K,pd=128,kd=4):
    """Exact two-stage minimum over specified deterministic one-bit controllers."""
    first_allow=allow if first_allow is None else first_allow
    last_allow=allow if last_allow is None else last_allow
    mass=initial_mass(initial)
    den=sum(mass[0]); best=None
    scale=pd*kd
    allowed=[i for i,(s,f) in enumerate(OPTIONS) if s in last_allow]
    pairs=[(j,k) for j in allowed for k in allowed if OPTIONS[j][0]==OPTIONS[k][0]]
    tables=[terminal_table(a,sense_cost,act_cost,P,K,pd,kd) for a in FIELDS]
    for opt in OPTIONS:
        if opt[0] not in first_allow:continue
        for a in FIELDS:
            q,r,c=stage(mass,(opt,(0,(0,0))),a,P,K)
            if forget:q=[[x+y for x,y in zip(*q)],[0]*N]
            price=scale*(scale*sense_cost*r+pd*act_cost*c)
            for b,tab in zip(FIELDS,tables):
                scores=[[dot(row,t) for t in tab] for row in q]
                if adaptive:
                    j,k=[min(allowed,key=scores[h].__getitem__) for h in range(2)]
                else:
                    j,k=min(pairs,key=lambda jk:scores[0][jk[0]]+scores[1][jk[1]])
                val=scores[0][j]+scores[1][k]+price
                if best is None or val<best[0]:
                    best=(val,opt,a,(OPTIONS[j],OPTIONS[k]),b,q,r,c)
    if best is None:raise ValueError("empty feasible controller class")
    val,opt,a,opts,b,q,r,c=best
    final,r1,c1=stage(q,opts,b,P,K)
    loss=F(sum(dot(row,C) for row in final),den*scale*scale)
    reads=F(r,den)+F(r1,den*scale)
    acts=F(c,kd*den)+F(c1,kd*den*scale)
    objective=loss+F(sense_cost,100)*reads+F(act_cost,100)*acts
    assert objective==F(val,100*den*scale*scale)
    return dict(objective=objective,loss=loss,reads=reads,acts=acts,
                first=opt,fields0=tuple(ACTIONS[j] for j in a),
                second=opts,fields1=tuple(ACTIONS[j] for j in b),
                occupancy=q,terminal=final,forget=forget)

def evaluate(policy,sense_cost,act_cost,initial=None):
    """Exact true-model evaluation of a prescribed two-stage controller."""
    mass=initial_mass(initial); den=sum(mass[0])
    q,r,c=stage(mass,(policy["first"],(0,(0,0))),tuple(ACTIONS.index(u) for u in policy["fields0"]))
    if policy.get("forget"):q=[[x+y for x,y in zip(*q)],[0]*N]
    final,r1,c1=stage(q,policy["second"],tuple(ACTIONS.index(u) for u in policy["fields1"]))
    loss=F(sum(dot(row,C) for row in final),den*D*D)
    return loss+F(sense_cost,100)*(F(r,den)+F(r1,den*D))+F(act_cost,100)*(F(c,4*den)+F(c1,4*den*D))

def calibrated(seed,n):
    """Supervised synthetic row samples; exact integer categorical sampling."""
    if not 1<=n<=1024:raise ValueError("bounded sample count")
    rng=Random(seed)
    def sample(row):
        cumulative=list(accumulate(row));counts=[0]*len(row)
        for _ in range(n):
            counts[bisect_right(cumulative,rng.randrange(cumulative[-1]))]+=1
        return counts
    return ([[sample(row) for row in a] for a in P],
            [[sample(row) for row in a] for a in K])

def calibration_trial(seed,n,sense_cost=10,act_cost=10):
    pp,kk=calibrated(seed,n)
    learned=solve(sense_cost,act_cost,P=pp,K=kk,pd=n,kd=n)
    return evaluate(learned,sense_cost,act_cost),learned
