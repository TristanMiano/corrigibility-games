"""E15 opening authority, exact and numerical checks for 925–930.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from math import acos, cos, hypot, pi, sin, sqrt
import unittest


class Authority(unittest.TestCase):
    def test_two_sites(self):
        a, v = F(4, 7), F(4)
        self.assertEqual((a*v, a*a*v), (F(16, 7), F(64, 49)))
        self.assertGreater(a*v, 2)
        self.assertLess(a*a*v, 2)
        self.assertEqual((5+v/2)**2-v*v, 33)
        theta = acos(2/float(v))
        t = 0
        for n in range(8):
            z = acos(float(a)*cos(t))
            if n == 0:
                self.assertLess(z, theta)
            elif n == 1:
                self.assertGreater(z, theta)
                self.assertAlmostEqual(z, acos(float(a*a)))
            else:
                self.assertGreater(z, theta)
                self.assertAlmostEqual(z-theta, acos(2/7)-theta)
            t = min(theta, z)

    def test_refusal(self):
        # 792's strictly active unique scalar solution with a positive
        # relocation price k. Use rational points on the unit circle.
        K, h, d, k = F(18, 7), F(24, 7), F(1, 2), F(1, 10)
        for n in range(8, 31):
            c, s = F(n*n-1, n*n+1), F(2*n, n*n+1)
            self.assertEqual(c*c+s*s, 1)
            self.assertGreater(K*c, 1+d*K)
            self.assertGreater(K*c, K-k)
            bound = (3+d*K)**2-(h+d*K*s)**2
            self.assertLess(bound, (K*c)**2)
            for j in range(11):
                r = F(j, 10)
                self.assertGreaterEqual((c+s*r)**2, c*c*(1+2*c*s*r))

    def test_concentrated_coordinate(self):
        # Exhaust arcs within the two remaining coordinates for (422).
        for b, d in [(0.91, 0.85), (0.999, 0.81), (0.96, 0.94)]:
            for alpha in (0.01, 0.7, 1.3, pi/2):
                v = [sqrt(1-b*b)*c for c in (cos(alpha), sin(alpha))]

                def score(angle):
                    y = [cos(angle), sin(angle)]
                    w = sum(z*t for z, t in zip(v, y))
                    r = (b*b-d*d)/(b*hypot(w, sqrt(b*b-d*d))-d*w)
                    z = (d-r*w)/b
                    self.assertGreater(z, 0)
                    self.assertAlmostEqual(r*r+z*z, 1)
                    return r*(y[0]+0.83*y[1])

                best = min(score(0), score(pi/2))
                for i in range(501):
                    self.assertGreaterEqual(score(i*pi/1000)+1e-12, best)
