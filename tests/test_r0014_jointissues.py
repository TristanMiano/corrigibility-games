"""Check small buyers of large changes in E15, 956–960. Use unittest discovery."""

from fractions import Fraction as F
from math import cos, pi, sin
import unittest


def dot(x, y):
    # The physical second coordinate has been divided by sqrt(3).
    return x[0]*y[0]+3*x[1]*y[1]+x[2]*y[2]


def plus(x, y, scale=1):
    return tuple(a+scale*b for a, b in zip(x, y))


def polygon(n, k, high_dimension=False):
    # Solve (496) or (504) numerically, including the fixed point in q.
    delta = 1-1/n**2 if high_dimension else 1-1/(100*k**4)
    steps = [1-cos(2*pi*j/n) for j in range(n)]
    projections = [max(.66*cos(2*pi*j/n), -.66*cos(2*pi*(j+1)/n))
                   for j in range(n)]
    q = 1
    for _ in range(n+1):
        length = 1/(1-delta+delta*q*steps[1])
        if high_dimension:
            gap = sum(mu/(1-delta+delta*q*mu) for mu in steps)/n
            threshold = .5+(n/100)**2*gap/length
        else:
            height = 1/(1-delta+delta*q*(1-cos(2*pi/k)))
            threshold = .5+k*k*height/(2*length)
        new = sum(t > threshold for t in projections)/n
        if new == q:
            return threshold, q
        q = new
    raise AssertionError("No probability fixed point")


class JointIssues(unittest.TestCase):
    def test_six_goal_best_replies(self):
        half = F(1, 2)
        points = [(1, 0), (half, half), (-half, half), (-1, 0),
                  (-half, -half), (half, -half)]
        linked = [(x, y, (-1)**j*half) for j, (x, y) in enumerate(points)]
        customers = [(F(2, 3)*x, F(2, 3)*y, 0) for x, y in points]
        delta = F(19, 20)
        premiums = []
        for keep, independent in ((True, False), (False, False), (False, True)):
            states = linked+[(x, y, -z) for x, y, z in linked] if independent else linked
            length = 20 if keep else F(24, 5)
            height = 20 if independent or keep else F(60, 41)
            def service(w):
                return length*w[0], length*w[1], height*w[2]
            for w in states:
                totals = (0, 0, 0)
                premium = 0
                changes = 0
                for u in customers:
                    x = plus(w, u)
                    scores = [dot(x, service(y)) for y in states]
                    self.assertEqual(scores.count(max(scores)), 1)
                    y = states[scores.index(max(scores))]
                    changes += y != w
                    if independent:
                        self.assertEqual(y[2], w[2])
                    totals = plus(totals, plus(x, service(y), delta))
                    premium += delta*(max(scores)-dot(x, service(w)))
                self.assertEqual(changes, 0 if keep else 2)
                self.assertEqual(totals, tuple(6*t for t in service(w)))
                gain = premium/(6*(1-delta))
            premiums.append(gain)
        self.assertEqual(premiums, [0, F(266, 615), F(266, 615)+F(190, 41)])

    def test_two_scales(self):
        for k in (4, 8, 16, 32):
            for high_dimension in (False, True):
                threshold, q = polygon(32*k*k, k, high_dimension)
                self.assertGreater(q, 1/6)
                self.assertLess(threshold, .51)
                self.assertGreater(threshold, .5)

    def test_unwanted_reversals(self):
        delta = .99
        lam = 1-cos(pi/6)
        def premium(cost, q):
            length = 1/(1-delta+delta*q*lam)
            cutoff = .5+cost/length
            # Explicitly sum all 12 demand directions.
            wins = [max((7/12)*cos(j*pi/6), -(7/12)*cos((j+1)*pi/6))-cutoff
                    for j in range(12)]
            self.assertEqual(sum(x > 0 for x in wins)/12, q)
            return delta/(1-delta)*length*sum(max(x, 0) for x in wins)/12
        self.assertGreater(premium(2/9*(50/17), 1/6)-premium(0, 1/2), 9)


if __name__ == "__main__":
    unittest.main()
