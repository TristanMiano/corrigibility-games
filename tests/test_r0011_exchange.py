"""Check E12's alternating services and paid refusal continuations (457–460).

The backward enumeration uses actual quantities of work rather than supporting
prices. The restart checks allow deviations on strictly fractional lots.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def service_outcomes(r, s, theta, links):
    """Vertices of attainable linear images, with one unit of last service."""
    low, high = max(0, (1-theta)/r), links[-1]*s
    if low > high:
        return set()
    out = {(s-x, theta-1+r*x) for x in (low, high)}
    for j in reversed(range(len(links)-1)):
        if j % 2 == 0:
            out = {(u-z, w+r*z) for u, w in out for z in (0, links[j]*u)}
        else:
            out = {(u+s*z, w-z) for u, w in out for z in (0, links[j]*w)}
    return {(u, w-theta) for u, w in out}


def support(r, s, theta, links, a, b):
    b0 = b
    for j, link in enumerate(links[:-1]):
        if j % 2:
            b += link*max(0, s*a-b)
        else:
            a += link*max(0, r*b-a)
    xs = (max(0, (1-theta)/r), links[-1]*s)
    return a*s+b*(theta-1)+max((r*b-a)*x for x in xs)-b0*theta


def restart_loss(p, w, z, credit, fee, h):
    """Full continuation minus the best actual move on the omitted fraction."""
    if not h:
        return F(0)
    private = max(0, h*(w-p))
    # H's best response to a funded order depends on what happens after refusal.
    joint = h*w-h*p+(min(h*p, h*z, credit) if w < p else 0)
    surrender = h*w-h*p+min(h*p, h*z, credit)-fee
    return h*w-max(private, joint, surrender)


class Services(unittest.TestCase):
    def test_weighted_support_against_backward_quantities(self):
        for r, s in ((F(2), F(2)), (F(3, 2), F(5, 3))):
            for theta, links in product((F(0), F(3, 2), F(2)), (
                    (F(1),), (F(1, 4),), (F(1),)*5, (F(1, 2),)*5,
                    (F(0), F(1, 3), F(2, 3)), (F(2, 3),)*7)):
                vertices = service_outcomes(r, s, theta, links)
                if not vertices:
                    self.assertLess(links[-1]*s, (1-theta)/r)
                    continue
                for a, b in product(range(-2, 4), repeat=2):
                    self.assertEqual(support(r, s, theta, links, F(a), F(b)),
                                     max(a*u+b*v for u, v in vertices))

    def test_equal_gains_sharp_bounds(self):
        for theta, link, minimum in (
                (0, 1, F(3, 16)), (2, 1, F(3, 26)),
                (0, F(1, 2), F(12, 11)), (2, F(1, 2), F(4, 7))):
            vertices = service_outcomes(F(2), F(2), F(theta), (F(link),)*5)
            h = max(2*u+v for u, v in vertices)
            face = [(u, v) for u, v in vertices if 2*u+v == h]
            self.assertEqual(minimum*h, 9)
            # A convex combination on this exposed face actually attains (3,3).
            self.assertLessEqual(min(u-v for u, v in face), 0)
            self.assertGreaterEqual(max(u-v for u, v in face), 0)

    def test_surrender_and_emergency_credit(self):
        for p, w, z, cash, fee in product(
                map(F, (1, 2)), (F(1, 2), F(1), F(3)),
                (F(1, 4), F(2)), (F(0), F(1, 10), F(1), F(4)),
                (F(0), F(1, 8), F(2))):
            m = min(p, z)
            if w < p:
                predicted = w if not cash else min(w, max(0, p-z))
            elif not cash:
                predicted = p
            else:
                predicted = p-max(0, m-fee/min(1, cash/m))
            sizes = set(F(i, 20) for i in range(1, 21))
            if cash:
                sizes.add(min(F(1), cash/m))
            self.assertEqual(predicted, min(
                restart_loss(p, w, z, cash, fee, h)/h for h in sizes))


if __name__ == "__main__":
    unittest.main()
