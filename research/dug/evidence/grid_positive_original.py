"""WP00 discriminator: exact finite decision information on a PGLib DC model.
Not AC feasibility, operational safety, or a DUG benchmark acceptance claim.
"""
import argparse, hashlib, itertools, json, math, re
from fractions import Fraction as F
from pathlib import Path
import sympy as sp

REV="dc6be4b2f85ca0e776952ec22cbd4c22396ea5a3"
SHA="bd5c568621de65e4b0922317010868bc7fa94173807faa10ea8fdbbe77c28106"
URL=f"https://raw.githubusercontent.com/power-grid-lib/pglib-opf/{REV}/pglib_opf_case14_ieee.m"
def rows(s,name):
    body=re.search(r"mpc\."+name+r"\s*=\s*\[(.*?)\];",s,re.S).group(1)
    return [[F(v) for v in line.split("%")[0].strip().rstrip(";").split()]
            for line in body.splitlines() if line.split("%")[0].strip()]
def model(path):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SHA
    s=raw.decode()
    bus,gen,br=map(lambda name:rows(s,name),["bus","gen","branch"])
    n=len(bus); idx={int(r[0]):i for i,r in enumerate(bus)}
    slack=next(i for i,r in enumerate(bus) if r[1]==3)
    assert all(r[4]==0 for r in bus) # no real shunt load
    assert all(r[9]==0 for r in br) # no phase shift
    active=[r for r in br if r[10]==1]
    A=sp.zeros(len(active),n); B=sp.zeros(n,n); coeff=[]
    for k,r in enumerate(active):
        i,j=idx[int(r[0])],idx[int(r[1])]
        A[k,i]=1;A[k,j]=-1
        coeff.append(1/(r[3]*(r[8] or 1)))
    D=sp.diag(*coeff); B=A.T*D*A
    keep=[i for i in range(n) if i!=slack]
    T=sp.zeros(n,len(keep))
    for i,k in enumerate(keep):T[k,i]=1
    L=D*A*T*(T.T*B*T).inv()*T.T
    # L maps MW net injections to MW flows; slack angle fixed.
    p=sp.Matrix([-r[2] for r in bus]); slackgen=None
    for r in gen:
        if r[7]==0:continue
        i=idx[int(r[0])]
        if i==slack:
            assert slackgen is None;slackgen=r
        else:
            assert r[9]<=r[1]<=r[8]
            p[i]+=r[1]
    base_slack=-sum(p)
    p[slack]+=base_slack
    assert sum(p)==0 and slackgen[9]<=base_slack<=slackgen[8]
    d=[]
    for b in (14,13):
        v=sp.zeros(n,1);v[slack]=1;v[idx[b]]=-1;d.append(v)
    f0,fa,fb=L*p,L*d[0],L*d[1]
    assert A.T*f0==p and A.T*fa==d[0] and A.T*fb==d[1]
    # Each integer inequality a*x+b*y<=c, exact scaled rational.
    inequalities=[]
    def add(a,b,c):
        a,b,c=map(F,(a,b,c));den=math.lcm(a.denominator,b.denominator,c.denominator)
        inequalities.append(tuple(int(v*den) for v in (a,b,c)))
    for k,r in enumerate(active):
        assert r[5]>0 and abs(f0[k])<=r[5]
        add(fa[k],fb[k],r[5]-f0[k])
        add(-fa[k],-fb[k],r[5]+f0[k])
    add(1,1,slackgen[8]-base_slack)
    add(-1,-1,base_slack-slackgen[9])
    return inequalities,{"buses":n,"branches":len(active),"slack_bus":int(bus[slack][0]),
        "base_slack_mw":str(base_slack),"base_max_flow_utilization":float(max(abs(f0[k])/r[5] for k,r in enumerate(active))),
        "constraints":len(inequalities),"source_sha256":SHA,"source_url":URL}
def study(ineq,bits,horizon):
    N=1<<bits
    # All public future cumulative shocks, specified ex ante, independent
    # of whether the initial pair is feasible. This is a vector of
    # scenario decisions, NOT a policy or reachability guarantee.
    shifts=sorted({(10*i,10*j) for i in range(horizon+1) for j in range(horizon+1-i)})
    def verdict(x,y):
        out=0
        for k,(dx,dy) in enumerate(shifts):
            if all(a*(x+dx)+b*(y+dy)<=c for a,b,c in ineq):
                out|=1<<k
        return out
    table=[[verdict(x,y) for y in range(N)] for x in range(N)]
    classes={}
    for x,row in enumerate(table):classes.setdefault(tuple(row),[]).append(x)
    # Full support => distinct decision rows form complete multipartite graph.
    K=len(classes)
    fixed=(K-1).bit_length()
    # Receiver announces stop/continue at start and after each forward bit.
    # Query only when not all candidate outcomes agree at known y.
    totals=0; worst=0; depths=[0]*(bits+1); safe=0
    # One shared decision table for this finite study; charge its construction
    # explicitly as N*N*scenario count feasibility evaluations.
    for y in range(N):
        prefix=[None]*(2*N)
        for x in range(N):prefix[N+x]=table[x][y]
        for z in range(N-1,0,-1):
            prefix[z]=prefix[2*z] if prefix[2*z]==prefix[2*z+1] else None
        for x in range(N):
            z=1;k=0
            while prefix[z] is None:
                z=2*z+((x>>(bits-1-k))&1);k+=1
            assert prefix[z]==table[x][y]
            c=2*k+1
            totals+=c;worst=max(worst,c);depths[k]+=1
            safe+=bool(table[x][y]&1)
    # witness: same current full row but distinct future vector rows
    return {"horizon":horizon,"scenarios":shifts,"pairs":N*N,"decision_rows":K,
        "one_way_fixed_bits":fixed,"raw_x_bits":bits,"mean_prefix_total_bits":str(F(totals,N*N)),
        "mean_prefix_total_float":totals/(N*N),"worst_prefix_bits":worst,
        "forward_depth_histogram":depths,"initial_feasible_pairs":safe,
        "setup_feasibility_evaluations":N*N*len(shifts)},table

def main():
    ap=argparse.ArgumentParser();ap.add_argument("case",type=Path);ap.add_argument("--bits",type=int,default=7)
    a=ap.parse_args();assert 1<=a.bits<=8
    ineq,meta=model(a.case);out=[];tables=[]
    for h in (0,1,2):
        r,t=study(ineq,a.bits,h);out.append(r);tables.append(t)
    assert all(out[i]["decision_rows"]<=out[i+1]["decision_rows"] for i in range(2))
    witness=None;N=1<<a.bits;prev={}
    for x in range(N):
        row=tuple(tables[0][x])
        if row in prev and tables[2][prev[row]]!=tables[2][x]:
            z=prev[row]; y=next(y for y in range(N) if tables[2][z][y]!=tables[2][x][y])
            witness={"x":z,"x_prime":x,"y":y,"current_decision":tables[0][z][y],
                     "future_scenario_mask":tables[2][z][y],"future_scenario_mask_prime":tables[2][x][y]}
            break
        prev.setdefault(row,x)
    print(json.dumps({"scope":"standardized PGLib topology/data; constructed integer load stress; exact DC active-flow and slack active-power limits only; no AC, angles, contingencies, reserve, or operational guarantee",
        "model":meta,"input_bits":a.bits,"load_increments_mw":[0,N-1],"load_buses":[14,13],
        "scenario_results":out,"continuation_witness":witness,
        "excluded_costs":"shared network/model, table distribution, codebook construction/storage, framing, authentication, latency; report setup counts separately; no free private oracle"},indent=2,sort_keys=True))
if __name__=="__main__":main()
