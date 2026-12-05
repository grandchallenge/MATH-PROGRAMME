"""Modular q-arc-frame completion over prime powers, with the full Boolean arc
columns prescribed. A witness of a relaxation only; NOT a projective plane.
"""
import numpy as np
from itertools import combinations

def complete(q,p,e):
    M=p**e; v=q*q+q+1; n=v-1; t=q
    assert q%4==3 and q%p==0
    I=np.eye(v,dtype=np.int64); one=np.ones(v,dtype=np.int64)
    def inv(x):return pow(int(x)%M,-1,M)
    def invp(x):return pow(int(x)%p,-1,p)
    def refl(d):return (np.eye(len(d),dtype=np.int64)-2*inv(d@d)*np.outer(d,d))%M
    root=next(r for r in range(M) if r%p==p-1 and (r*r-v)%M==0)
    d=one.copy(); d[-1]-=root; H=refl(d)
    assert np.array_equal(H@one%M,I[:,-1]*root%M)
    B=np.zeros((v,t),dtype=np.int64)
    row=0
    for i,j in combinations(range(t),2):B[row,i]=B[row,j]=1;row+=1
    for i in range(t): B[row:row+2,i]=1;row+=2
    assert np.array_equal(B.T@B,q*np.eye(t,dtype=np.int64)+1)
    U=(H@B%M)[:-1,:]
    X=H[:-1,:t].copy()  # centered standard source columns in W coordinates
    G=X.T@X%M
    assert np.array_equal(U.T@U%M,q*G%M)
    # D dual to U: find invertible minor of U.T, row reduce over mod p.
    R=U.T.copy()%p; idx=[]
    for col in range(n):
        k=len(idx); piv=next((i for i in range(k,t) if R[i,col]),None)
        if piv is None:continue
        R[[k,piv]]=R[[piv,k]]; R[k]=R[k]*invp(R[k,col])%p
        for i in range(t):
            if i!=k:R[i]=(R[i]-R[i,col]*R[k])%p
        idx.append(col)
        if len(idx)==t:break
    assert len(idx)==t
    F=np.hstack([U[idx,:].T.copy(),np.eye(t,dtype=np.int64)])%M
    for k in range(t):
        piv=next(i for i in range(k,t) if F[i,k]%p)
        F[[k,piv]]=F[[piv,k]];F[k]=F[k]*inv(F[k,k])%M
        for i in range(t):
            if i!=k:F[i]=(F[i]-F[i,k]*F[k])%M
    D=np.zeros((n,t),dtype=np.int64);D[idx,:]=F[:,t:]
    assert np.array_equal(U.T@D%M,np.eye(t,dtype=np.int64))
    # Make dual isotropic modulo p, then lift the two equations simultaneously.
    D=(D-U@((inv(2)*(D.T@D%p))%p))%M
    for k in range(1,e):
        pk=p**k; E=(U.T@D-np.eye(t,dtype=np.int64))%(pk*p); F=D.T@D%(pk*p)
        assert np.all(E%pk==0) and np.all(F%pk==0)
        Y=-(E//pk)%p; Z=(-inv(2)*(F//pk))%p
        D=(D+pk*((D@Y+U@Z)%p))%M
    assert np.array_equal(U.T@D%M,np.eye(t,dtype=np.int64)) and not np.any(D.T@D%M)
    C=(U-D@(q*inv(2)*G%M))%M
    assert not np.any(C.T@C%M) and np.array_equal(C.T@D%M,np.eye(t,dtype=np.int64))
    # Canonical hyperbolic basis in W, one explicit 4-dimensional block at a time.
    a,b=next((a,b) for a in range(M) for b in range(M) if (a*a+b*b+1)%M==0)
    E=np.array([[1,0,inv(2),0],[0,1,0,inv(2)],[a,-b,-a*inv(2),b*inv(2)],[b,a,-b*inv(2),-a*inv(2)]],dtype=np.int64)%M
    Eh=np.zeros((n,n),dtype=np.int64)
    for j in range(0,n,4):Eh[j:j+4,j:j+4]=E
    ci=[j+i for j in range(0,n,4) for i in (0,1)];di=[j+i for j in range(0,n,4) for i in (2,3)]
    P=Eh[:,ci]; Q=Eh[:,di];
    assert np.array_equal(P.T@Q%M,np.eye(n//2,dtype=np.int64)) and not np.any(P.T@P%M) and not np.any(Q.T@Q%M)
    # Map ordered orthogonal unit-norm frames by reflections (working modulo p^e).
    def map_orthogonal(A,B):
        A=A.copy()%M; B=B.copy()%M; O=np.eye(n,dtype=np.int64)
        for j in range(A.shape[1]):
            x=A[:,j];y=B[:,j]; assert (x@x-y@y)%M==0 and (x@x)%p!=0
            d=(x-y)%M
            if (d@d)%p==0:
                d=(x+y)%M; assert (d@d)%p
                # Reflect x to -y, then -y to y.
                ds=[d,y]
            else:ds=[d]
            for d in ds:
                f=2*inv(d@d)%M
                A=(A-np.outer(d,(f*(d@A%M))%M))%M
                O=(O-np.outer(d,(f*(d@O%M))%M))%M
            assert np.array_equal(A[:,:j+1],B[:,:j+1])
        assert np.array_equal(O.T@O%M,np.eye(n,dtype=np.int64))
        return O
    O=map_orthogonal(np.hstack([P[:,:t]+Q[:,:t],P[:,:t]-Q[:,:t]]),np.hstack([C+D,C-D]))
    # A q-similitude: scale Q by q, leave P unchanged.
    T=(P@Q.T+q*Q@P.T)%M
    Z=(P[:,:t]+Q[:,:t]@(inv(2)*G%M))%M
    assert np.array_equal(Z.T@Z%M,G)
    assert np.array_equal(O@T@Z%M,U)
    # Diagonalize the unimodular source Gram frame with common basis operations.
    F=X.copy()%M; J=Z.copy()%M
    for k in range(t):
        pivot=next((i for i in range(k,t) if (F[:,i]@F[:,i])%p),None)
        if pivot is None:
            i,j=next((i,j) for i in range(k,t) for j in range(i+1,t) if (F[:,i]@F[:,j])%p)
            F[:,i]=(F[:,i]+F[:,j])%M;J[:,i]=(J[:,i]+J[:,j])%M;pivot=i
        F[:,[k,pivot]]=F[:,[pivot,k]];J[:,[k,pivot]]=J[:,[pivot,k]]
        u=F[:,k]; coeff=(inv(u@u)*(u@F[:,k+1:]%M))%M
        F[:,k+1:]=(F[:,k+1:]-np.outer(u,coeff))%M
        J[:,k+1:]=(J[:,k+1:]-np.outer(J[:,k],coeff))%M
    V=map_orthogonal(F,J)
    assert np.array_equal(V@X%M,Z)
    L=np.zeros((v,v),dtype=np.int64);L[:-1,:-1]=O@T@V%M;L[-1,-1]=q+1
    A=H@L@H%M
    verify(A,B,q,M)
    return A,B,M

def verify(A,B,q,M):
    v=len(A); target=(q*np.eye(v,dtype=np.int64)+1)%M
    assert np.array_equal(A.T@A%M,target) and np.array_equal(A@A.T%M,target)
    assert np.all(A.sum(axis=0)%M==(q+1)%M) and np.all(A.sum(axis=1)%M==(q+1)%M)
    assert np.array_equal(A[:,:q],B)
    assert np.all(B.sum(axis=1)<=2)
    print(f'q={q}, modulus={M}: both Gram equations, both sum equations, {q*v} prescribed Boolean entries and degree-two arc verified; non-Boolean entries={np.count_nonzero((A!=0)&(A!=1))}')

if __name__=='__main__':
    q=15
    A,B,M=complete(q,3,3); C,D,N=complete(q,5,3)
    assert np.array_equal(B,D)
    F=(A+M*((C-A)*pow(M,-1,N)%N))%(M*N)
    verify(F,B,q,M*N)
