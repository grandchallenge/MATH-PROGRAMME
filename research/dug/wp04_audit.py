"""Post-run observation-only audit. No change to frozen decisions."""
import argparse,json
from pathlib import Path
def main(directory):
 s=(Path(__file__).parent/'wp04_cohort.py').read_text()
 def insert(old,new):
  nonlocal s
  assert s.count(old)==1,old
  s=s.replace(old,new)
 insert('ver=[0]*N;queue=[];history=[f.copy()];rows=[]','''ver=[0]*N;queue=[];history=[f.copy()];rows=[]
 diag=dict(subsets=0,exact_feasible=0,cert_feasible=0,exact_positive_feasible=0,positive_local_lower=0,
   positive_geometry_lower=0,local_lower_positive_but_feasibility_uncertified=0,
   geometry_lower_positive_but_feasibility_uncertified=0,local_selected=0,geometry_selected=0,
   exact_selected=0,three_plus_groups=0,nonzero_higher=0,higher_abs_max=0.,higher_abs_sum=0.,
   higher_bound_max=0.,higher_bound_violations=0,group_size_hist=[0]*5)''')
 insert('if not group:return\n   # Actual','if not group:return\n   diag["group_size_hist"][len(group)]+=1\n   # Actual')
 insert('  def best_exact():','''  # Evaluate the finite higher-order residual once per subset, offline only.
  for group in groups:
   gg,ff=exact(group,False)
   diag["subsets"]+=1;diag["exact_feasible"]+=int(ff)
   diag["cert_feasible"]+=int(feasible(group))
   diag["exact_positive_feasible"]+=int(ff and gg>1e-12)
   if len(group)>=3:
    singles=sum(exact([a],False)[0] for a in group)
    pairs=sum(exact([a,b],False)[0]-exact([a],False)[0]-exact([b],False)[0] for a,b in itertools.combinations(group,2))
    rem=abs(gg-singles-pairs)
    bound=sum(M3*min(a["di"]*b["dn"]*c["dn"],b["di"]*a["dn"]*c["dn"],c["di"]*a["dn"]*b["dn"]) for a,b,c in itertools.combinations(group,3))
    diag["three_plus_groups"]+=1;diag["nonzero_higher"]+=int(rem>1e-10)
    diag["higher_abs_max"]=max(diag["higher_abs_max"],rem)
    diag["higher_abs_sum"]+=rem;diag["higher_bound_max"]=max(diag["higher_bound_max"],bound)
    diag["higher_bound_violations"]+=int(rem>bound+1e-8)
    assert rem<=bound+1e-8
  def best_exact():''')
 insert('    cnt["geometry_tests" if geo else "local_tests"]+=1','''    cnt["geometry_tests" if geo else "local_tests"]+=1
    kind="geometry" if geo else "local"
    diag["positive_"+kind+"_lower"]+=int(l>1e-12)
    diag[kind+"_lower_positive_but_feasibility_uncertified"]+=int(l>1e-12 and not feasible(group))''')
 insert('  if method=="central":commit(best_exact())','  if method=="central":\n   chosen=best_exact();diag["exact_selected"]+=int(bool(chosen));commit(chosen)')
 insert('   chosen=best_cert(False)','   chosen=best_cert(False)\n   diag["local_selected"]+=int(bool(chosen))')
 insert('    chosen=best_cert(True)','    chosen=best_cert(True)\n    diag["geometry_selected"]+=int(bool(chosen))')
 insert('     cnt["fallback_batches"]+=1;chosen=best_exact()','     cnt["fallback_batches"]+=1;chosen=best_exact();diag["exact_selected"]+=int(bool(chosen))')
 insert('"counts":cnt,"trajectory":rows}','"counts":cnt,"trajectory":rows,"diagnostic":diag}')
 # Execute only the same frozen main, with diagnostic fields appended.
 ns={"__name__":"wp04_audit_instrumented"};exec(compile(s,'wp04_audit_instrumented','exec'),ns)
 ns["main"](directory)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("directory",type=Path);main(p.parse_args().directory)
