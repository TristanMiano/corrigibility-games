"""Exact checks for E15, notes 789 onward. Run via unittest discovery."""

from fractions import Fraction as F
import unittest


def value_gap(r, h_squared, discount, value):
    return (r+discount*value)**2-h_squared-value**2


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def add_color(p, a, b):
    return tuple(a*z for z in p)+(b,)


class Paths(unittest.TestCase):
    def setUp(self):
        self.delta = F(1, 2)
        self.a = F(3, 5)
        self.b = F(4, 5)
        self.r = F(3)
        self.h = F(24, 7)
        self.k = F(18, 7)

    def test_rotations_and_all_past_evaluations(self):
        a, b, r = self.a, self.b, self.r
        k, h, d = self.k, self.h, self.delta
        self.assertEqual(value_gap(r, h*h, d, k), 0)
        self.assertEqual(b*(r+d*k), h)
        self.assertGreater(k, 1+d*k)
        self.assertGreater(h, r)
        self.assertGreater(1/(1-d), a*k)
        path = [(F(1),)]
        for t in range(1, 18):
            p = add_color(path[-1], a, b)
            path.append(p)
            self.assertEqual(dot(p, p), 1)
            for i in range(t):
                # The rankings reverse on their two unit maxima.
                old = path[i]
                self.assertEqual(dot(old, p), a**(t-i))
                self.assertLess(dot(old, p), dot(old, old))
                self.assertLess(dot(p, old), dot(p, p))
                value = sum(d**(j-i-1)*r*dot(old, path[j])
                            for j in range(i+1, t+1))
                self.assertEqual(value+d**(t-i)*k*dot(old, p), k)
                # The supplier introducing i+1 is also still receiving
                # service even after the new names start competing.
                paid = sum(d**(j-i-1)*r*path[j][i+1]
                           for j in range(i+1, t+1))
                self.assertEqual(paid+d**(t-i)*k*p[i+1], h)
        self.assertEqual((r*path[1][0])**2, F("3.24"))
        self.assertEqual([z*z for z in path[2]],
                         [F(".1296"), F(".2304"), F(".64")])

    def test_three_consistent_forecasts(self):
        r, h2, d = F(5), F(33), self.delta
        self.assertEqual(value_gap(r, h2, d, F(2)), -1)
        for k, a in ((F(8, 3), F(8, 19)), (F(4), F(4, 7))):
            self.assertEqual(value_gap(r, h2, d, k), 0)
            self.assertEqual(a, k/(r+d*k))
            self.assertGreater(k, 1+d*k)
            self.assertEqual((r+d*k)**2*(1-a*a), h2)

    def test_approximation_cost_and_critical_bound(self):
        a, k, d = self.a, self.k, self.delta
        gamma = 1/(1-d)/k
        self.assertEqual(gamma, F(7, 9))
        self.assertLess(a, gamma)
        # A rational upper bracket on sqrt(2) in (14).
        bound = F(14143, 10000)
        self.assertGreater(bound**2, 2)
        self.assertEqual(k*(1-a*gamma), F(48, 35))
        self.assertEqual(k*k*(1-a*a)*(1-gamma*gamma), 2*F(32, 35)**2)
        self.assertGreater((d/a)*(48-32*bound)/35, F(".065"))
        r = F(5)
        km = d*r/(1-d*d)
        self.assertEqual(value_gap(r, r*r/(1-d*d), d, km), 0)
        self.assertEqual(km/(r+d*km), d)
        self.assertEqual(1-F(1, 6)/(km-1-d*km), F(3, 4))
