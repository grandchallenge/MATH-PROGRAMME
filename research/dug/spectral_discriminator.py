"""WP03 exploratory fixed-basis comparison; float64, not interval arithmetic."""
import argparse, hashlib, json, re
from pathlib import Path
import numpy as np
from scipy.special import ndtri

FILES={"118_ieee":"b1af0833849040c04babc3700631cff0d9afa66b79c5d3e13ae79bdf516cec78",
"300_ieee":"7ecf056d5942135765200ad7ae8791c28f0d35fb1dc888ba2c32dfc950f3c2f5"}
def readrows(s,key):
    z=re.search(r"mpc\."+key+r"\s*=\s*\[(.*?)\];",s,re.S).group(1)
    return np.array([[float(v) for v in l.split("%")[0].strip().rstrip(";").split()]
      for l in z.splitlines() if l.split("%")[0].strip()])
def model(path,key):
    raw=path.read_bytes(); assert hashlib.sha256(raw).hexdigest()==FILES[key]
    s=raw.decode();bus,br=readrows(s,"bus"),readrows(s,"branch")
    br=br[br[:,10]==1]; idx={int(a):i for i,a in enumerate(bus[:,0])}
    n=len(bus);slack=np.flatnonzero(bus[:,1]==3);assert len(slack)==1
    A=np.zeros((len(br),n))
    for k,r in enumerate(br):A[k,idx[int(r[0])]]=1;A[k,idx[int(r[1])]]=-1
    taps=np.where(br[:,8]==0,1,br[:,8]);D=1/(br[:,3]*taps)
    B=A.T@(D[:,None]*A); keep=np.delete(np.arange(n),slack[0])
    L=(D[:,None]*A[:,keep])@np.linalg.inv(B[np.ix_(keep,keep)])
    assert np.max(np.abs(A[:,keep].T@L-np.eye(len(keep))))<1e-8
    # Quadratic penalty on linearized line flows; affine phase offsets
    # do not affect the Hessian. Disjoint alternating non-slack bus blocks.
    return L[:,::2],L[:,1::2],{"buses":n,"branches":len(br),"source_sha256":FILES[key]}
def norm(A):return float(np.linalg.norm(A,2))
def main(d):
    seeds=(301,302,303); levels=(.01,.1,.5);k=32;r=8
    # 2 cases * 3 seeds * 3 levels * 3 regimes * 3 norm events.
    count=2*len(seeds)*len(levels)*3
    delta=.01/(3*count)
    a=float(ndtri((1+delta**(1/k))/2))
    results=[]
    for key in FILES:
        LA,LB,meta=model(d/("case"+key+".m"),key)
        H0=LA.T@LB; scale=norm(H0);H0/=scale
        U,s,Vh=np.linalg.svd(H0,full_matrices=False)
        U=U[:,:r];V=Vh[:r,:].T
        tau=float(s[r]);gap=float(s[r-1]-s[r]);m,n=H0.shape
        for seed in seeds:
            rng=np.random.default_rng(seed)
            w=rng.uniform(-1,1,len(LA))
            # Orthogonal unit proposals, and independent randomized complements.
            uu=rng.normal(size=(m,128));vv=rng.normal(size=(n,128))
            uu/=np.linalg.norm(uu,axis=0);vv/=np.linalg.norm(vv,axis=0)
            uu[:,64:]=U@(U.T@uu[:,64:])+.05*(uu[:,64:]-U@(U.T@uu[:,64:]))
            vv[:,64:]=V@(V.T@vv[:,64:])+.05*(vv[:,64:]-V@(V.T@vv[:,64:]))
            uu/=np.linalg.norm(uu,axis=0);vv/=np.linalg.norm(vv,axis=0)
            pu=U.T@uu;qv=V.T@vv
            du=np.linalg.norm(uu-U@pu,axis=0);dv=np.linalg.norm(vv-V@qv,axis=0)
            up=np.linalg.norm(pu,axis=0)
            for lev in levels:
                for regime in ("line_weight","core_only","cross_mixing"):
                    if regime=="line_weight":E=LA.T@((lev*w)[:,None]*LB)/scale
                    elif regime=="core_only":E=lev*U@V.T
                    else:
                        z=rng.normal(size=(m,r));z-=U@(U.T@z)
                        z,_=np.linalg.qr(z);E=lev*z@V.T
                    H=H0+E
                    # Offline model constructs H; online access is only H times
                    # public vectors. Reference H0, U,V are supplied; not free in deployment.
                    HV=H@V;C=U.T@HV
                    G=rng.normal(size=(n,k));HG=H@G
                    left=HG-U@(U.T@HG)
                    right=U.T@(HG-HV@(V.T@G))
                    eps=max(np.linalg.norm(HG-H0@G,axis=0))/a
                    ell=max(np.linalg.norm(left,axis=0))/a
                    rr=max(np.linalg.norm(right,axis=0))/a
                    # Floating zero/rounding tolerance is NOT a certified interval.
                    true_e=norm(E);true_l=norm(H-U@(U.T@H))
                    true_r=norm(U.T@(H-(H@V)@V.T))
                    events=[true_e<=eps+1e-12,true_l<=ell+1e-12,true_r<=rr+1e-12]
                    glob=tau+np.sqrt(2)*eps
                    angle=min(1,eps/(gap-eps)) if eps<gap else 1.
                    spectral=tau+eps+2*(1+eps)*angle
                    assert glob<=spectral+1e-12
                    bounds={"global_direct":np.full(128,glob),
                      "global_spectral":np.full(128,spectral),
                      "directional_leakage":ell*du+rr*up*dv}
                    prediction=np.sum(pu*(C@qv),axis=0)
                    actual=np.sum(uu*(H@vv),axis=0)
                    errors=np.abs(actual-prediction)
                    margins=np.tile([.01,.05,.2,.5],32)
                    # Constructed required score: R - (predicted R - margin).
                    # Decision label admits iff actual gain nonnegative.
                    truth=actual-prediction+margins>=-1e-12
                    row={"case":key,"seed":seed,"level":lev,"regime":regime,
                      "shape":[m,n],"rank":r,"tail":tau,"gap":gap,
                      "matvecs":r+k,"oracle_norm_events_pass":int(sum(events)),
                      "spectral_separation_valid":bool(eps<gap),
                      "oracle_residual":norm(H-U@C@V.T),"estimated_global_drift":float(eps),
                      "estimated_left":float(ell),"estimated_right":float(rr),
                      "proposals":len(truth),"actual_beneficial":int(truth.sum()),"methods":{}}
                    for name,b in bounds.items():
                        admit=b<=margins
                        row["methods"][name]={"admitted":int(admit.sum()),
                          "false_admissions":int((admit&~truth).sum()),
                          "bound_violations":int((errors>b+1e-12).sum()),
                          "mean_bound":float(np.mean(b))}
                    results.append(row)
    summary={}
    for name in results[0]["methods"]:
        summary[name]={a:sum(z["methods"][name][a] for z in results)
            for a in ("admitted","false_admissions","bound_violations")}
    print(json.dumps({"scope":"source-pinned network sensitivities, constructed quadratic penalties and perturbations; exact-real probability argument, float64 diagnostic, no operational or end-to-end claim",
      "probe_count":k,"union_failure_budget":.01,"per_event_delta":delta,"normal_threshold":a,
      "cells":len(results),"norm_events_pass":sum(z["oracle_norm_events_pass"] for z in results),
      "norm_events":len(results)*3,"proposals":sum(z["proposals"] for z in results),
      "spectral_separation_cells":sum(z["spectral_separation_valid"] for z in results),
      "current_matvecs_per_cell":r+k,"setup_excluded":"dense H0 and SVD, public vector delivery, core/query protocol, model acquisition, floating point certification; no per-proposal online query cost claim",
      "summary":summary,"rows":results},indent=2,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path);main(p.parse_args().directory)
