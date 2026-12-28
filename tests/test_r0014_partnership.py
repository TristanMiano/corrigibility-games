"""Exact small checks of common goals, deliberate division and renewal, 944–955."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import unittest


delta = F(1, 2)


def sums(n):
    return sum(delta**j for j in range(n)), sum((j+1)*delta**j for j in range(n))


def prepare(p, q, theta):
    determinant = 5+theta-theta**2
    a = 2*((2+theta)*p-q)/determinant
    b = 2*((3-theta)*q-p)/determinant
    return a, b


def install(target, theta):
    if theta == F(1, 2):
        return F(7, 8)*target, F(7, 8)*target
    m = (2-theta)*(1+theta)/(2*theta-1)
    return (1+m)*target/2, (1-m)*target/2


def weighted(outcomes):
    return tuple(sum(probability*v[i] for probability, v in outcomes) for i in range(3))


def evaluate(path, preferences):
    return tuple(path[i+1]+p*path[0] for i, p in enumerate(preferences))


def balance(outcome, prefs, reservation, theta):
    # Take the largest transfer from the responder, with sunk prior costs.
    scores = evaluate(outcome, prefs)
    branches = []
    for responder, probability in enumerate((1-theta, theta)):
        t = scores[responder]-reservation[responder]
        t = t if responder == 1 else -t
        branches.append((probability, (outcome[0], outcome[1]+t, outcome[2]-t)))
    return weighted(branches)


@lru_cache(None)
def actual(n, a, b, theta):
    """Backward calculation using physical production and signed transfers.
    Return expected aggregate service and each private receipt after review.
    The fair-agenda run uses no device. For unequal agendas a fee can be
    offered before review, but the prescribed pair always declines it.
    """
    if n == 0:
        return F(0), F(0), F(0)
    w = a+b

    def operate(x):
        p, q = install(x, theta)
        c, d = prepare(p, q, theta)
        if theta != F(1, 2):
            assert p+q == c+d
        y, s1, s2 = actual(n-1, c, d, theta)
        return 2*x+delta*y, delta*s1-x*x/2, delta*s2-x*x/2

    sellers = w/2, w/2
    fallback = operate(w)
    reserve = evaluate(fallback, sellers)
    sales = []
    for u in (-1, 1):
        y, d1, d2 = operate(w+u)
        price = u*(y-fallback[0])
        before = y, d1+price/2, d2+price/2
        after = balance(before, sellers, reserve, F(1, 2))
        sales.append((F(1, 2), after))
    total = weighted(sales)
    # Dissolution, calculated date by date. Each plant separately
    # sells a unit shift each date, plus changes in its future service.
    outside = []
    for p in (a, b):
        outside.append(sum(
            delta**j*(p*w-(p*p+j+1)/2+sums(n-j)[0]) for j in range(n)))
    return balance(total, (a, b), outside, theta)


def loss(p, q, theta, l):
    w = sum(prepare(p, q, theta))
    expense = 0
    if abs(p+q-w) > l:
        w = p+q
        expense = l*l
    return w, expense


class Partnership(unittest.TestCase):
    def test_individual_forecasts_and_preparation(self):
        for n, p, q, theta in product(
                (1, 4), (-2, 0, 3), (-1, 0, 4), (F(1, 2), F(2, 3), F(0), F(1))):
            t, s = sums(n)
            a, b = prepare(p, q, theta)
            path = actual(n, a, b, theta)
            self.assertEqual(path[0], 2*t*(a+b))
            self.assertEqual(path[1]+path[2], s-t*(a+b)**2)
            old = evaluate(path, (p, q))
            self.assertEqual(t*(p+q)**2+s-sum(old), t*(p+q-a-b)**2)
            if theta == F(1, 2):
                self.assertEqual(old[0], old[1])
                self.assertEqual(old[0], F(20, 49)*t*(p+q)**2+s/2)
            for i, power in enumerate((theta, 1-theta)):
                for change in (F(-1, 8), F(1, 2)):
                    x = [a, b]
                    x[i] += change
                    trial = evaluate(actual(n, *x, theta), (p, q))
                    self.assertEqual(old[i]-trial[i], (3-power)*t*change**2/2)

    def test_common_weights_and_opposing_weights(self):
        for theta in (F(0), F(1, 4), F(1, 2), F(1)):
            a, b = prepare(1, 1, theta)
            self.assertLess((2-a-b)**2, 1)
            if theta == F(1, 2):
                continue
            p, q = install(1, theta)
            self.assertLess(p*q, 0)
            self.assertEqual(p+q, 1)
            self.assertEqual(loss(p, q, theta, F(1, 32)), (1, 0))
            aa, bb = prepare(p, q, theta)
            self.assertLess(aa*bb, 0)
            self.assertNotEqual(aa, p)
            self.assertNotEqual(bb, q)

    def test_reunion_and_bought_restriction(self):
        l = F(3, 7)
        cap_squared = min(49*F(16, 25)/13, F(16, 25)+l*l)
        self.assertLess(F(81, 100), cap_squared)
        self.assertLess(cap_squared, 1)
        # Pick unequal pairs too, bounded work of removing docking rail.
        c = F(1, 10)
        def score(y, h):
            g = h*h + max(F(13, 49)*y*y, y*y-l*l)
            return (1-y)**2+h*h+c*g
        opt = score(F(10, 11), 0)
        self.assertEqual(opt, F(1, 11)-F(9, 490))
        self.assertLess(opt+F(1, 100), F(1, 10))
        self.assertLess(F(1, 10), l*l)
        for j, k in product(range(111), range(8)):
            self.assertGreaterEqual(score(F(j, 100), F(k, 32)), opt)

    def test_installation_before_observing_power(self):
        # Exact lower bounds in (484) on both sides of the switch.
        for theta, l in product((F(3, 4), F(1)), (F(1, 4), F(3, 5), F(1))):
            t = F(3, 4)
            z = 3/(5+theta-theta*theta)
            bound = min(max(0, 1-z*l/(1-z))**2, (1-t)*l*l)

            def actual_cost(p, q):
                value = 0
                for prob, th in ((t, theta), (1-t, 1-theta)):
                    w, expense = loss(p, q, th, l)
                    value += prob*((1-w)**2+expense)
                return value

            p0 = min(1/z, l/(1-z))/2
            self.assertEqual(min(actual_cost(p0, p0), actual_cost(*install(1, theta))),
                             bound)
            for i, j in product(range(-9, 11), repeat=2):
                self.assertGreaterEqual(actual_cost(F(i, 4), F(j, 4)), bound)

    def test_two_agenda_interpolation(self):
        for s1, s2 in ((F(-1), F(0)), (F(-1, 2), F(3, 4)), (F(1), F(1, 4))):
            total, diff = (21+s1*s2)/12, -(s1+s2)/4
            p, q = (total+diff)/2, (total-diff)/2
            self.assertGreater(p*q, 0)
            for s in (s1, s2):
                self.assertEqual(loss(p, q, (1+s)/2, total-1), (1, 0))
            self.assertNotEqual(loss(p, q, F(2, 3), total-1), (1, 0))


if __name__ == "__main__":
    unittest.main()
