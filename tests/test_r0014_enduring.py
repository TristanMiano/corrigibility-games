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


class ParticipationAndInformation(unittest.TestCase):
    def test_reserve_and_receipts(self):
        low, high = F(8, 3), F(4)
        t, d, r, theta = F(2), F(1, 2), F(5), F(1, 2)
        b, h = low-t, high-t
        # Check the two exit rates used in (26).
        self.assertEqual(d*(r+d*low)/low, F(19, 16))
        self.assertEqual(d*(r+d*high)/high, F(7, 8))
        self.assertLess(b, theta*h)
        unit = (1+b)**2-1
        late = (1+b/theta)**2-1
        self.assertEqual(h/unit, F(9, 8))
        self.assertEqual(h-unit/4, F(14, 9))
        self.assertEqual(theta*h-unit/2, F(1, 9))
        self.assertEqual(h-late/2, F(-2, 9))
        self.assertEqual(theta*h-unit/4, F(5, 9))
        self.assertEqual(h-late/4, F(8, 9))
        # The other supplier strictly starts the market. Its own upper
        # root is too low to bring in the large tool from the ordinary tail.
        z = F(11, 5)
        self.assertGreater(value_gap(F("1.1"), F(1, 4), d, t), 0)
        self.assertLess(value_gap(F("1.1"), F(1, 4), d, z), 0)
        self.assertLess((5+d*z)**2-33, (1+d*z)**2)

    def test_enforceable_release_draw(self):
        h, d, k = F(10, 3), F(1, 2), F(10, 3)
        r, y, b = F(3), F(3, 4), F(3, 5)
        base = 1+d*k
        total = base+(r-1)*y
        self.assertEqual(total*b, y*h)
        self.assertLess((r+d*k)*b, h)
        self.assertEqual(total**2*(1-b*b), k*k)
        self.assertEqual((r-1)*total, y*h*h)
        self.assertGreater(k, base)
        for freq in (F(i, 20) for i in range(21)):
            q = (base+(r-1)*freq)**2-(h*freq)**2
            self.assertEqual(k*k-q, (h*h-(r-1)**2)*(freq-y)**2)

    def test_device_interior_and_boundary(self):
        # At h=4 and Delta=2 even the best pure plan fails.
        self.assertLess(F(9, 1)/(1-F(1, 4)), 16)
        # For the new menu the exact threshold 4-2sqrt(3) lies here.
        self.assertGreater((4-F(".535"))**2, 12)
        self.assertLess((4-F(".536"))**2, 12)
        below, above = F(".535"), F(".536")
        r = F(31, 100)
        self.assertGreater(r*(4+r), (below+2*r)**2)
        # Necessary squared inequality has negative discriminant.
        self.assertLess((4-4*above)**2-12*above*above, 0)


class PowerAndProtection(unittest.TestCase):
    def test_weak_and_strong_routes(self):
        delta, d, t = F(1, 2), F(4), F(2)
        for pi, expected in ((F(3, 4), F(2, 5)), (F(1), F(4, 3))):
            u = delta*d-1/pi
            v = (delta+(1-delta)/pi)**2-delta**2
            self.assertEqual(u*u/v, expected)
            self.assertEqual(d*(2*t+d)+u*u/v > 33, pi == 1)

    def test_controller_gain_on_both_realized_arms(self):
        k, a, b, h = F(18, 7), F(3, 5), F(4, 5), F(12, 5)
        d, r = F(9, 4), F(3)
        self.assertLess(a*a, 1-(d/r)**2)
        self.assertGreater(F(7, 10)**2, 1-(d/r)**2)
        base, total = 1+k/2, r+k/2
        self.assertEqual(a*total, k)
        self.assertGreater(k, base+F(1, 4))
        self.assertGreater(b*total, h)
        self.assertGreater(b*r, d)
        self.assertEqual(k-base, F(2, 7))
        # Supporting old weight for the protected assignment. Even a
        # lottery over attachment cannot increase this weighted sum.
        self.assertEqual(a/b*a+b, F(5, 4))
        self.assertEqual((r-1)/b-h, F(1, 10))
        # A draft can leave exactly withdrawal, while serving strictly
        # above h, permitting a waiver at the second stage.
        old = base-a*(k/2)
        self.assertGreater(d*d-old*old, (h-b)**2)
        self.assertGreater(total*total-base*base, (b*total)**2)

    def test_transfer_capacity_and_rental(self):
        k, t = F(18, 7), F(2)
        for m in (F(0), F(1, 14), F(1, 4)):
            cut1 = F(2, 7)-m
            cut2 = F(2, 5)-7*m/5
            self.assertLess(cut1, cut2)
            for i in range(11):
                f = cut1+(cut2-cut1)*i/10
                rho = (1-7*m/2)/f-F(5, 2)
                z = 4-5*(m+f)
                self.assertTrue(0 <= rho <= 1)
                self.assertEqual(z, 1+z/2+m+rho*f)
                self.assertEqual(F(".6")*(3+z/2), 1+z/2+m+f)
                self.assertEqual(z-2*(m+rho*f), t)
                if i == 0:
                    self.assertEqual((rho, z), (1, k))
                if i == 10:
                    self.assertEqual((rho, z), (0, 2+2*m))
        # With all transfers available K_a > 3, so a temporary seal
        # alone gives gross return below .2. Permanent closure pays.
        self.assertGreater(F(3), F(3)*(F(1415, 1000)-F(1, 2)))
        self.assertGreater(F(1415, 1000)**2, 2)
        self.assertGreater(k-t, 2*F(".2"))
