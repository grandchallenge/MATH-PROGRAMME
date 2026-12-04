"""WP03 unknown directions: fixed snapshot, shared two-sided matvec access.
Source-pinned network-derived reference; constructed residuals, float64 checks."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.special import ndtri
from spectral_discriminator import FILES,model,norm

def unit(x):return x/np.linalg.norm(x,axis=0)
def ub(Y,delta):
    c=ndtri((1+delta**(1/Y.shape[1]))/2)
    return float(np.max(np.linalg.norm(Y,axis=0))/c)
def run(d):
    r=8;k=8;l=16;N=512
    # 2 cases x 3 seeds x 4 regimes x 3 amplitudes x 6 norm events
    delta=.01/(72*8)
    rows=[]
    for key in FILES:
        LA,LB,_=model(d/("case"+key+".m"),key)
        H0=LA.T@LB;scale=norm(H0);H0/=scale
        A=LA.T/np.sqrt(scale);B=LB.T/np.sqrt(scale)
        U,s,Vh=np.linalg.svd(H0,full_matrices=False);U=U[:,:r];V=Vh[:r,:].T
        m,n=H0.shape
        # Offline diagnostic: project hidden perturbations onto original
        # line-weight dictionary using Frobenius Gram pseudoinverse.
        gram=(A.T@A)*(B.T@B);gp=np.linalg.pinv(gram,rcond=1e-12)
        for seed in (301,302,303):
            rng=np.random.default_rng(seed)
            for mode in ("null","rank1","rank4","diffuse"):
                for amp in (.05,.25,.8):
                    ids=rng.choice(A.shape[1],3,replace=False)
                    w=rng.choice([-.15,.15],3)
                    known=(A[:,ids]*w)@B[:,ids].T
                    center=(U*s[:r])@V.T+known
                    a=rng.normal(size=(m,4));b=rng.normal(size=(n,4))
                    a,_=np.linalg.qr(a-U@(U.T@a));b,_=np.linalg.qr(b-V@(V.T@b))
                    if mode=="null":Z=np.zeros_like(H0)
                    elif mode=="rank1":Z=amp*np.outer(a[:,0],b[:,0])
                    elif mode=="rank4":Z=(a*np.array([1.,.75,.5,.25])*amp)@b.T
                    else:
                        Z=rng.normal(size=H0.shape);Z*=amp/norm(Z)
                    H=H0+known+Z
                    # Oracle serves H g or H^T h. All online calculations
                    # subtract the supplied compact center, never full H0.
                    def mv(g):return H@g-center@g
                    def tmv(h):return H.T@h-center.T@h
                    R=H-center
                    zf=float(np.linalg.norm(Z))
                    zcoords=np.sum(A*(Z@B),axis=0)
                    outside=float(np.sqrt(max(0,zf*zf-zcoords@gp@zcoords))/zf) if zf else None
                    u=rng.normal(size=(m,N));v=rng.normal(size=(n,N))
                    u[:,128:256]=U@(U.T@u[:,128:256])+.05*(u[:,128:256]-U@(U.T@u[:,128:256]))
                    v[:,128:256]=V@(V.T@v[:,128:256])+.05*(v[:,128:256]-V@(V.T@v[:,128:256]))
                    # Stress quarter aligned to injected directions; evaluator-only
                    # choice, not training information. Last quarter isotropic.
                    u[:,256:384]=a@rng.normal(size=(4,128))+.05*u[:,256:384]
                    v[:,256:384]=b@rng.normal(size=(4,128))+.05*v[:,256:384]
                    u=unit(u);v=unit(v)
                    pu=U.T@u;qv=V.T@v
                    up=np.linalg.norm(pu,axis=0);vp=np.linalg.norm(qv,axis=0)
                    du=np.linalg.norm(u-U@pu,axis=0);dv=np.linalg.norm(v-V@qv,axis=0)
                    base=np.sum(u*(center@v),axis=0)
                    margin=np.tile([-.2,-.05,-.01,-.005,.005,.01,.05,.2],N//8)
                    offset=margin-base
                    actual=np.sum(u*(H@v),axis=0)+offset;truth=actual>=0
                    # Independent train and validation. Both methods 24 forward
                    # and 8 transpose calls; direct uses random transpose tests.
                    G=rng.normal(size=(n,k));Y=mv(G)
                    W,_=np.linalg.qr(Y,mode="reduced")
                    F=tmv(W) # correction W F^T
                    T=rng.normal(size=(m,k));RT=tmv(T)
                    J=rng.normal(size=(n,l));RJ=mv(J)
                    held=RJ-W@(F.T@J)
                    residual=R-W@F.T
                    e=ub(held,delta)
                    left=np.column_stack((Y,RJ))
                    rp=U.T@left;rq=V.T@RT
                    d0=ub(left,delta);d1=ub(rp,delta);d2=ub(left-U@rp,delta)
                    d3=ub(rq,delta);d4=ub(RT-V@rq,delta)
                    bounds=[e,d0,d1,d2,d3,d4]
                    oracle=[norm(residual),norm(R),norm(U.T@R),norm(R-U@(U.T@R)),norm(V.T@R.T),norm(R.T-V@(V.T@R.T))]
                    passes=sum(int(x<=y+1e-10) for x,y in zip(oracle,bounds))
                    direct=np.minimum(d0,np.minimum(d1*up+d2*du,d3*vp+d4*dv))
                    pred=margin+np.sum((W.T@u)*(F.T@v),axis=0)
                    learn=e*np.linalg.norm(u-W@(W.T@u),axis=0)
                    out={}
                    # Known center signatures: r + 3 per side plus two norms.
                    # Learned signatures add k per side and one complement norm.
                    qbytes=8*(m+n)*(2*k+l); raw=8*(m+n+1)
                    def record(name,p,bd,sig,setup):
                        lo=p-bd;hi=p+bd;ad=lo>=0;re=hi<0;ok=ad|re
                        err=int(np.sum((ad&~truth)|(re&truth)))
                        viol=int(np.sum(np.abs(actual-p)>bd+1e-10))
                        out[name]={"resolved":int(ok.sum()),"admit":int(ad.sum()),"reject":int(re.sum()),
                         "wrong":err,"violations":viol,"unresolved":int((~ok).sum()),
                         "setup_bytes":setup,"signature_bytes":N*sig,"fallback_bytes":int((~ok).sum())*raw,
                         "cohort_resolved":[int(ok[i:i+128].sum()) for i in range(0,N,128)],
                         "mean_bound":float(np.mean(bd))}
                    sig=8*(2*(r+3)+2)
                    record("direct_probe",margin,direct,sig,qbytes)
                    record("learn_patch",pred,learn,sig+8*(2*k+1),qbytes+8*(m+n)*k)
                    # Both methods together cost extra independent random transpose
                    # probes; intersection not free and only an exploratory variant.
                    lo=np.maximum(margin-direct,pred-learn);hi=np.minimum(margin+direct,pred+learn)
                    assert np.all(lo<=hi+1e-10)
                    record("combined",.5*(lo+hi),np.maximum(0,.5*(hi-lo)),sig+8*(2*k+1),qbytes+8*(m+n)*2*k)
                    # Strong alternative: query service can subtract exact H0 and known
                    # events locally (reference evaluation/storage explicitly required).
                    # Fit only Z, not the unchanged reference tail.
                    tail=float(s[r]);rg=np.random.default_rng(900000+len(rows))
                    Gz=rg.normal(size=(n,k));Jz=rg.normal(size=(n,l))
                    # Exact reference at service, no truth Z given to learner.
                    Yz=H@Gz-(H0+known)@Gz
                    # Rank-revealing truncation: use numerical threshold ONLY to
                    # choose candidate rank; independent holdout certifies error.
                    Wz,sz,_=np.linalg.svd(Yz,full_matrices=False)
                    rankz=int(np.sum(sz>1e-10))
                    Wz=Wz[:,:rankz]
                    Fz=H.T@Wz-(H0+known).T@Wz
                    Hz=H@Jz-(H0+known)@Jz
                    ez=ub(Hz-Wz@(Fz.T@Jz),delta)
                    pz=margin+np.sum((Wz.T@u)*(Fz.T@v),axis=0)
                    bz=tail*du*dv+ez*np.linalg.norm(u-Wz@(Wz.T@u),axis=0)
                    checks_z=int(norm(Z-Wz@Fz.T)<=ez+1e-10)
                    # Direct reference-subtracted probe competitor at same
                    # actual 24+rankz query budget, with independent reverse
                    # tests. No patch or factor distribution.
                    Kz=rg.normal(size=(n,rankz));Kobs=H@Kz-(H0+known)@Kz
                    dz=ub(np.column_stack((Yz,Hz,Kobs)),delta)
                    checks_z+=int(norm(Z)<=dz+1e-10)
                    costz=8*(m+n)*(k+l+rankz)
                    record("reference_probe",margin,tail*du*dv+dz,sig,costz)
                    record("reference_patch",pz,bz,sig+8*(2*rankz+int(rankz>0)),costz+8*(m+n)*rankz)
                    # Full reconstruction of R from min(m,n) basis queries,
                    # then optimal rank-k approximation with exact-real tail.
                    # Offline SVD models that reconstruction, not a free oracle.
                    Wd,sd,Vhd=np.linalg.svd(R,full_matrices=False)
                    Wd=Wd[:,:k];Fd=Vhd[:k,:].T*sd[:k]
                    pd=margin+np.sum((Wd.T@u)*(Fd.T@v),axis=0)
                    bd=float(sd[k])*np.linalg.norm(u-Wd@(Wd.T@u),axis=0)*np.linalg.norm(v-Vhd[:k,:].T@(Vhd[:k,:]@v),axis=0)
                    record("reconstruct_patch",pd,bd,sig+8*(2*k+2),8*(m+n)*(min(m,n)+k))
                    rows.append({"case":key,"seed":seed,"regime":mode,"amplitude":amp,
                     "shape":[m,n],"outside_dictionary_fraction":outside,"norm_checks_pass":passes+checks_z,"reference_patch_rank":rankz,
                     "true_beneficial":int(truth.sum()),"proposals":N,"raw_query_bytes":N*raw,
                     "full_matrix_query_bytes":min(m,n)*8*(m+n),
                     "oracle_residual_norm":oracle[1],"oracle_patch_error":oracle[0],
                     "bounds":bounds,"methods":out})
    summary={}
    for name in rows[0]["methods"]:
        z=[x["methods"][name] for x in rows]
        summary[name]={a:sum(y[a] for y in z) for a in ("resolved","admit","reject","wrong","violations","unresolved","setup_bytes","signature_bytes","fallback_bytes")}
        summary[name]["payload"]=sum(summary[name][a] for a in ("setup_bytes","signature_bytes","fallback_bytes"))
    print(json.dumps({"scope":"Known compact center; unknown constructed out-of-dictionary residual; source-pinned network sensitivities; float64 diagnostic",
      "cells":len(rows),"proposals":N*len(rows),"norm_checks_pass":sum(x["norm_checks_pass"] for x in rows),
      "norm_checks":8*len(rows),"union_failure_budget":.01,"per_event_delta":delta,
      "raw_query_bytes":sum(x["raw_query_bytes"] for x in rows),
      "full_matrix_query_bytes":sum(x["full_matrix_query_bytes"] for x in rows),
      "summary":summary,"rows":rows},indent=2,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path);run(p.parse_args().directory)

