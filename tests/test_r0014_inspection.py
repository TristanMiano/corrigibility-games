"""E15 paid changes, settlement and inspection checks for notes 884–900.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from itertools import product
import math
import unittest


def calendar(n, discount, p, r, b, k, stock, last=F(1)):
    service, value = F(0), F(0)
    sales = []
    for when in range(n):
        # Compare delivery with a hidden lie, then the net value of posting.
        cost = 2*discount*r*service+k
        price = 2*discount*p*b*service
        active = cost < stock and price > cost
        sales.append(active)
        capacity = last if when == 0 else F(1)
        value = 1+r*capacity+discount*value+active*(price-cost)/2
        service = capacity+discount*(1-p*active)*service
    return sales, value, service


class Inspection(unittest.TestCase):
    def test_calendar(self):
        for n in range(3, 11):
            args = n, F(1, 2), F(1, 2), F(1, 4), 1, F(3, 10), F(13, 20)
            inactive, base, _ = calendar(*args)
            active, current, service = calendar(*args, last=F(2, 3))
            self.assertFalse(any(inactive))
            self.assertEqual(active, [False]*2+[True]*(n-2))
            self.assertEqual(service, F(4, 3))
            gain = (1-F(1, 2)**(n-2))/30-F(1, 2)**(n-1)/12
            self.assertEqual(current-base, gain)
            if n == 4:
                self.assertEqual(gain, F(7, 480))

    def test_periods(self):
        p, d = F(3, 4), F(1, 2)
        r, b = F(1, 2), F(1)
        for m in range(2, 14):
            upper = (1-d**m)/(1-d)
            h = upper/(1-(1-p)*d**m)
            trigger = ((h-1)/d+upper)/2
            price = 2*d*(p*b-r)*trigger
            tests, _, _ = calendar(8*m+1, d, p, r, b, price, F(5))
            self.assertEqual([i for i, test in enumerate(tests) if test],
                             list(range(m, 8*m+1, m)))

    def test_discretionary_and_strict(self):
        d, r, b = F(4, 5), F(1, 2), F(2)
        D, c = F(6), F(3, 5)
        a = c/D
        for k in (F(1), F(1, 4)):
            def gains(switch):
                service = 1/(1-d+d*switch)
                cost = 2*d*r*service+k
                value = 2*d*b*service
                audit = cost/D
                self.assertEqual((1-(1-a))*D-c, 0)
                self.assertEqual(audit*D, cost)
                return (value-audit*c-cost,
                        (1-a)*value-cost,
                        value-F(math.ceil(101*audit), 101)*c-cost)

            honest, _, strict = gains(F(1))
            same_rate, imperfect, _ = gains(1-a)
            self.assertGreater(same_rate*(1-a), imperfect)
            self.assertEqual(honest > imperfect, k < 1)
            self.assertEqual(strict > imperfect, k < 1)
            if k == 1:
                self.assertEqual((honest, imperfect), (F(61, 50), F(29, 23)))
                self.assertEqual((imperfect-honest)/(2*(1-d)), F(47, 460))
                middle, _, rounded = gains(F(1, 2))
                self.assertEqual(middle/2, F(83, 60))
                self.assertGreater((rounded/2-imperfect)/(2*(1-d)), F(1, 5))

    def test_access_with_a_bypass(self):
        d, c, f = F(4, 5), F(58, 25), F(11, 10)
        for x, price in product((F(i, 5) for i in range(6)), (1, 2, 4, 10)):
            y = max(x, min(1, (c/(f+price)-(1-d))/d))
            service = 1/(1-d+d*y)
            premium = service*c-f
            if y > x and y < 1:
                self.assertEqual(premium, price)
            # Recalculate total per opposed visitor by actual use.
            earned = x*premium+(1-x)*max(0, premium-price)
            self.assertEqual(y*premium-(y-x)*price, earned)

    def test_real_priorities_and_visitor_closure(self):
        d, r, b, a = F(1, 2), F(1, 2), F(1), F(1, 10)
        values = []
        for reorder, expected in ((False, F(121, 200)), (True, F(473, 600))):
            signs = list(product((-1, 1), repeat=2))
            switches = [both[0] < 0 if not reorder else max(both) < 0 for both in signs]
            protection = [s == (1, -1) or (reorder and s == (-1, 1)) for s in signs]
            service = 1/(1-d*(1-F(sum(switches), 2)))
            lost = 2*d*r*service+F(1, 20)
            price = 2*d*b*service
            gain = price-(1+a)*lost
            self.assertEqual(price-gain, expected)
            self.assertEqual(price-gain > F(7, 10), reorder)
            total = (gain*sum(switches)+price*sum(protection)-F(7, 10)*reorder)/4
            values.append(total)
        self.assertGreater(values[1], values[0])
        self.assertLess(gain/4, values[0])

    def test_two_preparations(self):
        for e, setup, k, selected in (
                (F(1), F(9), F(1, 2), "MM"),
                (F(13, 5), F(9), F(1, 2), "MM"),
                (F(2), F(103, 10), F(3, 4), "BM")):
            for i, j in enumerate((-1, 1)):
                t = k*(1-j)/4
                q = 1+j*F(1, 2)
                late = F(1, 10)
                options = {
                    "W": j*F(1, 2)+max(0, F(1, 2)+t-late),
                    "B": F(12, 5)-e+max(0, t-late),
                    "M": F(12, 5)-e-setup+max(0, t+10+q*q/2-late),
                }
                self.assertEqual(max(options, key=options.get), selected[i])
                self.assertEqual(options["M"]-options["W"], F(501, 40)-e-setup)
                if e == F(13, 5):
                    self.assertGreater(options["W"], options["B"])
                if e == 1:
                    self.assertLess(options["W"], options["B"])

    def test_joint_restraint_and_material(self):
        for alpha, beta, q in product((F(1, 4), F(1)), (F(1, 5), F(2)), (F(1, 2), F(3, 2))):
            l = F(12, 5)
            cost = alpha*beta/(alpha+beta)
            y = min(F(2), (q+l*cost)/(1+cost))
            h = beta*(l-y)/(alpha+beta)
            z = l-y-h
            self.assertEqual(alpha*h*h+beta*z*z, cost*(l-y)**2)
            for step in range(-20, 21):
                x = F(step, 10)
                best = q*y-(y**2+cost*(l-y)**2)/2
                self.assertGreaterEqual(best, q*x-(x**2+cost*(l-x)**2)/2)
