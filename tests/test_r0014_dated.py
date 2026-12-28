"""Exact checks of E15 dated interests, notes 902–912.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from itertools import product
from math import prod
import unittest


def coefficients(r, rates, d):
    """Scalar coefficients on the stored geometric streams, equation (390)."""
    return [
        prod((r-v)/(s-v) for v in rates if v != s)
        * prod((1-d*s*v)/(1-d*r*v) for v in rates)
        for s in rates
    ]


class Dated(unittest.TestCase):
    def test_normal_equations(self):
        d = F(1, 4)
        for m in range(1, 7):
            rates = [1+F(i, 3*m) for i in range(m)]
            for r in rates + [F(1, 2), F(7, 6), F(4, 3), F(3, 2)]:
                a = coefficients(r, rates, d)

                def residual(z):
                    return 1/(1-d*r*z)-sum(
                        b/(1-d*s*z) for b, s in zip(a, rates))

                self.assertTrue(all(residual(s) == 0 for s in rates))
                loss = prod(d*(r-s)**2/(1-d*r*s)**2 for s in rates)
                self.assertEqual(residual(r), loss/(1-d*r*r))
                write = sum(r*b/s for b, s in zip(a, rates))
                self.assertEqual(1-write, prod(
                    (s-r)/(s*(1-d*r*s)) for s in rates))
                # Check that pricing at the true profile equals the
                # squared length of the delivered public response.
                predicted = 1+d*r*r*sum(
                    b/(1-d*r*s) for b, s in zip(a, rates))
                delivered = 1+d*r*r*sum(
                    b*c/(1-d*s*t) for b, s in zip(a, rates)
                    for c, t in zip(a, rates))
                self.assertEqual(predicted, delivered)
                self.assertEqual(1/(1-d*r*r)-delivered, d*r*r*residual(r))

    def test_ephemeral_or_indefinite(self):
        # Finite-calendar service and private receipts enumerate actual
        # asymmetric profiles, including customers almost indifferent later.
        d = F(1, 4)
        n = 4
        types = [(F(1, 2), 1), (F(1, 2), -1),
                 (F(3, 2), 1), (F(3, 2), -1)]
        founder = [F(1), F(-1), F(2), F(-2)]
        prices = [[sum((d*r*r)**j for j in range(n-i))
                   for r, u in types] for i in range(n)]
        checks = []
        for sequence in product(range(len(types)), repeat=n):
            total = F(0)
            for i, direction in enumerate(sequence):
                x = founder[i]+sum(
                    types[idx][1]*types[idx][0]**(i-j)
                    for j, idx in enumerate(sequence[:i+1]))
                total += d**i*(founder[i]*x-x*x/2+prices[i][direction])
            checks.append(total)
        reference = sum(d**i*(p*p+sum(prices[i])/len(types))/2
                        for i, p in enumerate(founder))
        self.assertEqual(sum(checks)/len(checks), reference)

    def test_envelope(self):
        d, lam = F(1, 4), F(51, 100)
        q = F(3, 5)*(F(1, 3)+lam*F(3, 4)/F(32, 100))
        self.assertLess(q, F(92, 100))
        self.assertLess(d/lam**2, 1)
        for m in range(2, 6):
            rates = [1+F(i, 3*m) for i in range(m)]
            for r in (F(1), F(6, 5), F(4, 3)):
                a = coefficients(r, rates, d)
                weighted = sum(lam**k*abs(
                    r**k-sum(b*s**k for b, s in zip(a, rates)))
                    for k in range(25))
                self.assertLessEqual(weighted, q**m/(1-r*lam))

    def test_patient_contact(self):
        def gain(r):
            return 1/(2*(1-r*r/4))

        local, distant = gain(F(3, 2)), gain(F(8, 5))
        self.assertEqual((local, distant), (F(8, 7), F(25, 18)))
        cost = F(1, 10)
        for c, paid in [(F(1, 2), False), (F(5, 4), True)]:
            self.assertEqual(min(c, distant)-min(c, local) > cost, paid)
