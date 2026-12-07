"""Observation-only decision identification on the exact WP43C ring.
Pure standard library. Physical model is an evaluation oracle, not learner input.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import exp

import controlled_feedback_transport as ring

ACTIONS=(-1,0,1)
STATES=ring.STATES
N=len(STATES)
MIRROR=tuple(STATES.index(tuple(sorted((i+3)%6 for i in x))) for x in STATES)
K=tuple(int(abs(ring.coordinate(x))<2) for x in STATES)
P={u:tuple(tuple(ring.skeleton(x,u).get(y,F(0)) for y in STATES)
           for x in STATES) for u in ACTIONS}


def prior(theta):
    if theta not in (-1,1):raise ValueError("orientation")
    w=[F(2)**(theta*ring.coordinate(x)+4) for x in STATES]
    return tuple(p/sum(w) for p in w)


def step(b,u,z):
    """Unnormalized posterior after one common-clock attempt and binary readout."""
    return tuple(sum(b[i]*P[u][i][j] for i in range(N))*int(K[j]==z) for j in range(N))


def word(theta,actions,labels):
    if len(actions)!=len(labels):raise ValueError("paired actions/labels")
    b=prior(theta)
    for u,z in zip(actions,labels):b=step(b,u,z)
    return sum(b)


def success(theta,u):
    return word(theta,(u,),(1,))


def rank_basis():
    """Close the span of future observable word-probability vectors, exactly."""
    echelon={}; tests=[]; pending=[(tuple(F(1) for _ in STATES),())]
    while pending:
        v,w=pending.pop(0)
        v0=v
        for j,row in sorted(echelon.items()):
            if v[j]:v=tuple(a-v[j]*b for a,b in zip(v,row))
        pivot=next((j for j,x in enumerate(v) if x),None)
        if pivot is None:continue
        echelon[pivot]=tuple(x/v[pivot] for x in v)
        tests.append((w,v0))
        for u,z in product(ACTIONS,(0,1)):
            q=tuple(sum(P[u][i][j]*v0[j] for j in range(N) if K[j]==z) for i in range(N))
            pending.append((q,((u,z),)+w))
    return tests


def learn_best(samples):
    """Learner receives only labelled action/binary outcome counts, no hidden states."""
    if set(samples)!=set(ACTIONS):raise ValueError("all arms required")
    means={u:F(k,n) for u,(k,n) in samples.items() if 0<=k<=n and n>0}
    if len(means)!=len(ACTIONS):raise ValueError("invalid counts")
    return max(ACTIONS,key=lambda u:means[u])


def experiment(theta,n,seed):
    """Reset oracle samples exact Bernoulli observable laws; no state labels."""
    if n<=0:raise ValueError("positive samples")
    rng=Random(seed)
    counts={}
    for u in ACTIONS:
        p=success(theta,u)
        counts[u]=(sum(rng.randrange(p.denominator)<p.numerator for _ in range(n)),n)
    chosen=learn_best(counts)
    return chosen,max(success(theta,u) for u in ACTIONS)-success(theta,chosen)


def paired_probe_bound(n):
    """Error bound for a known two-model family, using just the +1 probe."""
    delta=abs(success(1,1)-success(-1,1))
    return exp(-n*float(delta)**2/2)


def compatible_choice(regret_rows,epsilon):
    """Exact common epsilon-optimal policy set over a finite version space."""
    if not regret_rows:return set()
    return set.intersection(*[{p for p,v in row.items() if v<=epsilon} for row in regret_rows])
