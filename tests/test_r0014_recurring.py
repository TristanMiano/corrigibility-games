"""Recurring-interest checks for E15, 827–838. Run with unittest discovery."""

from fractions import Fraction as F
from math import asin, atan2, cos, hypot, pi, sin, sqrt
import unittest


def future_offer(c, h, base, total):
    """(121)–(122) using a unit upward transverse direction."""
    s = sqrt(1-c*c)
    cap = (s*sqrt(total**2-base**2) if c <= base/total
           else total-c*base)
    if h > cap:
        return base, 0.0, False
    if h <= c*(total-base):
        return total, 0.0, True
    pay = h+c*base
    tangent = sqrt(max(0., total**2-pay**2))
    return c*pay+s*tangent, s*pay-c*tangent, True


class RecurringInterest(unittest.TestCase):
    def test_all_branches_with_continuing_interests(self):
        base, total = 2., 4.
        for cost in (1., 2., 2.5, 3., 4.):
            for j in range(-100, 101):
                c, s = j/100, sqrt(1-(j/100)**2)
                x, y, release = future_offer(c, cost, base, total)
                self.assertGreaterEqual(x+1e-12, base)
                self.assertAlmostEqual(hypot(x, y), total if release else base)
                if release:
                    self.assertGreaterEqual(x*c+y*s+1e-12, cost+base*c)
                    if y > 1e-10:
                        self.assertAlmostEqual(x*c+y*s, cost+base*c)
                # Alternate candidate terms meeting both reservations.
                # Every such term is bounded by the exact old optimum.
                for k in range(21):
                    angle = (pi/3)*k/20
                    if total*(c*cos(angle)+s*sin(angle)) >= cost+base*c:
                        self.assertLessEqual(total*cos(angle), x+1e-12)

    def test_rates_at_the_symmetric_forecast(self):
        # A fixed point iteration on equal-mass circle sectors.
        count = 4000
        overlaps = [cos(pi*(i+.5)/count) for i in range(count)]
        b = 2.
        for _ in range(35):
            outcomes = [future_offer(c, 1., b, b+2) for c in overlaps]
            k = sum(x for x, _, _ in outcomes)/count
            b = 1+k/2
        self.assertTrue(2 < b < 4)
        self.assertGreater(k, 2)
        holds = sum(not a for _, _, a in outcomes)/count
        unchanged = sum(a and y == 0 for _, y, a in outcomes)/count
        self.assertAlmostEqual(unchanged, 1/3, delta=1/count)
        self.assertAlmostEqual(holds, asin(1/sqrt(4*b+4))/pi, delta=1/count)
        self.assertGreater(1-holds-unchanged, .5)
        self.assertGreater(k, sum(future_offer(c, 1., 1., 3.)[0]
                                  for c in overlaps)*2/count)

    def test_selective_veto_growth(self):
        base, total = 2., 4.
        d = sqrt(total**2-base**2)
        # Integrate within the active band, with exact band probability.
        def band(width):
            h = d*sqrt(1-width*width)
            limit = asin(width)
            n = 3000
            gain = shift = 0.
            for j in range(n):
                c = sin(limit*(2*(j+.5)/n-1))
                x, y, released = future_offer(c, h, base, total)
                self.assertTrue(released)
                gain += (x-base)*2*limit/(n*pi)
                shift += y*limit/(n*pi)
            return gain, shift

        for width in (.001, .002):
            gain, shift = band(width)
            z = hypot(base+gain/2, shift)
            self.assertGreater(z, base+gain)
            self.assertAlmostEqual((z-base)/width**2, d*d/(2*pi*pi*base),
                                   delta=.004)
            self.assertAlmostEqual(atan2(shift, base+gain/2)/width,
                                   d/(pi*base), delta=.001)
            # Upstream price difference with a guaranteed initial delivery.
            m0, m1 = 3+(base+gain)/2, 3+z/2
            c0, c1 = [sqrt(m*m-3.2**2) for m in (m0, m1)]
            self.assertGreater(c0, m0-2)
            self.assertGreater(c1-c0, m1-m0)
            self.assertLess(m1/c1, m0/c0)


class PrivateTransfers(unittest.TestCase):
    def test_transfer_channel_changes_the_decision(self):
        # Narrow full-shipment band at both sides of (152).
        for radius, effect in ((F(5, 2), -F(7, 16)), (F(3), F(1, 4))):
            b = F(2)
            z = radius/(2*b)
            self.assertEqual(radius*z-b, effect)
            h = radius**2/(2*b)-2*b*F(".01")**2
            self.assertGreater(h, 2*(radius-b))
            self.assertEqual(2*radius*z-2*b*z*z-h, F(".0004"))
        # Exact fully closed values versus a nontrivial paid filter.
        # Integral in (158) for C=sqrt(2), strictly better than either.
        c, mu = sqrt(2), 2/pi
        val = (1+c)*mu
        n = 10000
        for i in range(n):
            z = cos((i+.5)*pi/(2*n))
            if 2*z < c-1:
                val += (1-z)*(c-1-2*z)/n
        self.assertGreater(val, c)
        self.assertGreater(val, (1+c)*mu)

    def test_three_dimensional_renewal(self):
        # Uniform overlap on [-1,1]. Exact antiderivative for m(F),
        # its derivative a(F), and b(F)=m(F)-F*a(F).
        mu, discount = F(2, 3), F(1, 2)
        k = mu  # A=1 and all service agreements without input
        t = 1/(1-discount)
        value = k/(1-discount*mu)
        self.assertEqual((1+t)*value-2*k*t, t*discount*(2*mu-1)*value)
        for scale in (F(1), F(4, 3), F(19, 12), F(2), F(9)):
            m = ((scale+1)**3-(scale-1)**3)/(6*scale)
            self.assertEqual(m, scale+1/(3*scale))
            a = 1-1/(3*scale**2)
            b = 2/(3*scale)
            self.assertEqual(m, scale*a+b)
            self.assertEqual(m > (scale+1)*mu, scale > 1)

    def test_slow_rotation_sums(self):
        # Exact scalar recursions evaluated in floating point, without
        # simulating a sphere. Track sum of all paired mean projections.
        m = 1.
        column = square = 0.
        n = 100000
        for i in range(n):
            a = 1-1/(3*m*m)
            m += 1/(3*m)
            # Sum_{j=1}^i E[p_j . p_{i+1}] after propagation.
            column *= a
            square += 1+2*column
            column += 1
        self.assertAlmostEqual(m*m/n, 2/3, delta=.0001)
        self.assertAlmostEqual(2*n*(1-a), 1, delta=.0001)
        self.assertAlmostEqual(square/(n*n), 2/3, delta=.0001)
