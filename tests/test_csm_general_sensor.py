from fractions import Fraction as F
from pathlib import Path
from itertools import product
import importlib.util
import math,cmath
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("general_sensor");p=load("sensor_phase");e=load("evidence_weighted");m=load("multimode_calibration")

class GeneralSensorTests(unittest.TestCase):
    def test_general_phase_envelopes(self):
        for t in (.01,.1,1/3,.5,.8,1):
            v=t-t*t/9
            for j in range(-50,51):
                u=j/100;z=1-t+t*math.cos(u)+1j*t/3*math.sin(u)
                L=math.log(abs(z));theta=cmath.phase(z)-t*u/3
                self.assertLessEqual(abs(L+v*u*u/2),v*u**4/2+1e-14)
                self.assertLessEqual(L,-v*u*u/3+1e-14)
                self.assertLessEqual(abs(theta),abs(u)**3/6+1e-14)
                self.assertLessEqual(abs(z),math.exp(-v*math.sin(u)**2/2)+1e-14)
    def test_alias_orbit(self):
        # Floating diagnostic; the analytic bound uses strip Fourier coefficients.
        for M in (32,48,96,192):
            for j in range(81):
                A=.5+(M/3-.5)*j/80
                for shift in (0.,.291,math.pi/2):
                    avg=sum(math.sin(A*math.cos(2*math.pi*i/M+shift))**2 for i in range(M))/M
                    self.assertGreaterEqual(avg,1/(2*math.pi**2))
                    self.assertGreaterEqual(17*avg/18,1/22)
    def test_joint_noise_covariance(self):
        # Two real orthogonal coordinates, exact weights before normalization.
        a=[1,1,-1,-1];b=[1,-1,1,-1];sig=[1,-1,1,-1]
        for t in (F(1,3),F(1,2),F(1)):
            laws=[{-1:t*F(3-x,6),0:1-t,1:t*F(3+x,6)} for x in sig]
            mom=[F(0)]*3
            for z in product((-1,0,1),repeat=4):
                prob=math.prod(law[x] for law,x in zip(laws,z))
                noise=[F(x)-t*y/3 for x,y in zip(z,sig)]
                A=sum(x*y for x,y in zip(a,noise))/2;B=sum(x*y for x,y in zip(b,noise))/2
                for i,x in enumerate((A*A,A*B,B*B)):mom[i]+=prob*x
            self.assertEqual(mom,[t-t*t/9,0,t-t*t/9])
    def test_scalar_reduction(self):
        N=384;S=F(201,100);t=F(1,2)
        old=p.cdf_budget(N,1,S,e.sqrt_bounds)
        new=s.scalar_parts(N,1,t,S,e.sqrt_bounds,p.exp_upper,p.log_upper)
        self.assertEqual(new[0],old[0]);self.assertLess(new[2],old[2]/6)
        self.assertLess(sum(new),sum(old))
        for t in (F(1,3),F(3,4),F(1)):
            D=s.scalar_cdf(100000,1,t,F(2),e.sqrt_bounds,p,e.scalar_sensor_bound)
            self.assertLess(D,e.scalar_sensor_bound(100000,1,t)/2)
    def test_radial_integrals(self):
        for dim in (1,2,3):
            a=F(2,5)
            for j in range(5):
                true=(1/(4*math.pi*float(a)))**(dim/2)*math.prod((dim/2+l)/float(a) for l in range(j))
                self.assertGreaterEqual(float(s.radial_moment(dim,j,a,e.sqrt_bounds))+1e-14,true)
    def test_joint_finite_reference(self):
        modes=[(1,'c'),(1,'s')]
        for t in (F(1,2),F(3,4),F(1)):
            parts=s.joint_parts(10**8,modes,[1,1],t,F(2),F(1,100),F(8),e.sqrt_bounds,p,e.scalar_sensor_bound)
            self.assertTrue(all(x>=0 for x in parts));self.assertLess(sum(parts),F(1,2))
        self.assertEqual(s.joint_bound(384,modes,[0,0],F(1,2),2,F(1,10),8,e.sqrt_bounds,p,e.scalar_sensor_bound,e.general_sensor_bound),0)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.scalar_parts(384,1,0,2,e.sqrt_bounds,p.exp_upper,p.log_upper)
        with self.assertRaises(ValueError):s.joint_parts(384,[(1,'c')]*2,[1,1],F(1,2),2,F(1,10),8,e.sqrt_bounds,p,e.scalar_sensor_bound)
