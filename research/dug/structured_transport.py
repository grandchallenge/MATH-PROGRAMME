"""Structured WP03 transport; float64 diagnostic, known complete events."""
import argparse,json
from pathlib import Path
import numpy as np
from spectral_discriminator import FILES,model,norm

def trunc(A,B,k):
    Ua,Ra=np.linalg.qr(A,mode="reduced");Vb,Rb=np.linalg.qr(B,mode="reduced")
    X,s,Yh=np.linalg.svd(Ra@Rb.T,full_matrices=False)
    r=min(k,len(s))
    return Ua@X[:,:r],s[:r],Vb@Yh[:r].T,float(s[r]) if r<len(s) else 0.,len(s)
def smallnorm(A,B):
    if A.shape[1]==0:return 0.
    _,Ra=np.linalg.qr(A,mode="reduced")
    _,Rb=np.linalg.qr(B,mode="reduced")
    return norm(Ra@Rb.T)
def main(d):
    rows=[];r=8;steps=24;N=128
    for key in FILES:
        LA,LB,meta=model(d/("case"+key+".m"),key)
        H0=LA.T@LB;scale=norm(H0);H0/=scale
        X,s,Yh=np.linalg.svd(H0,full_matrices=False)
        U=X[:,:r];V=Yh[:r,:].T;S=s[:r];tau=float(s[r])
        m,n=H0.shape;L=len(LA);A=LA.T/np.sqrt(scale);B=LB.T/np.sqrt(scale)
        C0=np.diag(S)
        for seed in (301,302,303):
            rng=np.random.default_rng(seed)
            u=rng.normal(size=(m,N));v=rng.normal(size=(n,N))
            u[:,64:]=U@(U.T@u[:,64:])+.05*(u[:,64:]-U@(U.T@u[:,64:]))
            v[:,64:]=V@(V.T@v[:,64:])+.05*(v[:,64:]-V@(V.T@v[:,64:]))
            u/=np.linalg.norm(u,axis=0);v/=np.linalg.norm(v,axis=0)
            pu=U.T@u;qv=V.T@v
            up=np.linalg.norm(pu,axis=0);vp=np.linalg.norm(qv,axis=0)
            du=np.linalg.norm(u-U@pu,axis=0);dv=np.linalg.norm(v-V@qv,axis=0)
            # Offset fixed from reference truth, not current method predictions.
            offset=np.tile([-.05,.01,.05,.2],N//4)-np.sum(u*(H0@v),axis=0)
            active=rng.choice(L,size=6,replace=False)
            for regime in ("sparse_repeat","sparse_reverse","expanding"):
                ticks=np.zeros(L,dtype=np.int64);w=np.zeros(L);survivors={}
                for t in range(steps+1):
                    event=None
                    if t:
                        if regime=="sparse_repeat":i=int(active[(t-1)%6]);z=.15
                        elif regime=="sparse_reverse":
                            i=int(active[(t-1)%6]);z=.15 if (t-1)//6%2==0 else -.15
                        else:i=int((int(active[0])+t-1)%L);z=.15
                        ticks[i]+=1 if z>0 else -1;w=.15*ticks;event=[i,z]
                    inds=np.flatnonzero(w);q=len(inds)
                    # Offline dense oracle and dense comparator only.
                    E=(A[:,inds]*w[inds])@B[:,inds].T;H=H0+E
                    actual=np.sum(u*(H@v),axis=0)+offset
                    aa=U.T@A[:,inds];bb=V.T@B[:,inds]
                    C=C0+(aa*w[inds])@bb.T
                    pred=np.sum(pu*(C@qv),axis=0)+offset
                    a=norm(H@V-U@C);b=norm(U.T@H-C@V.T)
                    R=H-U@(U.T@H)-(H@V)@V.T+U@C@V.T
                    c=norm(R)
                    dense_bound=a*du*vp+b*up*dv+c*du*dv
                    # Fixed bases, model-native rank-one perturbation envelope.
                    da=np.linalg.norm(A[:,inds]-U@aa,axis=0)
                    db=np.linalg.norm(B[:,inds]-V@bb,axis=0)
                    wa=np.abs(w[inds])
                    al=float(np.sum(wa*da*np.linalg.norm(bb,axis=0)))
                    bl=float(np.sum(wa*np.linalg.norm(aa,axis=0)*db))
                    cl=tau+float(np.sum(wa*da*db))
                    fixed_bound=al*du*vp+bl*up*dv+cl*du*dv
                    aperp=A[:,inds]-U@aa;bperp=B[:,inds]-V@bb
                    # Signed corrections, computed only in factor coordinates.
                    a2=smallnorm(aperp*w[inds],bb)
                    b2=smallnorm(aa*w[inds],bperp)
                    c2=tau+smallnorm(aperp*w[inds],bperp)
                    small_bound=a2*du*vp+b2*up*dv+c2*du*dv
                    assert np.all(small_bound<=fixed_bound+1e-10)
                    aug_pred=np.sum(pu*(S[:,None]*qv),axis=0)
                    aug_pred+=np.sum((A[:,inds].T@u)*(B[:,inds].T@v)*w[inds,None],axis=0)
                    aug_pred+=offset
                    tail=tau*du*dv
                    F=np.column_stack((U*S,A[:,inds]*w[inds]));G=np.column_stack((V,B[:,inds]))
                    methods={"fixed_dense":(pred,dense_bound,r,2),
                             "fixed_events":(pred,fixed_bound,r,2),
                             "fixed_signed":(pred,small_bound,r,2),
                             "exact_augmented":(aug_pred,tail,r+q,2)}
                    dims={}
                    for k in (8,12,16):
                        W,sk,Z,discard,size=trunc(F,G,k)
                        wu=W.T@u;zv=Z.T@v
                        p=np.sum(wu*(sk[:,None]*zv),axis=0)+offset
                        bound=tail+discard*np.linalg.norm(u-W@wu,axis=0)*np.linalg.norm(v-Z@zv,axis=0)
                        methods[f"transport{k}"]=(p,bound,len(sk),4)
                        dims[f"transport{k}"]={"small_svd_dim":size,"discard":discard}
                    out={}
                    for name,(p,b,k,extra) in methods.items():
                        admit=p-b>=0;truth=actual>=0
                        viol=int(np.sum(np.abs(actual-p)>b+1e-10));assert not viol,(key,seed,regime,t,name,viol)
                        bad=int(np.sum(admit&~truth));assert not bad
                        if t==0:survivors[name]=admit.copy()
                        else:survivors[name]&=admit
                        refresh=(m+n+1)*k*8 if name.startswith("transport") and t else 0
                        event_bytes=8+((L-1).bit_length()+7)//8 if t else 0
                        out[name]={"admitted":int(admit.sum()),"false_admissions":bad,
                          "bound_violations":viol,"surviving_initial_admits":int(survivors[name].sum()),
                          "mean_error_bound":float(b.mean()),"signature_bytes_per_pair":(2*k+extra)*8,
                          "central_basis_bytes":refresh,"event_bytes":event_bytes}
                    rows.append({"case":key,"seed":seed,"regime":regime,"epoch":t,"active_edges":q,
                       "event":event,"true_beneficial":int((actual>=0).sum()),"proposals":N,
                       "shape":[m,n],"tau":tau,"transport":dims,"methods":out})
    summary={}
    for name in rows[0]["methods"]:
        z=[a["methods"][name] for a in rows]
        summary[name]={x:sum(y[x] for y in z) for x in ("admitted","false_admissions","bound_violations","central_basis_bytes","event_bytes")}
        summary[name]["signature_bytes"]=sum(a["proposals"]*a["methods"][name]["signature_bytes_per_pair"] for a in rows)
        summary[name]["final_survivors"]=sum(a["methods"][name]["surviving_initial_admits"] for a in rows if a["epoch"]==steps)
        summary[name]["initial_admits"]=sum(a["methods"][name]["admitted"] for a in rows if a["epoch"]==0)
    raw=sum(a["proposals"]*sum(a["shape"])*8 for a in rows)
    print(json.dumps({"scope":"Known complete sparse line-weight events on pinned DC quadratic sensitivities; constructed proposals, float64 diagnostic; not unknown coupling or operational validation",
      "rows":rows,"summary":summary,"total_proposals":sum(a["proposals"] for a in rows),
      "true_beneficial":sum(a["true_beneficial"] for a in rows),"raw_vector_bytes":raw,
      "cost_boundary":"Illustrative FP64 payload; reference and line dictionary supplied; replicated transport avoids central basis payload only if all parties compute agreed bases; core constructed locally, no fresh matvecs except dense comparator; no framing, latency, offset, output, setup or compute costs"},
      indent=2,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path);main(p.parse_args().directory)
