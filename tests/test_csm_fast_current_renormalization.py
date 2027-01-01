from pathlib import Path
from fractions import Fraction as F
import importlib.util,unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(n):
    s=importlib.util.spec_from_file_location(n,root/(n+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
z=load("fast_current_renormalization");old=load("canonical_static_memory")
class FastCurrentTests(unittest.TestCase):
    def test_motif(self):
        for A in (1,2,4,16,1024):
            p2=F(1,1+A**2);p4=F(1,1+A**4)
            x=z.motif_currents(A);y=z.motif_currents(A,True)
            self.assertEqual(x,(-p4-p2,F(1,2),p2))
            self.assertEqual(y,(-p2,-F(1,2),p4+p2))
            self.assertEqual(sum(x)-sum(y),F(A**4-1,A**4+1))
            self.assertEqual(tuple(a-b for a,b in zip(x,y)),(-p4,1,-p4))
    def test_weighted_motif(self):
        # Exact discrete Helmholtz recurrence d_left+d_right=2*cos(theta)*d_mid.
        for c in (F(-1,2),0,F(1,2),1):
            d=(F(3),F(5),10*c-3)
            A=4
            x=z.motif_currents(A);y=z.motif_currents(A,True)
            self.assertEqual(sum(w*(a-b) for w,a,b in zip(d,x,y)),5*(1-2*F(c)/(1+A**4)))
    def test_packing(self):
        for n in (160,162,200,512,1024):
            rows=list(range(0,10*(n//10),10))
            cols=[c for c in rows if 8*c>=n and 4*c<=n]
            self.assertGreaterEqual(len(rows)*len(cols),F(n*n,3200))
            self.assertTrue(all(F(1,8)<=F(2*c+5,2*n)<=F(1,3) for c in cols))
    def test_constants(self):
        v,U,_,_,_=old.canonical_bounds(1024)
        a,c,C,u,theta,d,f=z.block_constants(1024,v,U)
        n=z.minimum_side(a,c,v)
        self.assertEqual(n%2,0);self.assertGreaterEqual(n*n*c*v,2*a*a)
        self.assertGreater(d,0);self.assertLess(d,a/U)
        rate,mass,lower=z.fast_mass_bound(u,C,a,n,1,U)
        self.assertEqual(mass,d);self.assertTrue(0<lower<mass)
        self.assertEqual(f,d*U/a)
        self.assertGreater(z.block_constants(1024,v,U,True)[1],c)
    def test_spectral_mass(self):
        n=16;atoms=[(F(1,4),F(1,2)),(n*n,F(1,4)),(2*n*n,F(1,8))]
        a,m1,m2,_=z.split_moments(atoms,1)
        u=m1/(n*n);C=m2/n**4
        rate,mass,lower=z.fast_mass_bound(u,C,a,n,5)
        _,_,_,actual=z.split_moments(atoms,rate)
        self.assertLessEqual(mass,actual)
        self.assertLessEqual(lower,sum(w*x/(5+x) for x,w in atoms))
    def test_trial(self):
        # Exact quadratic candidate gain on a finite compressed spectrum.
        n=8;atoms=[(n*n,F(1,4)),(2*n*n,F(1,8))]
        a,m1,m2,_=z.split_moments(atoms,1)
        u=m1/n**2;C=m2/n**4;t=u/(2*C)
        gain,norm=z.trial_gain(u,C,a,n,1)
        self.assertLessEqual(gain,2*t*m1/n**2-t*t*(m2+m1)/n**4)
        self.assertGreaterEqual(norm,t*t*m1/n**4)
        self.assertGreater(gain,0)
    def test_invalid(self):
        with self.assertRaises(ValueError):z.motif_currents(0)
        with self.assertRaises(ValueError):z.block_constants(4,1,2)
        with self.assertRaises(ValueError):z.fast_mass_bound(2,1,1,4,1)

    def test_physical_time_integral_compressed_comparison(self):
        # Independent exact 2-by-2 matrix exponential formula for the full
        # positive generator. Spectral fixtures, not a bilayer simulation.
        from math import exp, sqrt, hypot, expm1
        a, w = 1.0, 0.5
        for n in (8, 32, 128, 1024):
            tau = n**(-1.5)
            for b in (2.0, float(n*n)):
                R = sqrt(w*b)
                gap = hypot(a-b, 2*R)
                hi = (a+b+gap)/2
                lo = (a*b-R*R)/hi
                g = R/gap*(exp(-tau*hi)-exp(-tau*lo))
                g0 = R*expm1(-tau*b)/b
                self.assertLessEqual(g*g, a*tau+1e-14)
                for zeta in (1.0, 10.0):
                    residual = abs(R+(b+zeta)*g)/sqrt(b+zeta)
                    filtered = exp(-tau*b)*R/sqrt(b+zeta)
                    bound = sqrt(zeta*a*tau)+a*tau*sqrt(a*(1+zeta*tau))
                    self.assertLessEqual(abs(residual-filtered), bound+1e-12)
                    self.assertLessEqual(sqrt(b+zeta)*abs(g-g0),
                                         a*tau*sqrt(a*(1+zeta*tau))+1e-12)
                    if n == 1024:
                        if b == 2.0:
                            self.assertGreater(residual, 0.25)
                        else:
                            self.assertLess(residual, 0.001)

    def test_local_additive_conservation_rigidity(self):
        from itertools import combinations
        bits=[(0,c,l) for c in (0,1) for l in (0,1)]
        shapes=set()
        for k in range(1,len(bits)+1):
            for s in combinations(bits,k):
                r,c,_=min(s)
                shapes.add(tuple(sorted((a-r,b-c,l) for a,b,l in s)))
        shapes=sorted(shapes)
        edges=[((0,0,l),v) for l in (0,1)
               for v in ((0,1,l),(1,0,l))]
        rung=((0,0,0),(0,0,1))
        self.assertEqual(z.local_derivative_rank(shapes,edges),len(shapes)-2)
        self.assertEqual(z.local_derivative_rank(shapes,edges+[rung]),len(shapes)-1)
        for s in shapes:
            # On a lone particle, every zero-wavevector horizontal swap
            # derivative vanishes, regardless of the local coefficient.
            p=z.local_swap_polynomial(s,edges[0])
            for site in edges[0]:
                self.assertEqual(sum(a for mon,a in p.items()
                                     if set(mon)<={site}),0)

    def test_canonical_chirality_cell(self):
        # Exact finite physical equilibrium, including the grouped rung term.
        for A in (1,2,1024):
            bare,c,mi,mr,t,fit=z.chirality_cell_oracle(A)
            self.assertGreater(bare,0)
            self.assertGreater(mi,0)
            self.assertGreater(mr,0)
            self.assertEqual(c+t*(mi+mr),0)
            self.assertEqual(fit,bare+2*t*c+t*t*(mi+mr))
            self.assertGreater(fit,0)
            if A==1:
                self.assertEqual(c,0)
                self.assertEqual(fit,bare)
            else:
                self.assertNotEqual(c,0)
                self.assertLess(fit,bare)

    def test_canonical_collective_jump_pairing(self):
        # Full interacting count-conditioned equilibrium; independent
        # generator and Dirichlet-chain calculations of the same cubic pairing.
        for A in (1,2,1024):
            v,m4,e,c,br,j4,ch,pairs,res=z.canonical_collective_oracle(A)
            self.assertGreater(v,0)
            self.assertGreaterEqual(m4,v*v)
            self.assertGreater(e,0)
            self.assertEqual(c,3*br-j4/4)
            self.assertEqual(ch,pairs)
            self.assertTrue(0<=ch<=1)
            self.assertEqual(res,c-e*m4/v)
            if A==1:
                self.assertEqual(res,0)
            else:
                self.assertNotEqual(res,0)

    def test_conditional_block_comparison(self):
        boundaries=(lambda r,c,l:0,lambda r,c,l:l,
                    lambda r,c,l:(r+c+l)%2)
        for A in (1,2,1024):
            for boundary in boundaries:
                for count in (0,1,4,7,8):
                    sites,states,pi,rates=z.finite_conditional_block(A,2,count,boundary)
                    self.assertEqual(sum(pi.values()),1)
                    self.assertTrue(all(c>=F(1,1+A**8) for c in rates.values()))
                    cert=z.finite_block_path_certificate(states,pi,rates)
                    self.assertLessEqual(cert,z.block_comparison_constant(A,2))
                    if count in (0,8):self.assertEqual(cert,0)
                    else:self.assertGreater(cert,0)

    def test_exact_conditional_interface_flux(self):
        for A in (1,2,1024):
            sites,states,pi,rates=z.finite_conditional_block(A,2,4,lambda r,c,l:l)
            left=sum(1<<i for i,(r,c,l) in enumerate(sites) if c==0)
            right=((1<<len(sites))-1)^left
            def coarse(x):return ((x&left).bit_count(),x&right)
            def W(x):
                return F((x&left).bit_count()-(x&right).bit_count())+F((x&5)==5,3)
            mass,drift,div,flux=z.coarse_interface_oracle(states,pi,rates,coarse,W)
            self.assertEqual(drift,div)
            self.assertEqual(sum(mass[s]*v for s,v in drift.items()),0)
            self.assertTrue(any(v!=0 for v in flux.values()))
            for (s,t),v in flux.items():self.assertEqual(v,-flux[t,s])
            # Test exact projected drift pairing against a nonlinear coarse observable.
            def h(s):return F(s[0]**2+s[1].bit_count()**3)
            jump=sum(pi[x]*c*(W(y)-W(x))*(h(coarse(y))-h(coarse(x)))
                     for (x,y),c in rates.items())/2
            self.assertEqual(jump,sum(mass[s]*drift[s]*h(s) for s in mass))

    def test_smoothed_residual_ordinary_norm(self):
        # Independent two-mode full-generator calculation for the new
        # ordinary residual norm estimate; not a bilayer spectral simulation.
        from math import sqrt,exp,hypot,e,log
        a,w,zeta=1.,.5,2.
        for n in (8,32,128,1024):
            tau=1/(n*log(n)**2)
            for b in (2.,float(n*n)):
                R=sqrt(w*b);gap=hypot(a-b,2*R)
                hi=(a+b+gap)/2;lo=(a*b-R*R)/hi
                g=R/gap*(exp(-tau*hi)-exp(-tau*lo))
                actual=abs(R+(b+zeta)*g)
                bound=sqrt(a/(2*e*tau))+a*tau*R+2*a*sqrt(a*tau/(2*e))+zeta*sqrt(a*tau)
                self.assertLessEqual(actual,bound+1e-12)
                self.assertLessEqual(g*g,a*tau+1e-14)

    def test_energy_controlled_coarse_lift(self):
        for A in (1,2,1024):
            full,coarse,direct,kernel=z.coarse_lift_oracle(A)
            self.assertEqual(direct,kernel)
            self.assertGreaterEqual(full,coarse)
            self.assertGreaterEqual(coarse,0)
            if A!=1:self.assertGreater(full,0)

    def test_block_seam_energy_amplification(self):
        from cmath import exp
        from math import pi
        for b in (4,16,64):
            n=100*(b+1)
            k=2*pi/n
            avg=sum(exp(1j*k*j) for j in range(b))/b
            left=abs(avg-exp(-1j*k))
            right=abs(avg-exp(1j*k*b))
            self.assertAlmostEqual(left,right,places=12)
            ratio=2*b/(b+1)**2*(left/abs(1-exp(1j*k)))**2
            self.assertGreater(ratio,.499*b)
            self.assertLess(ratio,.501*b)

    def test_scalar_physical_relaxation_certificate(self):
        # Independent 2-rate spectral calculation and direct compressed inverse.
        from math import sqrt,exp,log
        for n in (16,64,256,1024):
            tau=1/(n*log(n)**2)
            for lam in (3.,sqrt(n),float(n*n)):
                p=.5/lam
                # Z=(sqrt(1-p),sqrt(p)) in the eigenbasis L=diag(1,lam).
                def c(t):return (1-p)*exp(-t)+p*exp(-t*lam)
                def cp(t):return -(1-p)*exp(-t)-p*lam*exp(-t*lam)
                a=-cp(0)
                b=p+(1-p)*lam
                R=sqrt(p*(1-p))*(lam-1)
                g=sqrt(p*(1-p))*(exp(-tau*lam)-exp(-tau))
                for zeta in (.5,2.,8.):
                    r=R+(b+zeta)*g
                    full=r*r/(b+zeta)
                    lap=(1-p)/(1+zeta)+p/(lam+zeta)
                    slope=-cp(2*tau)
                    response=1/lap-zeta
                    formula=(slope-2*(1-c(tau))*cp(tau)
                             +(1-c(tau))**2*a+zeta*(1+c(2*tau)-c(tau)**2)
                             -1/lap)
                    self.assertAlmostEqual(full,formula,places=10)
                    self.assertGreaterEqual(full-(slope-response),-1e-12)
                    self.assertLessEqual(full-(slope-response),
                                         (2*a*a+zeta*a)*tau+a**3*tau**2+1e-12)
                    d=-cp(tau)+(1-c(tau))*a
                    Cz=1+sqrt((a+zeta)/zeta)
                    T=1.
                    bound=2*abs(g)+sqrt(T+zeta*T*T)*Cz*(
                          sqrt(full)+(d+zeta)*abs(g)/sqrt(zeta))
                    for t in (0.,.01,.1,1.):
                        err=sqrt((1-p)*(exp(-t)-exp(-d*t))**2+
                                 p*(exp(-lam*t)-exp(-d*t))**2)
                        self.assertLessEqual(err,bound+1e-12)
        # An autonomous limiting linear mode need not pass a short-window
        # slope test: intermediate diverging rates may retain energy mass.
        n=10**8;lam=sqrt(n);p=.5/lam;tau=1/(n*log(n)**2)
        slope=(1-p)*exp(-2*tau)+p*lam*exp(-2*tau*lam)
        response=1/((1-p)/2+p/(lam+1))-1
        self.assertGreater(slope-response,.49)
        self.assertLess(sqrt(p),.01)


    def test_dilute_transport_exact_bound(self):
        from fractions import Fraction as F
        for n,limit in ((8,F(1,10**6)),(1024,F(1,10**5)),
                        (4096,F(2,10**4)),(16384,F(2,100))):
            q,k,gap=z.dilute_transport_bounds(1024,n)
            self.assertGreater(q,0)
            self.assertGreater(k,0)
            self.assertLess(gap,limit)
        for n in (8,16,32):
            self.assertLess(z.dilute_transport_bounds(1024*n,n)[2],
                            z.dilute_transport_bounds(1024,n)[2])
        with self.assertRaises(ValueError):
            z.dilute_transport_bounds(1024,262144)

    def test_one_pair_physical_rates(self):
        from fractions import Fraction as F
        for A in (1,2,1024):
            count,maximum=z.one_pair_physical_oracle(A,8)
            self.assertEqual(count,64)
            m=64
            self.assertLessEqual(maximum,m*(m*F(A)**-8+8*F(A)**-4))
        for l in range(200):
            self.assertLessEqual(F(l**4,64),2**l)


    def test_many_defect_local_collision_algebra(self):
        from itertools import product,combinations
        from fractions import Fraction as F
        for A in (1,2,1024):
            nonzero=0
            for bits in product((0,1),repeat=8):
                J,P,psi,mask=z.local_collision_current(A,bits)
                x,y=bits[:2];d=sum(bits[5:])-sum(bits[2:5])
                expected=F(x-y,2)
                if x!=y:expected+=F(1,2)*(F(A)**(2*d)-1)/(F(A)**(2*d)+1)
                self.assertEqual(J,expected)
                if sum(bits)<=2:self.assertEqual(psi,0)
                if psi:nonzero+=1
                swapped=(y,x)+bits[2:]
                self.assertEqual(mask,z.local_collision_current(A,swapped)[3])
                self.assertEqual(mask,z.local_collision_current(A,tuple(1-v for v in bits))[3])
            self.assertEqual(nonzero==0,A==1)
        # Both row expressions are square-free polynomials of degree <=2;
        # their values on configurations of size <=2 determine all coefficients.
        sites=list(product(range(6),repeat=2))
        for k in (0,1,2):
            for occ in combinations(sites,k):
                p,v=z.binary_row_identity(6,set(occ))
                self.assertEqual(p,v)
        for occ in (set(sites),set(sites[::3]),set(sites[1::2])):
            p,v=z.binary_row_identity(6,occ)
            self.assertEqual(p,v)

    def test_direct_collision_full_inverse(self):
        for A in (1,2,1024):
            for r in (2,3):
                count,a,inverse=z.direct_collision_energy_oracle(A,r)
                self.assertGreater(count,0)
                self.assertGreater(a,0)
                self.assertGreaterEqual(inverse,0)
                self.assertLessEqual(inverse,a)


    def test_phase_excursion_rational_enclosure(self):
        from fractions import Fraction as F
        from math import ceil,log
        for A in (1024,2048):
            self.assertLess(z.canonical_transfer_upper(A),10**12)
            for n in (1024,4096,16384):
                b=ceil(log(n)**2)
                p=z.phase_excursion_bound(A,n,b)
                self.assertLess(p*(1+5*n**5),F(1,n**8))
        with self.assertRaises(ValueError):
            z.phase_excursion_bound(1024,16,4)

    def test_phase_path_physical_reflection(self):
        for A in (1,2,1024):
            p,hit,action,q,full,reflected,phase=z.phase_path_oracle(A)
            self.assertTrue(0<p<1)
            self.assertTrue(p<=hit<=1)
            self.assertGreaterEqual(action,0)
            self.assertTrue(0<q<1)
            self.assertGreaterEqual(reflected,full)
            self.assertEqual(reflected,(1-q)*phase+q)


    def test_neutral_replica_component_descent(self):
        from fractions import Fraction
        self.assertLess(z.replica_chain_weight_upper(),Fraction(1,4))
        for A in (1,2,1024):
            for holes in ((),((0,1),(1,1))):
                v,s,l,b,p,sv,e=z.neutral_replica_oracle(A,holes)
                self.assertGreater(v,0)
                self.assertEqual(v,s+l+b)
                self.assertTrue(0<=p<=1)
                self.assertLessEqual(s,4*sv)
                self.assertLessEqual(sv,2*e)


    def test_geometry_sensitive_neutral_descent(self):
        from fractions import Fraction as F
        self.assertEqual(z.union_cutwidth_oracle(),4096)
        self.assertEqual(z.exact_grid_cutwidth([(0,i) for i in range(12)])[0],1)
        for A in (1,2,1024):
            for holes in ((),((0,1),(1,1))):
                steps,lhs,path_energy,physical=z.neutral_component_path_oracle(A,holes)
                self.assertGreater(steps,0)
                self.assertGreater(lhs,0)
                self.assertLessEqual(path_energy,2*(1+A**8)*physical)
        # Exact exponent and entropy arithmetic in the asymptotic proof.
        self.assertEqual(F(7,8)*F(24,5),F(21,5))
        self.assertEqual(F(21,5)*F(49,100)-2,F(29,500))
        self.assertEqual(2-4*F(49,100),F(1,25))
        self.assertEqual(512**32*2**32,2**320)


    def test_collective_charge_polarization_and_balance(self):
        for A in (1,2,1024):
            for cutoff in (2,4):
                states,steps,var,J,physical,valid,forbidden,locked = (
                    z.collective_charge_oracle(A,cutoff))
                self.assertEqual(states,70)
                self.assertGreater(steps,0)
                self.assertGreater(var,0)
                self.assertGreater(J,0)
                self.assertGreater(physical,0)
                self.assertGreater(valid,0)
                self.assertGreater(forbidden,0)
                self.assertGreater(locked,0)
                self.assertLessEqual(J,4*A**6*(1+A**6)*physical)
                self.assertLessEqual(var,2*cutoff**4*A**(4*cutoff)*J)
        with self.assertRaises(ValueError):
            z.collective_charge_oracle(1024,0)


    def test_compensating_charge_relay(self):
        self.assertEqual(z.binary_relay_oracle(10),(1023,4))
        self.assertEqual(z.binary_slice_oracle(8),88)
        for A in (1,2,1024):
            for cells,expected in (((0,1,3),4),((0,1,3,2),6)):
                steps,bits,lhs,rhs=z.distant_charge_relay_oracle(A,cells)
                self.assertGreater(steps,0)
                self.assertEqual(bits,expected)
                self.assertGreater(lhs,0)
                self.assertGreater(rhs,0)
        with self.assertRaises(ValueError):
            z.binary_relay((1,1))


    def test_weighted_checkerboard_slice_and_support_transfer(self):
        from fractions import Fraction as F
        for weights in ((1,1), (1,2,4,8), (F(1,16),1,3,16,9)):
            checked,gap=z.weighted_slice_coupling_oracle(weights)
            self.assertGreater(checked,0)
            self.assertGreaterEqual(gap,1+(len(weights)-2)*min(weights)/(min(weights)+max(weights)))
        for A in (1,2,1024):
            groups,nonconstant,steps,maxbits,changes,edges=z.checkerboard_reservoir_oracle(A)
            self.assertGreater(groups,0)
            self.assertGreater(nonconstant,0)
            self.assertGreater(steps,0)
            self.assertLessEqual(maxbits,6)
            self.assertGreater(changes,0)
            self.assertGreater(edges,0)


    def test_physical_force_and_density_flow(self):
        for A in (1,2,1024):
            grads,steps,flows,bits,bonds,var,C2=z.physical_force_flow_oracle(A)
            self.assertGreater(grads,0)
            self.assertGreater(steps,0)
            self.assertGreater(flows,0)
            self.assertLessEqual(bits,6)
            self.assertEqual(bonds,12)
            self.assertGreater(var,0)
            self.assertGreater(C2,0)


    def test_sharp_finite_type_and_joint_exchange(self):
        from fractions import Fraction as F
        for weights in ((1,1,1,1,1), (1,2,1,4,2,8),
                        (F(1,16),1,4,16,F(1,4),F(1,16),16)):
            checked,intervals=z.finite_type_moving_particle_oracle(weights)
            self.assertGreater(checked,0)
            self.assertGreater(intervals,0)
        for A in (1,2,1024):
            states,checks,bridge,crosslayer,energy=z.joint_physical_exchange_oracle(A)
            self.assertEqual(states,70)
            self.assertGreater(checks,0)
            self.assertGreater(bridge,0)
            self.assertGreater(crosslayer,0)
            self.assertGreater(energy,0)
        with self.assertRaises(ValueError):
            z.finite_type_moving_particle_oracle((1,0))


    def test_corrected_current_closed_forms(self):
        for A in (1,2,1024):
            states,loops,rows=z.corrected_current_closed_form_oracle(A)
            self.assertEqual(states,28)
            self.assertEqual(loops,1848)
            for D,m,J,error,E in rows:
                self.assertGreater(D,0)
                self.assertGreaterEqual(m,0)
                self.assertGreaterEqual(error,0)
                self.assertGreaterEqual(J,0)
                self.assertGreaterEqual(E,0)
            self.assertGreaterEqual(rows[1][0],rows[0][0])
            if A>1:
                self.assertGreater(rows[1][0],rows[0][0])
                self.assertTrue(any(row[3]>0 for row in rows))


    def test_microscopic_cell_memory_separation(self):
        from fractions import Fraction as F
        for A in (1,2,1024):
            checks,moments=z.canonical_local_fourier_oracle(A)
            self.assertEqual(checks,20)
            self.assertEqual(len(moments),3)
            self.assertTrue(all(m>0 for m in moments))
        for n in (4,16,256):
            for mass in (F(0),F(1,8)):
                gap,limit,kappa,gamma=z.microscopic_memory_split_oracle(n,mass)
                self.assertGreater(gap,0)
                self.assertEqual(limit,mass/6)
                self.assertEqual(kappa,F(3,4))
                self.assertEqual(gamma,F(1,8))


    def test_fast_plateau_all_rate_calibration(self):
        for mass in (F(0),F(1,8),F(1,4)):
            last_error=None
            for n in (16,256,4096,65536):
                K,E,norm2,rho,checks=z.fast_plateau_rational_oracle(n,mass)
                self.assertEqual(K,F(5,8))
                self.assertGreater(norm2,0)
                self.assertEqual(len(checks),4)
                error=max(row[2] for row in checks)
                if last_error is not None:
                    self.assertLess(error,last_error)
                last_error=error
                for residual,deficit,bound in checks:
                    self.assertLessEqual(abs(residual-deficit),bound)
                    self.assertEqual(deficit==0,mass==0)
            self.assertLess(last_error,F(1,100))
        with self.assertRaises(ValueError):
            z.fast_plateau_rational_oracle(17)


    def test_block_count_projection_regression(self):
        for p in (F(1,16),F(1,3),F(1,2)):
            for N in (2,8,32,128):
                raw,corrected=z.block_count_projection_oracle(N,p)
                self.assertEqual(corrected,p*p*(1-p)**2/(2*(N-1)))
                self.assertEqual(raw-corrected,p**3*(1-p))
        with self.assertRaises(ValueError):
            z.block_count_projection_oracle(3,F(1,2))


    def test_calibrated_density_force(self):
        for A in (1,2,1024):
            states,checks,innovations,aM,C=z.calibrated_density_force_oracle(A)
            self.assertEqual(states,70)
            self.assertGreater(checks,0)
            self.assertEqual(innovations,64)
            self.assertGreater(aM,0)
            self.assertGreaterEqual(C,1)


    def test_winding_row_flow(self):
        for A in (1,2,1024):
            n,checks,winding,E0,E=z.winding_row_flow_oracle(A)
            self.assertEqual(n,70)
            self.assertGreater(checks,0)
            self.assertLess(winding,0)
            self.assertGreater(E0,0)
            self.assertGreater(E,0)


    def test_winding_detour(self):
        for A in (1,2,1024):
            n,costs=z.winding_detour_oracle(A)
            self.assertEqual(n,70)
            self.assertGreater(costs[0],0)
            self.assertGreater(costs[-1],0)
            self.assertLessEqual(costs[-1],costs[0])


    def test_rate_stencil_rigidity(self):
        s=load("stationary_stencil_obstruction")
        self.assertEqual(s.numeric_rank(1),(890,512,487))
        for A in (2,1024):
            self.assertEqual(s.numeric_rank(A),(1261,512,512))
        self.assertEqual(s.verify_translation_encoding(1024),10)


    def test_stationary_orbit_modulation(self):
        self.assertGreater(z.stationary_orbit_modulation_oracle(),0)
        with self.assertRaises(ValueError):
            z.stationary_orbit_decomposition({((0,0,0),):F(1)})

    def test_regional_count_transfer(self):
        for A in (1,2,1024):
            groups,patterns,c,ratio,upper=z.regional_count_transfer_oracle(A)
            self.assertEqual((groups,patterns),(64,16))
            self.assertGreater(c,0)
            self.assertGreaterEqual(ratio,1)
            self.assertLessEqual(ratio,upper)


    def test_bilayer_block_count_projection(self):
        for p in (F(1,16),F(1,3),F(1,2)):
            for N in (2,8,32,64):
                raw,corrected=z.bilayer_block_count_projection_oracle(N,p)
                self.assertEqual(corrected,4*p**3*(1-p)**2*(N*p-p+1)/(N*(N-1)))
                self.assertEqual(raw-corrected,2*p**5*(1-p))
        with self.assertRaises(ValueError):
            z.bilayer_block_count_projection_oracle(3,F(1,2))


    def test_collective_winding_row(self):
        for A in (1,2,1024):
            states,checks,base,cost=z.collective_winding_row_oracle(A)
            self.assertEqual(states,924)
            self.assertGreater(checks,0)
            self.assertGreater(cost,0)
            self.assertLessEqual(cost,base)


    def test_stationary_weak_saturation_accounting(self):
        # Rational Hilbert fixtures: saturation is consistent with a strict
        # difference between the microscopic and fast-plateau energies.
        kappa=F(5);D=F(1)
        for t in (F(0),F(1,4),F(1),F(2)):
            K=1+2*t
            norm2=1+t*t
            delta=K-D;r2=t*t;loss=K-norm2
            self.assertEqual(delta,r2+loss)
            self.assertLessEqual(delta*delta,(kappa-D)*r2)
            self.assertLessEqual(r2,delta)
            self.assertGreaterEqual(loss,0)
            self.assertLessEqual(loss,delta*(kappa-K)/(kappa-D))
            if t==0:
                self.assertEqual(K,D)
                self.assertEqual(loss,0)
                self.assertGreater(kappa,K)
    def test_forward_price_halving(self):
        # Rational values of exp(-t x / 2**depth) on two spectral atoms.
        for a,b in [(F(1,2),F(1,2)),(F(2,3),F(1,5))]:
            def c(k):
                return (a**k+2*b**k)/3
            total=0
            for j in range(5):
                m=2**j
                h=16//m
                u,v=c(2*h),c(h)**2
                self.assertGreaterEqual(u,v)
                total+=(u-v)*sum(u**(m-1-i)*v**i for i in range(m))
                self.assertEqual(total,c(32)-c(h)**(2*m))
            self.assertEqual(total==0,a==b)

    def test_physical_zero_wave_nonzero_drift(self):
        # Upper adjacent particles, lower separated holes, all at column 0.
        # Both quadratures vanish. Factor out 1-cos(pi/4) from real L.
        sites=[(l,r,c) for l in range(2) for r in range(8) for c in range(8)]
        bonds=[((l,r,c),(l,(r+dr)%8,(c+dc)%8)) for l,r,c in sites
               for dr,dc in ((1,0),(0,1))]
        x={s:int(s[0]==1) for s in sites}
        for s in [(0,0,0),(0,1,0),(1,0,0),(1,4,0)]:
            x[s]=1-x[s]
        self.assertEqual(sum(x.values()),64)
        self.assertTrue(all(sum(x[l,r,c] for l in range(2)
                                for r in range(8))==8 for c in range(8)))
        def disagreements(y):
            return sum(y[i]!=y[j] for i,j in bonds)
        for A in (1,1024):
            drift=0
            for i,j in bonds:
                if i[2]==j[2] or x[i]==x[j]:
                    continue
                self.assertIn(0,(i[2],j[2]))
                y=x.copy()
                y[i],y[j]=x[j],x[i]
                delta=disagreements(y)-disagreements(x)
                drift+=64*(x[i]-x[j])*(int(i[2]==0)-int(j[2]==0))/(1+F(A)**delta)
            self.assertEqual(drift,256*(F(1,1+A*A)-F(1,2)))
    def test_sparse_walsh_multiplicity(self):
        # All copies share some sites of this cross. Each nonconstant
        # character still has bounded translation multiplicity.
        from itertools import product
        n=3
        sites=list(product(range(n),repeat=2))
        cross=[i for i in sites if 0 in i]
        totals={}
        energy=0
        for a,b in sites:
            for mask in range(1,1<<len(cross)):
                key=frozenset(((x+a)%n,(y+b)%n)
                              for j,(x,y) in enumerate(cross) if mask>>j&1)
                totals.setdefault(key,[]).append((mask+2*a+b)%7-3)
                energy+=totals[key][-1]**2
        self.assertEqual(max(map(len,totals.values())),len(cross))
        self.assertLessEqual(sum(sum(v)**2 for v in totals.values()),
                             len(cross)*energy)
        self.assertEqual(sum(map(len,totals.values())),9*31)
    def test_heterogeneous_block_deletion(self):
        from itertools import product
        from math import prod
        weights=[(1,2,7,3),(3,1,4,9),(2,5,1,2),(7,3,2,1)]
        counts=[0,1,1,2]
        def coeff(drop,k):
            indices=[i for i in range(4) if i not in drop]
            return sum(prod(weights[i][a] for i,a in zip(indices,x))
                       for x in product(range(4),repeat=len(indices))
                       if sum(counts[a] for a in x)==k)
        for k in range(1,8):
            total=coeff([],k)
            ratios={}
            for a,b in product(range(4),repeat=2):
                u,v=counts[a],counts[b]
                left=weights[0][a]*coeff([0],k-u)
                right=weights[1][b]*coeff([1],k-v)
                if not left*right:
                    continue
                joint=weights[0][a]*weights[1][b]*coeff([0,1],k-u-v)
                ratio=F(joint*total,left*right)
                self.assertEqual(ratio,ratios.setdefault((u,v),ratio))
                self.assertEqual(ratio,F(total*coeff([0,1],k-u-v),
                                          coeff([0],k-u)*coeff([1],k-v)))
            if k==1:
                self.assertEqual(ratios[1,1],0)
            if k==7:
                self.assertEqual(ratios[1,1],0)

    def test_count_covariance_leading_term(self):
        from math import perm
        for k in range(1,50):
            def ratio(u,v):
                return F(perm(k,u+v),perm(k,u)*perm(k,v))
            self.assertEqual(ratio(1,1)-ratio(1,0)-ratio(0,1)+ratio(0,0),
                             -F(1,k))
            for u in range(min(4,k)+1):
                for v in range(min(4,k)+1):
                    self.assertLessEqual(abs(ratio(u,v)-1+F(u*v,k))*k*k,128)
        for n in range(3,16):
            for i in range(n):
                for j in range(i+1,n):
                    self.assertEqual(sum(h!=i and h!=j for h in range(n)),n-2)
    def test_patch_replica_gain(self):
        # Entries are exterior, coarse total, fine split and weight.
        rows=[(e,w,x,F(1+e+2*w+3*x+5*e*x))
              for e in range(2) for w in (2,3) for x in range(w+1)]
        mass=sum(r[-1] for r in rows)
        def score(index):
            _,w,x,_=rows[index]
            return x*x*(w-x)-w
        def kernel(full):
            means=[]
            pair=0
            for i,(e,w,x,p) in enumerate(rows):
                group=[j for j,(a,b,_,_) in enumerate(rows)
                       if b==w and (not full or e==a)]
                den=sum(rows[j][-1] for j in group)
                means.append(sum(rows[j][-1]*score(j) for j in group)/den)
                pair+=p*score(i)*means[-1]/mass
            return means,pair
        a,u=kernel(True)
        b,v=kernel(False)
        self.assertGreater(u,v)
        self.assertEqual(u-v,sum(p*(x-y)**2/mass
                                 for (*_,p),x,y in zip(rows,a,b)))

    def test_patch_hermite_attenuation(self):
        from math import comb, factorial
        def moment(n):
            return 0 if n%2 else factorial(n)//(2**(n//2)*factorial(n//2))
        for alpha in (F(0),F(1,7),F(4,5),F(1)):
            for i in range(7):
                for j in range(7):
                    raw=sum(comb(j,k)*alpha**(j-k)*(1-alpha**2)**(k//2)
                            *moment(i+j-k)*moment(k) for k in range(0,j+1,2))
                    hermite=sum(comb(i,k)*comb(j,k)*factorial(k)*alpha**k
                                *moment(i-k)*moment(j-k)
                                for k in range(min(i,j)+1))
                    self.assertEqual(raw,hermite)
