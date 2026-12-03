from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("local_energy_policy")
m=load("multimode_calibration")
t=load("typical_closure")
f=load("finite_density_replacement")
e=load("evidence_weighted")
g=load("gradient_erasure")
h=load("homogeneous_memory")

class WP38Tests(unittest.TestCase):
    def test_local_tower_and_energy(self):
        for lam in (F(1,4),F(1),F(289,256),F(4)):
            q3,e3=s.block_level(lam,F(3,2),3,None,f.solve)
            q5,e5=s.block_level(lam,F(3,2),5,(3,q3),f.solve)
            self.assertTrue(all(x>=0 for x in e3.values()))
            self.assertTrue(all(x>=0 for x in e5.values()))
            self.assertTrue(all(q3[x]==-q3[tuple(1-v for v in x)] for x in q3))
            self.assertTrue(all(q5[x]==-q5[tuple(1-v for v in x)] for x in q5))
    def test_grouped_transfer(self):
        for lam in (F(1),F(289,256),F(4)):
            N=12;R=m.PinnedRing(N,N//2,lam)
            q,energy=s.block_level(lam,F(3,2),3,None,f.solve)
            ref=t.IntegerRing(N,N//2,lam)
            self.assertEqual(s.window_mean(R,energy,lam),sum(v*ref.prob(dict(enumerate(x))) for x,v in energy.items()))
            row=s.window_covariance(R,q,lam)
            self.assertEqual(row[0],sum(v*v*ref.prob(dict(enumerate(x))) for x,v in q.items()))
            for j in (1,4,5,6):
                U=sorted(set(range(5))|{(i+j)%N for i in range(5)})
                z=F(0)
                for bits in product((0,1),repeat=len(U)):
                    x=dict(zip(U,bits));z+=q[tuple(x[i] for i in range(5))]*q[tuple(x[(i+j)%N] for i in range(5))]*ref.prob(x)
                self.assertEqual(z,row[j])
    def test_full_sector_local_bound(self):
        N=6;lam=F(289,256);_,d,_=g.half_density_static(F(17,16))
        xs=h.sector(N,N//2);b=h.ring(N);G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
        q,E=s.block_level(lam,d,3,None,f.solve)
        # Alternating weights give an exact rational nonconstant mode.
        a=[F((-1)**i) for i in range(N)]
        W=[sum(a[i]*(g.psi(x[(i-1)%N],x[i],x[(i+1)%N])-d*x[i]) for i in range(N)) for x in xs]
        R=[sum(a[i]*q[tuple(x[(i+j)%N] for j in range(-2,3))] for i in range(N)) for x in xs]
        U=[w-r for w,r in zip(W,R)]
        _,EU=f.poisson(G,U,pi)
        ring=m.PinnedRing(N,N//2,lam)
        local=s.window_mean(ring,E,lam)
        self.assertLessEqual(EU,2*N*local)
        self.assertGreaterEqual(h.dot(R,R,pi),0)
    def test_hierarchy_bound(self):
        N=16;lam=F(101,100)**2;_,d,_=g.half_density_static(F(101,100))
        _,cw,_=m.local_covariances(N,lam,d)
        out,levels=s.hierarchy(m.PinnedRing(N,N//2,lam),lam,d,[3,5],f.solve,m.spectrum_upper,e.sqrt_bounds,t.gap_lower(N,N//2,lam),[1,2],cw)
        self.assertEqual([l[0] for l in levels],[3,5])
        self.assertTrue(all(x>=0 for a in out.values() for x in a))
    def test_reused_calibration(self):
        N=16;root=F(101,100);modes=[(1,'c'),(1,'s'),(2,'c')]
        gap=t.gap_lower(N,N//2,root*root)
        old=m.calibrate(N,root,modes,gap,e.sqrt_bounds)
        new,energies,levels=s.calibrate_local(N,root,modes,gap,[3,5],f.solve,e.sqrt_bounds,m)
        self.assertEqual((old[0],old[2],old[3]),(new[0],new[2],new[3]))
        self.assertTrue(all(a<=b for a,b in zip(new[1],old[1])))
        self.assertEqual(new[1][0],new[1][1])
    def test_policy_budget_and_support(self):
        paths=[(0,1),(0,2)];cost=[F(1,10)]*3
        self.assertEqual(s.path_budget(paths,cost),F(1,5))
        cal=(F(1,4),[F(1,10)]*3,[[F(1,20)]*3 for _ in range(3)],[F(1,100)]*3)
        full=m.weighted_endpoint_budget(cal,[0,1,2],{0,1,2},F(1,2),e.sqrt_bounds)
        pruned=s.policy_transport(cal,[0,1,2],{0,1,2},F(1,2),paths,e.sqrt_bounds)
        self.assertEqual(full[0],pruned[0])
        self.assertLess(pruned[1],full[1]);self.assertLess(pruned[2],full[2])
        self.assertEqual(full,s.policy_transport(cal,[0,1,2],{0,1,2},F(1,2),[(0,1,2)],e.sqrt_bounds))
    def test_adaptive_actual_cost(self):
        # Two-slot branch with three binary inputs: arbitrary product sensor laws.
        p=[F(1,3),F(1,4),F(2,3)];q=[F(1,2),F(1,3),F(3,4)]
        def law(r):
            return {(a,b):(r[0] if a else 1-r[0])*(r[a+1] if b else 1-r[a+1]) for a,b in product((0,1),repeat=2)}
        P,Q=law(p),law(q);diff=sum(abs(P[x]-Q[x]) for x in P)
        costs=[2*abs(x-y) for x,y in zip(p,q)]
        actual=costs[0]+(1-p[0])*costs[1]+p[0]*costs[2]
        self.assertLessEqual(diff,actual)
        self.assertLessEqual(actual,s.path_budget([(0,1),(0,2)],costs))
    def test_rejections(self):
        with self.assertRaises(ValueError):s.path_budget([(0,0)],[1])
        with self.assertRaises(ValueError):s.block_level(1,1,4,None,f.solve)
