"""A fresh witness task derived from the 389 calculation, without a golden answer."""
from tempfile import TemporaryDirectory
from pathlib import Path
from kernel import Run,need

def f(x): return x**3+2*x*x-8*x+2

def valid_prime(p):
    return type(p) is int and 2<=p<=97 and all(p%i for i in range(2,p))

def no_root(p,args):
    return valid_prime(p) and all(f(x)%p for x in range(p))

def one_root(pair,args):
    if type(pair)!=list or len(pair)!=2: return False
    p,x=pair
    return valid_prime(p) and type(x) is int and [i for i in range(p) if f(i)%p==0]==[x]

def joint(v,args):
    return v=='irreducible-Q-and-distinct-reduction-profiles' and args[0]!=args[1][0]

checks={'none':no_root,'one':one_root,'conclusion':joint}
graph={'none':[],'one':[],'conclusion':['none','one']}
def setup(path):
    return Run(path,graph,dict.fromkeys(graph),{k:[k] for k in graph},6,
               '389-cubic-v1',checks)
def submit(db,r,k,v,ps=()):
    db.step('start',r,k,k,ps)
    db.step('return',r,k,value=v)

if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'db'
        db=setup(path)
        submit(db,'bad','none',3)
        need('bad' not in db.step()['live'],'invalid witness')
        # Search by explicit evaluation. Verifiers accept any admissible primes.
        candidates=[(p,[x for x in range(p) if not f(x)%p])
                    for p in range(3,98) if valid_prime(p)]
        a,b=[p for p,xs in candidates if not xs][:2]
        y=next([p,xs[0]] for p,xs in candidates if len(xs)==1)
        submit(db,'a','none',a)
        submit(db,'y','one',y)
        claim='irreducible-Q-and-distinct-reduction-profiles'
        submit(db,'old','conclusion',claim,['a','y'])
        need(not db.step()['missing'],'join')
        db.step('withdraw','a','@host')
        db=setup(path)
        need(set(db.step()['missing'])=={'none','conclusion'},'cut')
        submit(db,'b','none',b)
        need(db.step()['missing']==['conclusion'],'silent rebinding')
        submit(db,'new','conclusion',claim,['b','y'])
        need(not db.step()['missing'],'recovery')
        print('PASS: no-root primes',a,b,'unique root [prime,x]',y,db.step())
