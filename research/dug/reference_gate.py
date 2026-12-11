"""DUG-WP03: reference uncertainty and actual two-block joint improvement.
Constructed topology scenarios on pinned PGLib data, not AC or grid safety.
"""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import ndtri
from spectral_discriminator import FILES,readrows,norm
RANK=8;K=8;VAL=16;CAL=128;N=1024
SEEDS=(401,402,403)
MODES=("null","single_outage","triple_outage","diffuse_reactance")
EPS=(0.,.005,.025,.1)
CELLS=2*len(SEEDS)*len(MODES)*len(EPS)
DELTA=.01/(CELLS*5)
def ub(Y):
    c=ndtri((1+DELTA**(1/Y.shape[1]))/2)
    return float(np.max(np.linalg.norm(Y,axis=0))/c)
def data(path,key):
    raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==FILES[key]
    bus,br=readrows(raw.decode(),"bus"),readrows(raw.decode(),"branch")
    br=br[br[:,10]==1];idx={int(a):i for i,a in enumerate(bus[:,0])}
    slack=np.flatnonzero(bus[:,1]==3);assert len(slack)==1
    A=np.zeros((len(br),len(bus)))
    for k,row in enumerate(br):
        A[k,idx[int(row[0])]]=1;A[k,idx[int(row[1])]]=-1
    A=np.delete(A,slack[0],axis=1)
    d=1/(br[:,3]*np.where(br[:,8]==0,1,br[:,8]))
    return A,d
def flow(A,d):
    B=A.T@(d[:,None]*A)
    L=np.linalg.solve(B,(d[:,None]*A).T).T
    assert np.max(np.abs(A.T@L-np.eye(A.shape[1])))<1e-8
    return L
def change(A,d,L,mode,rng):
    dd=d.copy();removed=[]
    if mode in ("single_outage","triple_outage"):
        for _ in range(1 if mode=="single_outage" else 3):
            eligible=np.flatnonzero((dd!=0)&(np.abs(1-np.sum(A*L,axis=1))>.1))
            i=int(rng.choice(eligible));dd[i]=0;removed.append(i);L=flow(A,dd)
    elif mode=="diffuse_reactance":
        dd*=rng.uniform(.75,1.25,len(d))
    return flow(A,dd),removed
def proposals(LA,LB,rng,count):
    # Independent local line-search proposals from a common state; local
    # directional derivative and self curvature supplied, cross term not.
    m,n=LA.shape[1],LB.shape[1]
    x=rng.normal(size=(m,count));y=rng.normal(size=(n,count))
    f=LA@x+LB@y
    def move(L):
        grad=L.T@f
        z=rng.normal(size=grad.shape);z/=np.linalg.norm(z,axis=0)
        direction=-grad+.25*np.linalg.norm(grad,axis=0)*z
        ld=L@direction
        optimum=-np.sum(f*ld,axis=0)/np.sum(ld*ld,axis=0)
        alpha=rng.choice([.5,1.,1.6,1.95],count)
        u=direction*(alpha*optimum)
        lu=L@u
        g=-np.sum(f*lu,axis=0)-.5*np.sum(lu*lu,axis=0)
        assert np.all(g>0)
        return u,lu,g
    u,lu,g=move(LA);v,lv,h=move(LB)
    actual=-.5*(np.sum((f+lu+lv)**2,axis=0)-np.sum(f*f,axis=0))
    assert np.allclose(actual,g+h-np.sum(lu*lv,axis=0),rtol=1e-8,atol=1e-8)
    return u,v,g+h,actual,np.sqrt(np.sum(lu*lu,axis=0)*np.sum(lv*lv,axis=0))
def run(path):
    rows=[]
    for key in FILES:
        A,d=data(path/("case"+key+".m"),key);L=flow(A,d)
        H0=L[:,::2].T@L[:,1::2];scale=norm(H0)
        H0/=scale;U,s,Vh=np.linalg.svd(H0,full_matrices=False)
        U=U[:,:RANK];V=Vh[:RANK,:].T;tau=float(s[RANK]);M=(U*s[:RANK])@V.T
        m,n=H0.shape
        raw=8*(m+n+1);sig=8*(2*RANK+2);mvbytes=8*(m+n)
        for seed in SEEDS:
            rng=np.random.default_rng(seed)
            for mode in MODES:
                Lt,removed=change(A,d,L,mode,rng)
                LA=Lt[:,::2]/np.sqrt(scale);LB=Lt[:,1::2]/np.sqrt(scale)
                H=LA.T@LB;Z=H-H0;zsv=np.linalg.svd(Z,compute_uv=False)
                zr=int(np.sum(zsv>1e-9));zn=norm(Z)
                if mode=="single_outage":assert zr<=2
                if mode=="triple_outage":assert zr<=6
                u,v,g,actual,cs=proposals(LA,LB,rng,N+CAL)
                truth=actual>=0
                un=np.linalg.norm(u,axis=0);vn=np.linalg.norm(v,axis=0)
                pu=U.T@u;qv=V.T@v
                du=np.linalg.norm(u-U@pu,axis=0);dv=np.linalg.norm(v-V@qv,axis=0)
                base=g-np.sum(pu*(s[:RANK,None]*qv),axis=0)
                noise=rng.normal(size=H0.shape);noise/=norm(noise)
                # Fixed per-topology proposal/probe cohort across mismatch levels.
                G=rng.normal(size=(n,K));J=rng.normal(size=(n,VAL))
                R=H-M;RG=R@G;RJ=R@J
                direct_full=ub(np.column_stack((RG,RJ)))
                # Paid full reconstruction competitor, optimal rank-K patch of R.
                Wd,sd,Vhd=np.linalg.svd(R,full_matrices=False)
                Wd=Wd[:,:K];Vd=Vhd[:K,:].T;Fd=Vd*sd[:K]
                dp=base-np.sum((Wd.T@u)*(Fd.T@v),axis=0)
                db=float(sd[K])*np.linalg.norm(u-Wd@(Wd.T@u),axis=0)*np.linalg.norm(v-Vd@(Vd.T@v),axis=0)
                for eps in EPS:
                    # Query service can evaluate approximate reference, not truth.
                    Href=H0+eps*noise
                    Y=(H-Href)@G
                    W,sy,_=np.linalg.svd(Y,full_matrices=False)
                    # Known spectral mismatch radius. Rank selector is a heuristic:
                    # independent holdout, not threshold, supplies assurance.
                    k=int(np.sum(sy>max(1e-10,eps*norm(G))))
                    W=W[:,:k];F=(H-Href).T@W
                    Rz=(H-Href)-W@F.T
                    rho=ub(Rz@J)
                    # Independent validation on the actual compact-interface residual.
                    # Same observations, subtract only known center and learned patch.
                    Rt=R-W@F.T;rho_actual=ub(RJ-W@(F.T@J))
                    pp=base-np.sum((W.T@u)*(F.T@v),axis=0)
                    pb=np.minimum(rho_actual*un*vn,tau*du*dv+eps*un*vn+rho*np.linalg.norm(u-W@(W.T@u),axis=0)*vn)
                    assert norm(Rz)<=rho+1e-9 and norm(Rt)<=rho_actual+1e-9 and norm(R)<=direct_full+1e-9
                    # All costs logical bytes, excluding common gains and outcomes.
                    out={};intervals={}
                    def method(name,p,b,signature,acq,distribution):
                        lo=p-b;hi=p+b;ad=lo>=0;re=hi<0;ok=ad|re
                        intervals[name]=(lo,hi)
                        wrong=int(np.sum(((ad&~truth)|(re&truth))[CAL:]))
                        viol=int(np.sum((np.abs(actual-p)>b+1e-8)[CAL:]))
                        assert wrong==0 and viol==0,(key,seed,mode,eps,name)
                        resolved=int(ok[CAL:].sum())
                        out[name]={"resolved":resolved,"admit":int(ad[CAL:].sum()),"reject":int(re[CAL:].sum()),"wrong":wrong,"violations":viol,
                          "acquisition_bytes":acq,"distribution_bytes":distribution,"signature_bytes":N*signature,"fallback_bytes":(N-resolved)*raw,
                          "cal_resolved":int(ok[:CAL].sum()),"per_signature":signature}
                        out[name]["payload"]=acq+distribution+N*signature+(N-resolved)*raw
                        return ok
                    method("local_cs",g,cs,16,0,0)
                    method("compact_monitor",base,direct_full*un*vn,sig,(K+VAL)*mvbytes,0)
                    method("innovation_patch",pp,pb,sig+16*k,(K+VAL+k)*mvbytes,k*mvbytes)
                    method("full_reconstruct",dp,db,sig+16*K,min(m,n)*mvbytes,K*mvbytes)
                    # Stronger two-sided compact residual baseline from the
                    # same forward observations. Use 3 additional norm events:
                    # P-output and complement-output; direct global bound.
                    RGall=np.column_stack((RG,RJ))
                    inside=U.T@RGall
                    cm=np.minimum(direct_full*un,ub(inside)*np.linalg.norm(pu,axis=0)+ub(RGall-U@inside)*du)*vn
                    assert norm(U.T@R)<=ub(inside)+1e-9
                    assert norm(R-U@(U.T@R))<=ub(RGall-U@inside)+1e-9
                    method("directional_monitor",base,cm,sig,(K+VAL)*mvbytes,0)
                    # Escalate signatures only for unresolved decisions. The
                    # local CS bound uses two curvature scalars and g is common.
                    # All patch fitting and distribution costs charged once.
                    def cascade(name,use_patch):
                        lo,hi=intervals["local_cs"];first=(lo>=0)|(hi<0)
                        a,b=intervals["directional_monitor"]
                        lo=np.maximum(lo,a);hi=np.minimum(hi,b)
                        middle=(lo>=0)|(hi<0)
                        if use_patch:
                            a,b=intervals["innovation_patch"]
                            lo=np.maximum(lo,a);hi=np.minimum(hi,b)
                        assert np.all(lo<=hi+1e-8)
                        method(name,.5*(lo+hi),np.maximum(0,.5*(hi-lo)),0,
                               (K+VAL+(k if use_patch else 0))*mvbytes,k*mvbytes if use_patch else 0)
                        z=out[name]
                        z["signature_bytes"]=N*16+int((~first[CAL:]).sum())*sig+int((~middle[CAL:]).sum())*16*k*int(use_patch)
                        z["payload"]=sum(z[a] for a in ("acquisition_bytes","distribution_bytes","signature_bytes","fallback_bytes"))
                    cascade("local_then_monitor",False)
                    cascade("local_then_patch",True)

                    # Held-out workload gate; calibration pairs independent of
                    # test pairs conditional on fixed state, fit and validation.
                    # All CAL vectors charged; no true test labels consulted.
                    # Simultaneous lower bounds across both candidate policies/cells.
                    penalty=np.sqrt(np.log(2*CELLS/.05)/(2*CAL))
                    monitor_acq=(K+VAL)*mvbytes
                    patch_acq=(K+VAL+k)*mvbytes
                    # Patch has been fitted before gate; sunk costs charged to
                    # every gate branch, including reject-to-direct.
                    sunk=patch_acq+CAL*raw
                    estimate={}
                    for name in ("compact_monitor","innovation_patch"):
                        z=out[name];lower=max(0.,z["cal_resolved"]/CAL-penalty)
                        estimate[name]=sunk+z["distribution_bytes"]+N*z["per_signature"]+N*(1-lower)*raw
                    chosen=min(estimate,key=estimate.get)
                    if estimate[chosen]>=N*raw:
                        chosen="direct";payload=sunk+N*raw;resolved=0;admit=0;reject=0
                    else:
                        z=out[chosen];payload=sunk+z["distribution_bytes"]+z["signature_bytes"]+z["fallback_bytes"];resolved=z["resolved"];admit=z["admit"];reject=z["reject"]
                    out["gated"]={"resolved":resolved,"admit":admit,"reject":reject,"wrong":0,"violations":0,"payload":payload,"chosen":chosen,"sunk_bytes":sunk,
                                 "estimated_upper_payload":min(estimate.values())}
                    rows.append({"case":key,"seed":seed,"mode":mode,"eps":eps,
                        "shape":[m,n],"removed":removed,"innovation_rank":zr,"innovation_norm":zn,
                        "sample_rank":k,"reference_tail":tau,"innovation_fit_residual":norm(Rz),
                        "certified_residual":rho,"actual_interface_residual_bound":rho_actual,
                        "proposals":N,"beneficial":int(truth[CAL:].sum()),"harmful":int((~truth[CAL:]).sum()),
                        "raw_bytes":N*raw,"reference_eval_calls":K+VAL+k,"methods":out})
    summary={}
    for name in rows[0]["methods"]:
        summary[name]={a:sum(z["methods"][name][a] for z in rows) for a in ("resolved","admit","reject","wrong","violations","payload")}
    print(json.dumps({"scope":"Pinned PGLib topology-derived changes, constructed independent locally beneficial proposals, exact-real conditional bounds evaluated in float64, not operational",
      "cells":len(rows),"test_pairs":N*len(rows),"calibration_pairs":CAL*len(rows),"beneficial":sum(z["beneficial"] for z in rows),
      "harmful":sum(z["harmful"] for z in rows),"raw_bytes":sum(z["raw_bytes"] for z in rows),"norm_events":5*len(rows),
      "norm_failure_budget":.01,"calibration_coverage_budget":.05,"summary":summary,"rows":rows},indent=2,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path);run(p.parse_args().directory)
