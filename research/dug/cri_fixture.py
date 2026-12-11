"""Exact finite fixtures; not a real-world DUG benchmark."""
from fractions import Fraction
from itertools import product
import json

def prefix_decide(x,y,b):
    # Bob alone learns decision. One Alice bit and one Bob
    # stop/continue bit charged per round, including final acknowledgement.
    for k in range(1,b+1):
        shift=b-k
        a,c=x>>shift,y>>shift
        if a!=c or k==b:
            return a>=c,k
    raise AssertionError

def interval_decide(x,y,b,drift=0):
    # doubled score is 2(x-y)+1, with a uniform integer error budget
    for k in range(b+1):
        shift=b-k
        lo=(x>>shift)<<shift
        hi=lo+(1<<shift)-1
        lower=2*(lo-y)+1-drift
        upper=2*(hi-y)+1+drift
        if lower>0:return "admit",k
        if upper<0:return "reject",k
    return "defer",b

def threshold_fixture():
    rows=[]
    for b in range(1,9):
        n=1<<b
        sent=0; interval_sent=0; decisions=0
        for x,y in product(range(n),repeat=2):
            decision,k=prefix_decide(x,y,b)
            assert decision==(x>=y)
            sent+=k
            verdict,j=interval_decide(x,y,b)
            assert verdict==("admit" if x>=y else "reject")
            interval_sent+=j
            # A robust interval never returns the wrong sign over the cell.
            robust,j=interval_decide(x,y,b,drift=2)
            if robust=="admit": assert 2*(x-y)+1-2>0
            if robust=="reject": assert 2*(x-y)+1+2<0
            decisions+=1
        expected=2*(1-Fraction(1,n))
        assert Fraction(sent,decisions)==expected
        # All pairs of distinct sender values are distinguished by y=larger.
        for a in range(n):
            for c in range(a+1,n):
                assert (a>=c)!=(c>=c)
        rows.append({"bits":b,"pairs":decisions,
                     "one_way_fixed_bits":b,
                     "prefix_forward_mean":str(expected),
                     "prefix_total_mean":str(2*expected),
                     "prefix_total_worst":2*b,
                     "interval_forward_mean":str(Fraction(interval_sent,decisions))})
    return rows

def stable_partition_fixture():
    # A safe label at present does not establish equivalence after a move.
    label=[1,1,0]
    transition=[0,2,2]
    classes=label[:]
    sizes=[len(set(classes))]
    for _ in range(len(label)):
        keys=[(label[x],classes[transition[x]]) for x in range(len(label))]
        ids={k:i for i,k in enumerate(sorted(set(keys)))}
        nxt=[ids[k] for k in keys]
        if all((classes[i]==classes[j])==(nxt[i]==nxt[j])
               for i,j in product(range(len(label)),repeat=2)):
            break
        classes=nxt
        sizes.append(len(set(classes)))
    assert sizes==[2,3]
    return {"initial_classes":2,"stable_classes":3,
            "example_labels":label,"transition":transition}

def compatibility_fixture():
    # Pairwise compatibility is insufficient for a general set-valued decision.
    choices=[{"a","b"},{"b","c"},{"a","c"}]
    assert all(choices[i]&choices[j] for i in range(3) for j in range(i+1,3))
    assert not set.intersection(*choices)
    return {"pairwise_compatible":True,"jointly_compatible":False}

if __name__=="__main__":
    result={"support_class":"exact_finite_fixture",
            "threshold":threshold_fixture(),
            "continuation":stable_partition_fixture(),
            "set_valued":compatibility_fixture(),
            "high_rank_constant_decision":
            "H=I+11^T, coordinate basis proposals, all entries positive; rank n by spectrum 1,n+1; zero input-dependent bits given public model"}
    print(json.dumps(result,indent=2,sort_keys=True))
