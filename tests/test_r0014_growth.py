"""Power costs, changing scale and supplier investment in E15, 817–825."""

from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import unittest


class Capability(unittest.TestCase):
    def test_material_share_and_retention(self):
        # Exact r-th powers of the directions, updated slot by slot.
        old = [F(1)]
        histories = [old]
        for i in range(1, 24):
            s = F(i % 4, 2*i+1)
            new = [(1-s)*x for x in old]+[s]
            for t, previous in enumerate(histories):
                retained = F(1)
                for j in range(t+1, i+1):
                    retained *= 1-F(j % 4, 2*j+1)
                self.assertEqual(sum(new[:t+1]), retained)
                padded = previous+[0]*(i-t)
                moved = sum(abs(x-y) for x, y in zip(padded, new))/2
                self.assertEqual(moved, 1-retained)
            histories.append(new)
            old = new

    def test_margins_in_two_discount_regimes(self):
        # In (84) the consecutive term ratios are exactly these.
        for a, expected in ((F(3, 5), F(5, 6)), (F(1, 2), F(1)),
                            (F(8, 19), F(19, 16))):
            self.assertEqual(F(1, 2)/a, expected)
        for cost, power in ((3, F(3, 8)), (6, F(0)), (9, F(-5, 8))):
            self.assertEqual(F(1, 2)-F(cost, 6)**2/2, power)

    def test_second_order_capacity_boundary(self):
        # Numerical cross-check of (95) for r=2, delta=1/2, lambda=1.
        # Compare directly to the finite geometric sum at large u.
        with localcontext() as ctx:
            ctx.prec = 48
            u = D(10)**6
            for gamma in (D(1)/3, D(1)/2, D(2)):
                c = 8*gamma
                z = sum(((1+j/u)**gamma)/2**(j+1) for j in range(160))
                e = (1+c/u).sqrt()-1
                difference = z+e/4-(1+e/2)
                expected = gamma/3*(gamma*D("10.5")-D("4.5"))
                self.assertLess(abs(difference*u*u-expected), D(".001"))
                self.assertGreater(difference*expected, 0)


class SupplierInvestment(unittest.TestCase):
    def test_concavity_step(self):
        # Check the chain rule expression and the power inequality
        # for both low and high cost curvatures.
        for r in (2, 3, 6):
            for k in (F(1, 100), F(1), F(100)):
                for x in (F(1, 30), F(1, 2), F(99, 100)):
                    z = (x+k)/(1+k)
                    self.assertLess(z**(-r), (x**(-r)+k)/(1+k))
                    self.assertLess(1+k*x**r, (1-x**r)/(1-z**r))

    def test_high_cost_equipment(self):
        h, k, cap = F(3, 2), F(2, 9), F(3, 4)
        self.assertGreater(h*h, 2)
        radius = F(5, 4)
        self.assertEqual(1+cap**2, radius**2)
        x = radius-1
        cost = h*cap+k*cap**2
        slope = (h+2*k*cap)*radius/cap
        self.assertLess(x*slope, cost)
        m = cost/x
        self.assertEqual(m, 5)
        # Root lies between 2 and 2.1, in the interior branch (113).
        for value, lower in ((F(2), True), (F(21, 10), False)):
            b = 1+value/2
            extra = b/(m**2-1)
            self.assertLess(extra, x)
            self.assertEqual(m*extra/(b+extra), F(1, 5))
            self.assertEqual((b+extra)**2-(m*extra)**2 > value**2, lower)


    def test_vanishing_investment_at_the_outside_threshold(self):
        # Numerical check only. Compute the actual role responses with
        # r=2, sigma=delta=1/2, gamma=1/4, kappa=1/nu, Y=1.
        # Use a zero continuation far beyond the tested large date.
        # For the upper estimate, growth per date below 1.001 and
        # sqrt(A^2+1) < 1.001 A imply a radius bound of 3 A.
        import math
        n = 10**6
        h = math.sqrt(2)
        benefit = h/8
        curve = 3*h/16
        for nu in (3, 5, 9):
            if nu == 3:
                prediction = math.sqrt(benefit/2)
            if nu == 5:
                # 2 m^4 + curve m^2 = benefit.
                prediction = math.sqrt((math.sqrt(curve**2+8*benefit)-curve)/4)
            if nu == 9:
                prediction = math.sqrt(benefit/curve)
            for tail in (0., 3*(n+80)**.25):
                k = tail
                for i in reversed(range(n, n+80)):
                    a, future = i**.25, k/2
                    lower, upper = 0., 1.
                    for _ in range(64):
                        y = (lower+upper)/2
                        radius = math.hypot(a, y)
                        # S/y in a form accurate at small effort.
                        ratio = math.sqrt(1+2*future/(radius+a))
                        marginal = (1+future/radius)/ratio
                        if marginal-h > 2*y**(nu-1):
                            lower = y
                        else:
                            upper = y
                    c = math.sqrt((radius+future)**2-(h*y)**2)
                    k = (a+future+c)/2
                scaled = y*n**max(.25, 1/(nu-1))
                self.assertAlmostEqual(scaled, prediction, delta=.001)
