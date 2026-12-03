"""WP38 finite block Poisson certificates and adaptive query budgets."""
from fractions import Fraction as F
from itertools import product
from math import lcm,factorial
from collections import Counter

def block_level(lam,d,L,previous,solve):
    """Conditional mean and Poisson energy for w-Q_L w or Q_prev w-Q_L w."""
    lam,d=F(lam),F(d)
    if L<3 or L%2==0 or lam<=0:raise ValueError("invalid interval")
    q,e={},{}
    for left,right in product((0,1),repeat=2):
        for count in range(L+1):
            xs=[x for x in product((0,1),repeat=L) if sum(x)==count]
            weights=[lam**sum(a*b for a,b in zip((left,*x),(*x,right))) for x in xs]
            p=[v/sum(weights) for v in weights]
            h=L//2
            w=[F(int(sum(x[h-1:h+2])>=2))-F(1,2)-d*(F(x[h])-F(1,2)) for x in xs]
            mean=sum(a*b for a,b in zip(w,p))
            if previous is not None:
                oldlen,old=previous
                start=(L-oldlen)//2
                if start<1:raise ValueError("previous interval must be strictly nested")
                z=[old[tuple((left,*x,right)[start:start+oldlen+2])]-mean for x in xs]
            else:z=[a-mean for a in w]
            if sum(a*b for a,b in zip(z,p)):raise ArithmeticError("tower property failed")
            ix={x:i for i,x in enumerate(xs)}
            G=[[F(0)]*len(xs) for _ in xs]
            for i,x in enumerate(xs):
                for j in range(L-1):
                    y=list(x);y[j],y[j+1]=y[j+1],y[j];k=ix[tuple(y)]
                    if k!=i:
                        r=weights[k]/(weights[i]+weights[k]);G[i][k]+=r;G[i][i]-=r
            v=solve([[-G[i][j]+p[j] for j in range(len(xs))] for i in range(len(xs))],z)
            if any(-sum(a*b for a,b in zip(row,v))!=b for row,b in zip(G,z)):raise ArithmeticError("Poisson residual")
            E=sum(a*b*c for a,b,c in zip(z,v,p))
            for x in xs:q[(left,*x,right)]=mean;e[(left,*x,right)]=E
    return q,e

def window_poly(table,p,q):
    """Grouped signed local path weights: endpoints and count excluding first."""
    den=lcm(*(F(v).denominator for v in table.values()))
    n=len(next(iter(table)));out={}
    for bits,v in table.items():
        k=(bits[0],bits[-1],sum(bits[1:]))
        w=p**sum(a*b for a,b in zip(bits,bits[1:]))
        w*=q**(n-1-sum(a*b for a,b in zip(bits,bits[1:])))
        out[k]=out.get(k,0)+int(v*den)*w
    return den,{k:v for k,v in out.items() if v}

def window_mean(ring,table,lam):
    p,q=lam.numerator,lam.denominator
    den,G=window_poly(table,p,q);s=len(next(iter(table)));n=ring.N;K=ring.K
    z=0
    for (a,b,k),w in G.items():
        arc=ring.paths[b][n-s+1][a];i=K-k
        if 0<=i<len(arc):z+=w*arc[i]
    return F(z,den*ring.z)

def window_covariance(ring,table,lam):
    """One exact translated covariance row for a contiguous local table."""
    N,K=ring.N,ring.K;p,q=lam.numerator,lam.denominator
    L=len(next(iter(table)))
    if N<2*L:raise ValueError("ring too short for window covariance")
    den,G=window_poly(table,p,q);V={x:int(F(v)*den) for x,v in table.items()}
    mean=window_mean(ring,table,lam);row=[]
    group={}
    for (a,b,k),u in G.items():
        for (c,e,h),v in G.items():
            key=a,b,c,e,k+h
            group[key]=group.get(key,0)+u*v
    for d in range(N//2+1):
        z=0
        if d<L:
            # Overlapping union is a single contiguous pinned path.
            for x in product((0,1),repeat=L+d):
                val=V[x[:L]]*V[x[d:d+L]]
                if not val:continue
                k=K-sum(x[1:]);arc=ring.paths[x[-1]][N-L-d+1][x[0]]
                if 0<=k<len(arc):
                    a=sum(i*j for i,j in zip(x,x[1:]))
                    z+=val*p**a*q**(L+d-1-a)*arc[k]
        else:
            # Group the two window polynomials before extracting the gap coefficient.
            for (a,b,c,e,h),v in group.items():
                if not v:continue
                U=ring.paths[b][d-L+1][c];W=ring.paths[e][N-d-L+1][a]
                k=K-h
                if k<0:continue
                coef=sum(U[i]*W[k-i] for i in range(max(0,k-len(W)+1),min(k,len(U)-1)+1))
                z+=v*coef
        row.append(F(z,ring.z*den**2)-mean**2)
    return row+row[-2:0:-1]

def hierarchy(ring,lam,d,lengths,solve,spectrum,sqrt_bounds,gap,modes,source_cov):
    """All prefix energy upper bounds, retaining the minimum including global."""
    N=ring.N;prev=None;fast=F(0)
    results={k:[N*spectrum(source_cov,k)/gap] for k in modes}
    levels=[]
    for L in lengths:
        q,e=block_level(lam,d,L,prev,solve)
        local=window_mean(ring,e,lam)
        fast+=sqrt_bounds(N*(L-1)*local)[1]
        cov=window_covariance(ring,q,lam)
        for k in modes:
            results[k].append((fast+sqrt_bounds(N*spectrum(cov,k)/gap)[1])**2)
        levels.append((L,local,[(k,spectrum(cov,k)) for k in modes]))
        prev=L,q
    return results,levels

def path_budget(paths,costs):
    """Worst actual query cost, not full menu; paths are possible transcripts' slots."""
    costs=list(map(F,costs))
    if min(costs,default=0)<0 or not paths:raise ValueError("invalid menu")
    if any(len(set(p))!=len(p) or any(i<0 or i>=len(costs) for i in p) for p in paths):
        raise ValueError("invalid path")
    return min(F(2),max(sum(costs[i] for i in p) for p in paths))

def policy_transport(cal,indices,measured,t,paths,sqrt_bounds,Bs=(1,1,1,1)):
    """Omit mixed derivatives absent from every leaf. Slots index measured coordinates."""
    chi,d,B,J=cal;t=F(t);Bs=tuple(map(F,Bs));n=len(indices)
    measured=set(measured);sets=[set(p) for p in paths]
    if not sets or any(not s<=measured for s in sets):raise ValueError("invalid policy")
    if not 0<t<=1 or len(Bs)!=4 or min(Bs)<0:raise ValueError("invalid reveal or derivatives")
    if any(not 0<=i<n for i in measured) or any(not 0<=i<len(d) for i in indices):raise ValueError("invalid coordinate")
    ratio=(2*t/3)/sqrt_bounds(t-t*t/9)[0]
    def der(I):
        counts=Counter(i for i in I if i in measured)
        if not any(counts.keys()<=s for s in sets):return F(0)
        norm=1
        for r in counts.values():norm*=factorial(r)
        return Bs[len(I)-sum(counts.values())]*ratio**sum(counts.values())*sqrt_bounds(norm)[1]
    return (sum(der((i,))*d[indices[i]] for i in range(n)),
            sum(der((i,j))*B[indices[i]][indices[j]] for i,j in product(range(n),repeat=2))/2,
            chi*sum(der((i,j,k))*min(J[indices[i]],J[indices[j]],J[indices[k]]) for i,j,k in product(range(n),repeat=3))/6)

def calibrate_local(N,root,modes,gap,lengths,solve,sqrt_bounds,reference):
    """Reuse WP37 covariance data once for both global and local budgets."""
    from functools import lru_cache
    root,gap=F(root),F(gap)
    if root<=0 or gap<=0 or not modes or len(set(modes))!=len(modes):
        raise ValueError("invalid calibration")
    if any(not 1<=k<N/4 or a not in ('c','s') for k,a in modes):
        raise ValueError("invalid mode")
    lam=root*root;d=1+2/(1+root)**2;D=2/((1+root)*(1+lam));c=(1-lam)/(2*(1+lam))
    mean,cw,cb=reference.local_covariances(N,lam,d)
    chi=mean/(2*D)
    @lru_cache(None)
    def spec(k):return reference.spectrum_upper(cb,k)
    ks=sorted({k for k,_ in modes})
    a,levels=hierarchy(reference.PinnedRing(N,N//2,lam),lam,d,lengths,solve,reference.spectrum_upper,sqrt_bounds,gap,ks,cw)
    omega={k:1-reference.cos_bounds(N,k)[0] for k in ks}
    drift=[abs(c)*sqrt_bounds(2*omega[k]*min(a[k])/(N*D))[1] for k,_ in modes]
    jump=[sqrt_bounds(4*omega[k]/N)[1] for k,_ in modes]
    bracket=[[sqrt_bounds(reference.pair_variance(spec,j,k)/(4*D*D*N))[1] for k in modes] for j in modes]
    return (chi,drift,bracket,jump),a,levels
