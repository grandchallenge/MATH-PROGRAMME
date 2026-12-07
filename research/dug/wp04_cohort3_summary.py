import json,sys,itertools
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_text());rows=j['rows'];methods=sorted(j['summary'])
regimes=[];data={}
for case in sorted({r['case'] for r in rows}):
 data[case]={}
 for m in methods:
  a=[r for r in rows if r['case']==case and r['method']==m]
  data[case][m]={'mean_gain':sum(r['gain'] for r in a)/len(a),'bytes':sum(r['counts']['bytes'] for r in a),'commits':sum(r['counts']['commits'] for r in a),'multi':sum(r['counts']['multi'] for r in a),'geometry_groups':sum(r['counts']['geometry_groups'] for r in a)}
 for c,t in itertools.product((.5,4.,16.),(.25,2.)):
  a=[r for r in rows if r['case']==case and r['commit_service']==c and r['rtt']==t]
  g={m:sum(r['gain'] for r in a if r['method']==m)/3 for m in methods}
  serial=max(g[m] for m in ('singleton','sequential','fresh_serial'))
  regimes.append({'case':case,'commit_service':c,'rtt':t,'gain':g,'group_winners':[m for m in ('central','dug','dug_no_geo') if g[m]>serial],'material_group_winners':[m for m in ('central','dug','dug_no_geo') if g[m]>serial+.001],'geometry_gate':g['dug']>g['dug_no_geo'] and g['dug']>g['singleton'] and g['dug']>=.99*g['central']})
assert all(r['elapsed']<=j['deadline']+1e-10 and r['counts']['violations']==0 and r['counts']['bound_violations']==0 for r in rows)
out={'datasets':data,'regimes':regimes,'strict_wins':{m:sum(m in r['group_winners'] for r in regimes) for m in ('central','dug','dug_no_geo')},'material_wins_over_point001':{m:sum(m in r['material_group_winners'] for r in regimes) for m in ('central','dug','dug_no_geo')},'geometry_gate_passes':sum(r['geometry_gate'] for r in regimes),'phase_times':{m:{k:sum(r['times'][k] for r in rows if r['method']==m) for k in rows[0]['times']} for m in methods}}
print(json.dumps(out,sort_keys=True,indent=2))
