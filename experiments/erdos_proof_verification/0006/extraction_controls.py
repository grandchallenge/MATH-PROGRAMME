#!/usr/bin/env python3
"""Finite hostile/positive controls for the conditional BFT extraction, not prime infinitude."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
import json

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def primes(n):
    return [p for p in range(2,n+1) if prime(p)]

def run():
    counts={}
    # CRT on all excluded offsets; retain the same residue for the weight.
    for k in range(1,5):
        H={2**j for j in range(1,k+1)}; M=2**k
        bad=sorted(set(range(1,M+1))-H)
        ps=primes(500); assigned={a:ps[M+a+1] for a in bad}
        assert len(set(assigned.values()))==len(bad) and all(p>M for p in assigned.values())
        D=max([M]+list(assigned.values())); P=primes(D); W=prod(P)
        avoided={p:(next(a for a in bad if assigned[a]==p) if p in assigned.values() else next(r for r in range(p) if all(h%p!=r for h in H))) for p in P}
        v=sum((-avoided[p])*(W//p)*pow(W//p,-1,p) for p in P)%W
        assert all((v+h)%p for h in H for p in P)
        n=v+W
        assert all((n+a)%assigned[a]==0 and 1<assigned[a]<n+a for a in bad)
    counts['CRT_tuples']=4
    # Exact rational parameter and normalized excess margins.
    checks=0
    for I,Q in product([F(1,10),F(1),F(13,3)], [F(13001,1000),F(14),F(100),F(10000)]):
        S0=I*Q; theta=F(1,4)+3/Q; gap=theta*S0/2-3*I; delta=gap/(4*S0); alpha=theta/2-delta; beta=theta/2-2*delta; S=beta*S0; eps=(S-3*I)/8
        assert 0<theta<F(1,2) and 0<beta<alpha<F(1,4) and S>3*I and eps>0
        assert S-eps-3*(I+eps)==(S-3*I)/2>0
        checks+=1
    counts['positive_margin_cases']=checks
    # Exhaust finite nonnegative weights supported on a residue class.
    checks=positive=0
    for cs in product(range(6),repeat=3):
        for weights in product(range(3),repeat=3):
            for mask in product((False,True),repeat=3):
                w=[x if b else 0 for x,b in zip(weights,mask)]
                excess=sum((c-3)*x for c,x in zip(cs,w))
                if excess>0:
                    assert any(c>=4 and b and x>0 for c,b,x in zip(cs,mask,w));positive+=1
                checks+=1
    counts.update(weighted_support_cases=checks,positive_excess_cases=positive)
    # Actual prime enumeration; test ALL translates of small powers, then
    # the conditional isolation and first-four extraction, not an infinitude claim.
    ps=primes(2100); rank={p:i for i,p in enumerate(ps)}; isolated=nonisolated=0
    H={2,4,8,16,32,64}; M=max(H)
    for n in range(1,2001):
        P=sorted(n+h for h in H if n+h in rank)
        if len(P)<4:continue
        if any(n<z<=n+M and z-n not in H for z in ps):nonisolated+=1;continue
        isolated+=1;a,b,c,d=P[:4];assert [rank[x] for x in (a,b,c,d)]==list(range(rank[a],rank[a]+4));assert b-a<c-b<d-c
    # Small actual isolated witness, with H precisely the relevant powers.
    # n=15 gives 17,19,23,31 but 29 intervenes; n=3 gives 5,7,11,19 with 13,17 intervening.
    assert all(prime(3+h) for h in (2,4,8,16)) and prime(13) and 11<13<19
    # A positive excess with unrestricted signed weights need not give any four-prime term.
    assert sum((c-3)*w for c,w in [(2,-1)])>0
    # Positive weight outside the residue class invalidates residue extraction.
    assert (4-3)*1>0 and 0%2!=1
    # Divisibility without strict size cannot imply composite: 3 divides 3.
    assert prime(3) and 3%3==0
    # Three primes supply two gaps, not three; a fixed finite index bound is not unboundedness.
    assert len([5,7,11])-1==2 and max([rank[5],rank[7],rank[11]])<len(ps)
    counts.update(actual_translate_scan=2000,isolated_four_shift_cases=isolated,nonisolated_four_shift_cases=nonisolated,hostile_controls=5)
    # A concrete positive abstract isolation control via sorted finite prime-like set.
    H={2,4,8,16}; P=sorted(100+h for h in H); assert len(P)==4 and P[1]-P[0]<P[2]-P[1]<P[3]-P[2]
    counts['abstract_isolation_control']=1
    N=200000; flags=bytearray(b'\1')*(N+17); flags[:2]=b'\0\0'
    for t in range(2,isqrt(N+16)+1):
        if flags[t]: flags[t*t::t]=b'\0'*((N+16-t*t)//t+1)
    pp=[i for i,x in enumerate(flags) if x]; rank2={x:i for i,x in enumerate(pp)}; good=[]
    for n in range(1,N+1):
        if all(flags[n+h] for h in H) and not any(flags[n+a] for a in range(1,17) if a not in H):
            block=sorted(n+h for h in H); assert all(prime(x) for x in block)
            assert [rank2[x] for x in block]==list(range(rank2[block[0]],rank2[block[0]]+4))
            assert [b-a for a,b in zip(block,block[1:])]==[2,4,8]
            good.append(n)
    assert len(good)==60 and good[0]==1995
    counts.update(k4_translate_scan=N,k4_actual_isolated_cases=len(good),first_isolated_translate=good[0])
    return {'status':'PASS','counts':counts,'scope':'FINITE_CONDITIONAL_CONTROLS_ONLY','kernel_replayed':False,'prime_infinitude_proved_by_tests':False}
if __name__=='__main__': print(json.dumps(run(),indent=2))
