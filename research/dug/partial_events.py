"""Partial-event WP03 discriminator. Known dictionary and certified weight boxes.
No live event, AC, privacy or deployment claims; float64 diagnostic."""
import argparse,json,math
from pathlib import Path
import numpy as np
from scipy.special import ndtri
from spectral_discriminator import FILES,model,norm
from structured_transport import smallnorm

def uncertain_norm(A,B,beta):
    if A.shape[1]==0:return 0.
    # Sup over independent |z_i|<=beta, safe triangle and factor-product bounds.
    return beta*min(float(np.sum(np.linalg.norm(A,axis=0)*np.linalg.norm(B,axis=0))),
                    norm(A)*norm(B))

def run(d):
    r=8;N=128;k=16;seeds=(301,302,303);qs=(4,16,48);betas=(.03,.15,.6);epochs=4
    cells=2*len(seeds)*len(qs)*len(betas)*epochs
    delta=.01/(2*cells);c=float(ndtri((1+delta**(1/k))/2))
    rows=[]
    for case in FILES:
        LA,LB,_=model(d/("case"+case+".m"),case)
        H0=LA.T@LB;scl=norm(H0);H0/=scl
        A=LA.T/np.sqrt(scl);B=LB.T/np.sqrt(scl)
        U,s,Vh=np.linalg.svd(H0,full_matrices=False);U=U[:,:r];V=Vh[:r,:].T
        tau=float(s[r]);C0=np.diag(s[:r]);m,n=H0.shape;L=A.shape[1]
        A0=U.T@A;B0=V.T@B;A1=A-U@A0;B1=B-V@B0
        importance=np.linalg.norm(A,axis=0)*np.linalg.norm(B,axis=0)
        for seed in seeds:
            rng=np.random.default_rng(seed)
            for q in qs:
                for beta in betas:
                    public=np.zeros(L)
                    for t in range(epochs):
                        # Known updates accumulate; hidden window is a new bounded
                        # snapshot residual, NOT an accumulating unreported history.
                        ids=rng.choice(L,size=3,replace=False)
                        public[ids]+=rng.choice([-.15,.15],3)
                        unknown=rng.choice(L,q,replace=False)
                        hidden=rng.choice([-beta,0.,beta],q,p=[.125,.75,.125])
                        truth_w=public.copy();truth_w[unknown]+=hidden
                        H=H0+(A*truth_w)@B.T
                        u=rng.normal(size=(m,N));v=rng.normal(size=(n,N))
                        u[:,N//2:]=U@(U.T@u[:,N//2:])+.05*(u[:,N//2:]-U@(U.T@u[:,N//2:]))
                        v[:,N//2:]=V@(V.T@v[:,N//2:])+.05*(v[:,N//2:]-V@(V.T@v[:,N//2:]))
                        u/=np.linalg.norm(u,axis=0);v/=np.linalg.norm(v,axis=0)
                        pu=U.T@u;qv=V.T@v
                        up=np.linalg.norm(pu,axis=0);vp=np.linalg.norm(qv,axis=0)
                        du=np.linalg.norm(u-U@pu,axis=0);dv=np.linalg.norm(v-V@qv,axis=0)
                        # Fixed constructed score offset from initial reference only;
                        # independent of current true residual and method prediction.
                        off=np.tile([-.05,-.01,.01,.05,.2,-.2,.005,-.005],N//8)-np.sum(u*(H0@v),axis=0)
                        actual=np.sum(u*(H@v),axis=0)+off
                        truth=actual>=0
                        out={};intervals={}
                        # All query replies are exact-real model scalars in theory.
                        # Logical payload model: scalar weight query index+reply,
                        # matvec input+output, exact fallback raw action vectors+reply.
                        ixbytes=((L-1).bit_length()+7)//8
                        raw=8*(m+n+1);base_sig=8*(2*r+2)
                        def record(name,pred,bd,wqueries=0,matvecs=0,extra=0,selective_extra=0):
                            admit=pred-bd>=0;reject=pred+bd<0
                            resolved=admit|reject;unresolved=int((~resolved).sum())
                            violations=int((np.abs(actual-pred)>bd+1e-10).sum())
                            bad=int(((admit&~truth)|(reject&truth)).sum())
                            assert not violations and not bad,(case,seed,q,beta,t,name)
                            intervals[name]=(pred-bd,pred+bd)
                            out[name]={"admit":int(admit.sum()),"reject":int(reject.sum()),
                                "unresolved":unresolved,"wrong":bad,"violations":violations,
                                "weight_queries":wqueries,"matvecs":matvecs,"scalar_fallbacks":unresolved,
                                "signature_bytes":N*(base_sig+extra)+selective_extra,
                                "acquisition_bytes":wqueries*(ixbytes+8)+matvecs*8*(m+n),
                                "fallback_bytes":unresolved*raw,
                                "mean_bound":float(np.mean(bd))}
                        # All methods use same public dictionary and support/box.
                        # Fixed basis, direct signed block bounds and robust uncertainty.
                        order=np.argsort(-importance[unknown],kind="stable")
                        rand_order=rng.permutation(q)
                        for label,perm in (("importance",order),("random",rand_order)):
                            for budget in (0,2,4,8,"all"):
                                if label=="random" and budget in (0,"all"):continue
                                kq=q if budget=="all" else min(budget,q);known=perm[:kq];un=unknown[perm[kq:]]
                                w=public.copy();w[unknown[known]]+=hidden[known]
                                ix=np.flatnonzero(w)
                                C=C0+(A0[:,ix]*w[ix])@B0[:,ix].T
                                p=np.sum(pu*(C@qv),axis=0)+off
                                b10=smallnorm(A1[:,ix]*w[ix],B0[:,ix])
                                b01=smallnorm(A0[:,ix]*w[ix],B1[:,ix])
                                b11=tau+smallnorm(A1[:,ix]*w[ix],B1[:,ix])
                                e00=uncertain_norm(A0[:,un],B0[:,un],beta)
                                e10=uncertain_norm(A1[:,un],B0[:,un],beta)
                                e01=uncertain_norm(A0[:,un],B1[:,un],beta)
                                e11=uncertain_norm(A1[:,un],B1[:,un],beta)
                                # A separate bound on the entire uncertain part can
                                # improve the sum of its projected block bounds.
                                unc=np.minimum(uncertain_norm(A[:,un],B[:,un],beta),
                                    e00*up*vp+e10*du*vp+e01*up*dv+e11*du*dv)
                                bd=b10*du*vp+b01*up*dv+b11*du*dv+unc
                                record(f"{label}{budget}",p,bd,wqueries=kq)
                                if label=="importance":
                                    # Exact center augmentation, exact support function
                                    # of the box in the proposed bilinear direction.
                                    union=np.union1d(ix,un)
                                    ap=A[:,union].T@u;bp=B[:,union].T@v
                                    p2=np.sum(pu*(s[:r,None]*qv),axis=0)+off+np.sum(w[union,None]*ap*bp,axis=0)
                                    ia=np.searchsorted(union,un)
                                    b2=tau*du*dv+beta*np.sum(np.abs(ap[ia]*bp[ia]),axis=0)
                                    record(f"box{budget}",p2,b2,wqueries=kq,extra=int(16*len(union)))
                                    # Post-hoc cascade: request factor signatures only
                                    # for decisions the fixed basis cannot resolve.
                                    first_lo,first_hi=intervals[f"importance{budget}"]
                                    need=(first_lo<0)&(first_hi>=0)
                                    lo=np.where(need,np.maximum(first_lo,p2-b2),first_lo)
                                    hi=np.where(need,np.minimum(first_hi,p2+b2),first_hi)
                                    assert np.all(lo<=hi+1e-10)
                                    record(f"cascade{budget}",.5*(lo+hi),np.maximum(0,.5*(hi-lo)),
                                           wqueries=kq,selective_extra=int(16*len(union)*need.sum()))

                        # Direct residual competitor: use same reference bases, exact
                        # core from H V, two Gaussian upper bounds (matrix fixed
                        # before probes); retain exact left cross-block from H V.
                        HV=H@V;C=U.T@HV;G=rng.normal(size=(n,k));HG=H@G
                        Gp=G-V@(V.T@G)
                        Hp=HG-HV@(V.T@G)
                        Pp=U.T@Hp;Rp=Hp-U@Pp
                        a10=norm(HV-U@C)
                        a01=float(np.max(np.linalg.norm(Pp,axis=0))/c)
                        a11=float(np.max(np.linalg.norm(Rp,axis=0))/c)
                        true01=norm(U.T@H-C@V.T)
                        true11=norm(H-U@(U.T@H)-HV@V.T+U@C@V.T)
                        checks=int(true01<=a01+1e-10)+int(true11<=a11+1e-10)
                        p=np.sum(pu*(C@qv),axis=0)+off
                        record("matvec",p,a10*du*vp+a01*up*dv+a11*du*dv,matvecs=r+k)
                        lo=np.maximum(intervals["importance8"][0],intervals["matvec"][0])
                        hi=np.minimum(intervals["importance8"][1],intervals["matvec"][1])
                        assert np.all(lo<=hi+1e-10)
                        record("hybrid8",.5*(lo+hi),np.maximum(0,.5*(hi-lo)),
                               wqueries=min(q,8),matvecs=r+k)
                        # Exact scalar query for every proposal, separate access
                        # primitive. Costs include sending full private vectors.
                        rows.append({"case":case,"seed":seed,"q":q,"beta":beta,"epoch":t,
                            "m":m,"n":n,"proposals":N,"beneficial":int(truth.sum()),
                            "hidden_nonzero":int(np.count_nonzero(hidden)),
                            "norm_checks":checks,"raw_query_bytes":N*raw,
                            "public_event_payload":3*(ixbytes+8)+q*ixbytes+8,
                            "methods":out})
    summary={}
    for name in rows[0]["methods"]:
        z=[a["methods"][name] for a in rows]
        summary[name]={x:sum(y[x] for y in z) for x in
          ("admit","reject","unresolved","wrong","violations","weight_queries","matvecs","scalar_fallbacks","signature_bytes","acquisition_bytes","fallback_bytes")}
        v=summary[name];v["payload_with_fallback"]=v["signature_bytes"]+v["acquisition_bytes"]+v["fallback_bytes"]
    print(json.dumps({"scope":"pinned PGLib DC sensitivities; constructed partial event snapshots and fresh proposals, supplied complete dictionary and support/box, exact-real conditional proofs evaluated in float64",
        "cells":len(rows),"proposals":len(rows)*N,"beneficial":sum(z["beneficial"] for z in rows),
        "norm_checks_pass":sum(z["norm_checks"] for z in rows),"norm_checks":2*len(rows),
        "probe_union_failure":.01,"probe_threshold":c,"raw_query_bytes":sum(z["raw_query_bytes"] for z in rows),
        "common_public_event_bytes":sum(z["public_event_payload"] for z in rows),
        "cost_model":"FP64 logical payload, scalar weight request index+reply, matvec full input+output, unresolved exact fallback full action vectors+scalar; direct exact scalar baseline same fallback oracle. Common public event data separate. No setup, result labels, framing, computation, latency or multicast. Query access types distinct; not measured service costs.",
        "summary":summary,"rows":rows},indent=2,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path);run(p.parse_args().directory)
