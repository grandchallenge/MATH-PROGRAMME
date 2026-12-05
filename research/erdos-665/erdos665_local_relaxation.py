"""Exact modular witnesses for the non-Boolean incidence relaxation, q=15."""
import numpy as np
from math import prod

def witness(q,p,e):
    M=p**e; v=q*q+q+1; m=v-1
    assert q%4==3 and q%p==0
    I=np.eye(v,dtype=np.int64); one=np.ones(v,dtype=np.int64)
    def inv(a): return pow(int(a)%M,-1,M)
    def refl(d): return (I-2*inv(d@d)*np.outer(d,d))%M
    root=next(r for r in range(M) if r%p==p-1 and (r*r-v)%M==0)
    d=one.copy(); d[-1]-=root; H=refl(d)
    assert np.array_equal(H@one%M, (I[:,-1]*root)%M)
    a,b=next((a,b) for a in range(M) for b in range(M) if (a*a+b*b+1)%M==0)
    E=np.array([[1,0,inv(2),0],[0,1,0,inv(2)],[a,-b,-a*inv(2),b*inv(2)],[b,a,-b*inv(2),-a*inv(2)]],dtype=np.int64)%M
    G=np.roll(np.eye(4,dtype=np.int64),2,axis=0)
    assert np.array_equal(E.T@E%M,G)
    T=(E@np.diag([q,q,1,1])@G@E.T)%M
    B=np.zeros((v,v),dtype=np.int64)
    for j in range(0,m,4): B[j:j+4,j:j+4]=T
    B[-1,-1]=q+1
    A=(H@B@H)%M
    rng=np.random.default_rng(665)
    x=np.zeros(v,dtype=np.int64); x[:q]=1
    y=np.zeros(v,dtype=np.int64); y[:2*q]=1; y[2*q:2*q+q*(q-1)//2]=2
    target=(q*I+1)%M
    assert y.sum()==q*(q+1) and y@y==2*q*q
    for _ in range(100):
        Ap=A[:,rng.permutation(v)]; u=Ap@x%M
        if np.any(u%p): break
    else: raise AssertionError('column search')
    for _ in range(100):
        Ar=Ap[rng.permutation(v),:]; u=Ar@x%M
        if (u@y)%p: break
    else: raise AssertionError('row search')
    A=refl(u-y)@Ar%M
    verify(A,x,y,q,M)
    return A,x,y,M

def verify(A,x,y,q,M):
    v=len(x); I=np.eye(v,dtype=np.int64); one=np.ones(v,dtype=np.int64)
    target=(q*I+1)%M
    assert np.array_equal(A@A.T%M,target) and np.array_equal(A.T@A%M,target)
    assert np.array_equal(A@one%M,((q+1)*one)%M) and np.array_equal(A.T@one%M,((q+1)*one)%M)
    assert np.array_equal(A@x%M,y%M) and np.array_equal(A.T@y%M,q*(x+one)%M)
    print(f'q={q}, modulus={M}, dimension={v}, non-Boolean entries={np.count_nonzero((A!=0)&(A!=1))}: all identities passed')

if __name__=='__main__':
    q=15
    A,x,y,M=witness(q,3,3); B,xx,yy,N=witness(q,5,3)
    assert np.array_equal(x,xx) and np.array_equal(y,yy)
    C=(A+M*((B-A)*pow(M,-1,N)%N))%(M*N)
    verify(C,x,y,q,M*N)
