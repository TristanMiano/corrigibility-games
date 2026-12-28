"""E15 standing service and renewal tests for 913–924.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from itertools import product
import unittest


def sale(d, r, k):
    """Evaluate the optimum additional payment less service loss."""
    if r <= 1:
        return F(0)
    n = 1
    while r**n <= k:
        n += 1
    amount = (d*r*r)**n/(1-d*r*r)-k*(d*r)**n/(1-d*r)
    linear = k*((d*r)**n/(1-d*r)-k*d**n/(1-d))
    # Payment less linear loss is twice the surplus after squared loss.
    return (amount-linear)/2


class Service(unittest.TestCase):
    def test_full_sale(self):
        d, r = F(1, 4), F(3, 2)
        self.assertEqual(sale(d, r, 1), F(22, 105))
        for k in (1, 2, 3, 5, F(9, 4)):
            x = sale(d, r, k)
            for n in range(1, 19):
                y = sum(d**j*max(0, r**j-k)**2/2 for j in range(1, n+1))
                self.assertLessEqual(y, x)
                self.assertLessEqual(x-y, (d*r*r)**(n+1)/(2*(1-d*r*r)))

    def test_factory(self):
        d, r, f = F(1, 4), F(3, 2), F(2, 15)
        surplus = sale(d, r, 1)
        delay = d*(f+surplus)
        immediate = F(1, 21)
        self.assertLess(delay, f)
        self.assertEqual(delay, F(3, 35))
        self.assertLess(immediate, d*(immediate+surplus))
        self.assertLess(surplus, F(1, 4))
        choices = [delay, F(1, 20), immediate+F(1, 40)]
        self.assertEqual(min(choices), choices[1])
        self.assertLess(choices[2], delay)

    def test_random_timing(self):
        d, p, f = F(1, 4), F(1, 4), F(2, 15)
        rates = [F(3, 2), F(1, 10)]
        a = 1-d*(1-p)
        D = p*(sale(d, rates[0], 1)-f)/a
        J = p*(sale(d, rates[0], 1)+f)/a
        H = ((1-p)*F(1, 798)+p*d*J)/a
        self.assertEqual(J, F(48, 455))
        standing = loss = waiting = F()
        for r, prob in zip(rates, (p, 1-p)):
            g = sale(d, r, 1)
            now = 1/(2*(1-d*r*r))-F(1, 2)+d*H
            standing += prob*max(d*D, g-f)
            loss += prob*(g+f if g > d*D+f else d*J)
            waiting += prob*min(now, f, d*J)
            self.assertEqual(g > d*D+f, r > 1)
            self.assertEqual(now > d*J, r > 1)
        self.assertEqual((standing, loss, waiting), (D, J, H))

    def test_rewrite_and_bypass(self):
        d, b, a, f = F(1, 2), F(1, 2), 2, F(1, 4)
        D, J, H = F(1, 2), F(3, 2), F(3, 4)
        self.assertEqual(D, max(d*D, b-f+d*D, b-a))
        self.assertEqual(J, b+f+d*J)
        self.assertEqual(H, min(b+d*H, d*J, a))
        for cost, install, predicted in [
                (F(1, 4), F(1, 8), F(1)), (F(3, 4), F(1, 3), F(1, 3))]:
            ground = max(0, D-cost)
            self.assertEqual(ground, max(D-cost, d*ground))
            exposure = J+cost if ground > 0 else 0
            self.assertEqual(install+d*exposure, predicted)

    def test_physical_paths(self):
        d = F(1, 2)
        for n in range(2, 9):
            loss = rule = F(0)
            for signs in product((-1, 1), repeat=n):
                x = [signs[0]+2*sum(signs[1:t+1]) for t in range(n)]
                first = [sum(signs[:t+1]) for t in range(n)]
                harms = [d**(t+1)*z*z/2 for t, z in enumerate(x)]
                loss += sum(harms)
                rule += sum(d**(t+1)*(z-y)**2/2
                            for t, (z, y) in enumerate(zip(x, first)))
                if n >= 3 and abs(sum(signs[:3])) == 3:
                    self.assertEqual(sum(harms[:3]), F(47, 16))
            self.assertEqual(loss/2**n, sum(
                d**(t+1)*(1+4*t)/2 for t in range(n)))
            self.assertEqual(rule/2**n, sum(
                d**(t+1)*t/2 for t in range(n)))
