"""WP43 finite probability and exponent arithmetic; no trajectory simulation."""
from fractions import Fraction as F
from math import log, sqrt


def finite_policy(slot_laws, choose):
    """Return transcript masses and expected visits under a finite latent fiber."""
    leaves, visits = {}, {}
    def walk(prefix, weight):
        s = choose(prefix)
        if s is None:
            leaves[prefix] = leaves.get(prefix, F(0)) + weight
            return
        if type(s) is not int or not 0 <= s < len(slot_laws):
            raise ValueError("invalid slot")
        if s in {a for a, b in prefix}:
            raise ValueError("fresh slots required")
        law = {k: F(v) for k, v in slot_laws[s].items()}
        if sum(law.values()) != 1 or min(law.values(), default=0) < 0:
            raise ValueError("invalid probability law")
        visits[s] = visits.get(s, F(0)) + weight
        for z, p in law.items():
            if p:
                walk(prefix + ((s, z),), weight*p)
    walk((), F(1))
    return leaves, visits


def finite_kl(p, q):
    """KL diagnostic with exact masses and floating logarithms."""
    result = 0.0
    for k, v in p.items():
        if v:
            if not q.get(k, 0):
                return float("inf")
            result += float(v)*log(float(v/q[k]))
    return result


def policy_kl(slot_p, slot_q, choose):
    """Direct transcript KL and its actual-law chain sum."""
    p, visits = finite_policy(slot_p, choose)
    q, _ = finite_policy(slot_q, choose)
    return finite_kl(p, q), sum(float(w)*finite_kl(slot_p[s], slot_q[s])
                                for s, w in visits.items())


def selected_cost(visits, costs):
    """Exact expectation of a nonnegative slot cost under actual reach masses."""
    if any(F(c) < 0 for c in costs):
        raise ValueError("costs nonnegative")
    return sum(w*F(costs[s]) for s,w in visits.items())


def crossing_parameters(V, J, x):
    """Finite algebra for the two-sided bounded-jump exponential envelope."""
    if V <= 0 or J < 0 or x <= 0:
        raise ValueError("positive bracket budget and threshold required")
    theta = min(sqrt(x/V), 1/J) if J else sqrt(x/V)
    z = 2*sqrt(V*x)+2*J*x
    return theta, z


def power_budget(ell):
    """Positive exponents for the grid proof, ignoring the displayed log factor."""
    ell = F(ell)
    if not 0 <= ell < F(1,4):
        raise ValueError("proved depth regime is 0<=ell<1/4")
    a = (1+ell)/5
    b = a/2
    return a,b,{
        "sensor": F(1,2)-ell,
        "rounding": a/2-ell/2,
        "jump_modulus": F(3,2)-ell/2,
        "jitter": b-ell/2,
        "drift": F(1,2)-a/2-b,
        "bracket": F(1,2)-a-2*b,
        "cubic": F(3,2)-3*a/2-3*b,
        "continuum": 2-a-2*b,
    }


def binary_menu_time(stage, prefix, depth):
    """Distinct time of a binary-prefix slot on the unit horizon."""
    if not 0 <= stage < depth or not 0 <= prefix < 2**stage:
        raise ValueError("invalid binary prefix")
    return (F(stage)+F(prefix,2**stage))/depth
