import unittest
from fractions import Fraction as F
from itertools import product


class PhysicalCubicTests(unittest.TestCase):
    def test_tail_and_signal(self):
        A = 1024
        tours = {0: 1, 2: 0}
        for p in range(4, 18, 2):
            tours[p] = sum(256*3**(k-1)*tours[p-k] for k in range(4, p+1, 2))
        tail = F(1024, A**2) + F(2**64, A**12)
        tail += sum(F(2*tours[k], A**(k-6)) for k in range(10, 18, 2))
        self.assertLess(tail, F(3, 1000))
        bad = F(2*128*1888, A**2) + F(1888**2, A**4)
        self.assertLess(bad, F(1, 2))
        extra = (128**2+bad)*4**4 + tail**2*64**4
        self.assertLess(2+extra/(8192*A**4), F(21, 10))
        p = 64*(F(24, A**2)+F(64, A**4))
        self.assertLess(p, F(16, 10000))
        bound = F(29, 100)*128**2*(6*F(39, 10)-16-512*F(16, 10000))
        bound -= F(150*64**3, 100000)+576+F(128**2*16*64, A**2)
        self.assertGreater(bound, 25000)

    def test_physical_dimer_moves(self):
        sites = set(product(range(8), repeat=2))
        nbr = {(x,y): {((x+i)%8,(y+j)%8) for i,j in
                       [(1,0),(-1,0),(0,1),(0,-1)]} for x,y in sites}
        dimers = [frozenset([i,j]) for i in sites for j in nbr[i] if i < j]
        self.assertEqual(len(dimers), 128)

        def perimeter(s):
            return sum(len(nbr[i]-s) for i in s)

        for d in dimers:
            self.assertEqual(perimeter(d), 6)
            for i in d:
                for j in nbr[i]-d:
                    self.assertEqual(perimeter((d-{i})|{j}), 8)
            for i in sites-d:
                self.assertGreaterEqual(perimeter(d|{i})-6, 2)
            self.assertLessEqual(sum(bool(d&e) for e in dimers), 8)
