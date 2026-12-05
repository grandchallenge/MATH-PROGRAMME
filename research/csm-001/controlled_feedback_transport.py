"""Exact finite checks for weak-field feedback and the WP43C scaling budget.

A six-site canonical uniform ring is used only as a finite algebra oracle.
Time in the uniformized skeleton absorbs the common diffusive rate scale.
No interacting thermodynamic-limit simulation or certification.
"""
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

N = 6
WEIGHTS = (2, 1, -1, -2, -1, 1)
STATES = tuple(combinations(range(N), N//2))
CLOCK = F(16)


def coordinate(x):
    return sum(WEIGHTS[i] for i in x)


def rates(x, field=0):
    """Field exp(log(2)*field*Delta coordinate), field in {-1,0,1}."""
    if field not in (-1, 0, 1) or x not in STATES:
        raise ValueError("six-site sector and bounded field required")
    ans = defaultdict(F)
    occ = set(x)
    for i in range(N):
        j = (i+1) % N
        if (i in occ) != (j in occ):
            y = tuple(sorted(occ ^ {i,j}))
            ans[y] += F(1,2)*F(2)**(field*(coordinate(y)-coordinate(x)))
    return dict(ans)


def skeleton(x, field=0):
    """Common-clock uniformization: include virtual self-transitions."""
    p = {y:q/CLOCK for y,q in rates(x,field).items()}
    p[x] = 1-sum(p.values())
    if p[x] <= 0:
        raise ArithmeticError("clock not large enough")
    return p


def sensor(x):
    """Nondegenerate noisy binary finite test channel."""
    q = F(3,4) if coordinate(x)>0 else F(1,4) if coordinate(x)<0 else F(1,2)
    return {-1:1-q,1:q}


def controlled_law(steps=2, reweight=False, external=False):
    """Exact joint law of observed histories and final state.

    External schedule counterexample: a fair independent field rather than
    field equal to the encountered label. Each stage advances one common
    Poisson-clock transition, not a deterministic physical duration.
    """
    mass = defaultdict(F)
    second = F(0)
    def walk(x, hist, p, weight):
        nonlocal second
        if len(hist)==steps:
            mass[(hist,x)] += p*weight
            second += p*weight*weight
            return
        for label, q in sensor(x).items():
            fields = ((-1,F(1,2)),(1,F(1,2))) if external else ((label,F(1)),)
            for u, prob in fields:
                actual = skeleton(x,u)
                reference = skeleton(x,0) if reweight else actual
                for y, v in reference.items():
                    ratio = actual[y]/v if reweight else F(1)
                    walk(y,hist+((label,u),),p*q*prob*v,weight*ratio)
    for x in STATES:
        walk(x,(),F(1,len(STATES)),F(1))
    return dict(mass),second


def worst_step_second_moment():
    return max(sum(q*q/skeleton(x,0)[y]
                   for y,q in skeleton(x,u).items())
               for x in STATES for u in (-1,1))


def drift_bracket(x):
    """Taylor coefficients in the dimensionless log-rate tilt parameter."""
    deltas = [(coordinate(y)-coordinate(x),q) for y,q in rates(x).items()]
    return sum(q*z for z,q in deltas),sum(q*z*z for z,q in deltas),sum(q*z**3 for z,q in deltas)


def exponent_budget(a=F(1,5), b=F(1,10), shared=True):
    """Positive exponents of errors, ignoring logarithmic factors."""
    a,b = F(a),F(b)
    if min(a,b)<=0:
        raise ValueError("grid grows; jitter shrinks")
    grid = min(F(1,2)-a/2-b,F(1,2)-a-2*b,
               F(3,2)-3*a/2-3*b,2-a-2*b)
    path = min(a/2,b,F(3,2))
    sensor_power = F(1,8) if shared else F(1,2)
    bad = min(grid,path,sensor_power)
    return grid,path,bad,min(bad/2,path,F(1,4))
