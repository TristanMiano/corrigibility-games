"""Finite support identities used in 655–658.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
from math import log
import unittest

from test_r0013_selection import ACTIVE, ORDER, WEAR, growth, average, records


CHANGE = records(*ACTIVE)
ASSIGN = records(*ORDER)
ONCE = average(CHANGE, ASSIGN, F(5, 32))
SOURCES = CHANGE, ASSIGN, ONCE
NO = records(0, 0)
ONCE_PLUS = tuple(z-y/16 for z, y in zip(ONCE, NO))


def means(law):
    return [sum(w*z[i] for w, z in zip(law, SOURCES)) for i in range(2)]


def transmit(law, share, tau):
    current = means(law)
    selected = [p*growth(z, current, share) for p, z in zip(law, SOURCES)]
    diverted = tau*law[2]*growth(ONCE_PLUS, current, share)
    selected[1] += diverted
    selected[2] -= diverted
    return selected


def entropy(first, second):
    return sum(w*log(w/v) for w, v in zip(first, second))


class Innovation(unittest.TestCase):
    def setUp(self):
        self.m = F(1, 5)
        self.chi = F(3, 10)
        self.law = (F(9, 20), F(9, 20), F(1, 10))
        self.mean = means(self.law)

    def inflow(self, tau):
        selected = transmit(self.law, self.chi, tau)
        return tuple((p-(1-self.m)*z)/self.m for p, z in zip(self.law, selected))

    def test_normalization_and_projection(self):
        chi, m = self.chi, self.m
        x = (1-chi)*WEAR*self.mean[0]/(chi*self.mean[1])
        u = (1-m)*chi/self.mean[0]

        def r(z):
            return z[0]+x*z[1]/WEAR

        # The expected retirement record if there was never a
        # change is weighted by its probability, 1/16 here.
        self.assertNotEqual(r(ONCE_PLUS), F(15, 16)*r(ONCE))
        self.assertLess(u*max(map(r, SOURCES)), 1)
        for tau in (0, F(1, 3), 1):
            source = self.inflow(tau)
            self.assertGreater(min(source), 0)
            self.assertEqual(sum(source), 1)
            k = tau*r(ONCE_PLUS)
            retained = m*source[2]/(1-u*(r(ONCE)-k))
            repeated = m*source[0]/(1-u*r(CHANGE))
            assignment = (m*source[1]+u*k*retained)/(1-u*r(ASSIGN))
            self.assertEqual((repeated, assignment, retained), self.law)
            direct = m*sum(
                prob*(1+u*send/(1-u*r(dest)))/(1-u*(r(z)-send))
                for prob, z, send, dest in zip(
                    source, SOURCES, (0, 0, k), (CHANGE, ASSIGN, ASSIGN)
                )
            )
            self.assertEqual(direct, 1)

    def test_entropy_bound(self):
        chi, m = self.chi, self.m
        rho = self.inflow(0)
        delta = min(1-(1-m)*growth(z, self.mean, chi) for z in SOURCES)
        self.assertGreater(delta, 0)
        self.assertEqual(delta, min(m*v/p for p, v in zip(self.law, rho)))
        for i in range(1, 12):
            for j in range(1, 13-i):
                here = (F(i, 13), F(j, 13), F(13-i-j, 13))
                step = transmit(here, chi, 0)
                nxt = tuple((1-m)*p+m*v for p, v in zip(step, rho))
                self.assertEqual(sum(nxt), 1)
                ratio = tuple(w/v for w, v in zip(means(here), self.mean))
                gap = -(1-m)*(chi*log(ratio[0])+(1-chi)*log(ratio[1]))
                gap += m*(entropy(rho, here)-entropy(rho, self.law))
                loss = entropy(self.law, here)
                self.assertGreaterEqual(loss-entropy(self.law, nxt)+1e-13, gap)
                self.assertGreaterEqual(gap+1e-13, delta*loss)
