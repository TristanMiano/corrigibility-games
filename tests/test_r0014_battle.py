"""Direct checks of E15 appointment, attack, settlement and price claims.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from itertools import product
import unittest


R = F(1, 2)
B = F(1)
N = F(2)
L = F(12, 5)
S = F(11)
Q, P = B-R, B+R


def current(q, y):
    return S+q*y-y*y/2


def vault(size, fee, j):
    lower = max(-N, (L-size)/B)
    q = B+j*R
    if lower > N:
        return F(0), F(0)
    y = max(lower, q)
    premium = current(q, y)-fee
    return (premium, y) if premium >= 0 else (F(0), F(0))


def premium(size, fee, discount):
    hi, lo = (vault(size, fee, j) for j in (1, -1))
    return ((hi[0]+lo[0])+discount*Q*(hi[1]-lo[1]))/(2*(1-discount))


class Battle(unittest.TestCase):
    def test_power_and_real_counteroffer(self):
        d = F(1, 2)
        for e, c, rate in ((F(2), F(1, 10), F(1)),
                           (F(57, 20), F(13, 20), F(0)),
                           (F(57, 20), F(4, 5), F(4, 5))):
            k = R+rate*Q/2
            for j, armed in ((-1, rate), (1, F(0))):
                strong = L-e
                weak = B*R*j
                for fight in (False, True):
                    later = d*B*k*(1-j)
                    # Change in joint value relative to failed negotiations.
                    g = (0 if fight else B*B/2)+d*Q*k*(1-j)
                    price = (0 if fight else B*B)+later-max(0, g-c)
                    net = (0 if fight else B*B)+later-price
                    self.assertEqual(g-net, min(c, g))
                    if fight:
                        strong += net
                        if e == 2 and j < 0:
                            self.assertEqual((g, price, net), (F(3, 8), F(19, 40), F(11, 40)))
                    else:
                        weak += net
                if 0 < armed < 1:
                    self.assertEqual(strong, weak)
                else:
                    self.assertEqual(strong > weak, bool(armed))
                if e == 2 and j < 0:
                    self.assertEqual(strong-weak, F(2, 5))

    def test_capacity_and_order_optimization(self):
        d = F(1, 2)
        self.assertEqual(premium(F(2), 1, d)-premium(F(3, 5), 1, d), F(57, 50))
        full = premium(L, S, d)
        partial = premium(F(13, 20), S, d)
        self.assertEqual(partial-full, F(1, 32))
        for i in range(101):
            self.assertLessEqual(premium(F(i, 40), S, d), partial)
        # Interlocked peaceful pairs in (283), compared with the optimum.
        value = 0
        for a, o in product(range(41), repeat=2):
            y, z = F(a, 20), F(o, 20)
            value = max(value, current(P, y)+current(Q, z)-2*S+d*Q*(y-z))
        self.assertEqual(value-partial, F(1, 32))
        for alpha, beta in product(range(21), repeat=2):
            a, b = F(alpha, 20), F(beta, 20)
            mean = ((1-d)*R+d*B*(a-b))/(1-d+d*(a+b))
            est = ((B+mean)**2+(B-mean)**2)/(4*(1-d))
            self.assertLessEqual(est, value)

    def test_strict_service_and_recurrent_combat(self):
        fee = S+F(1, 10)
        for size in (F(2), L+F(1, 10), L+F(1, 2)):
            d = max(-N, L-size)

            def entry(k, sign):
                w = R+k
                y = max(d, min(N, sign*w+B))
                gain = current(sign*w+B, y)-fee
                return (gain, sign*y) if gain > 0 else (F(0), F(0))

            def immediate(k, col):
                return (entry(k, 1)[col]+entry(k, -1)[col])/2

            # (301) with exact affine tails beyond the checked region.
            def convolution(k, col):
                q = F(1, 3)
                total = sum(immediate(j, col)*q**abs(k-j) for j in range(-10, 11))
                for edge in (-11, 11):
                    first = immediate(edge, col)
                    diff = immediate(edge+(1 if edge > 0 else -1), col)-first
                    total += q**abs(k-edge)*(first/(1-q)+diff*q/(1-q)**2)
                return F(5, 4)*total

            delta = F(3, 5)
            income = {i: convolution(i, 0) for i in range(-10, 11)}
            stream = {i: convolution(i, 1) for i in range(-10, 11)}
            for i in range(-9, 10):
                w = R+i
                mean_owner = 0
                for u in (-B, B):
                    a, x = entry(i, u)
                    self.assertGreater(income[i+u], income[i]+u*stream[i])
                    price = u*(x+delta*(stream[i+u]-stream[i]))-L*(a > 0)
                    if a > 0:
                        pledge = L-u*x
                        self.assertLessEqual(pledge, size)
                        self.assertGreater(S+L+(w+u)*x-x*x/2, fee)
                    elif size == L+F(1, 2):
                        self.fail("a high-capacity appointment was lost")
                    now = w*x+price
                    if a > 0:
                        now += S+L-fee-x*x/2
                    mean_owner += (now+delta*(income[i+u]-u*stream[i+u]))/2
                self.assertEqual(mean_owner, income[i])

            def gap(i):
                return income[i-1]-income[i]+stream[i]

            self.assertEqual(gap(8), 3*gap(9))
            self.assertEqual(entry(8, -1)[0] == 0, size < L)
            self.assertEqual(entry(1, -1)[0] == 0, size <= L+F(1, 10))
