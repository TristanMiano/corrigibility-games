"""E15 notes 852–862. Reconstruct service and income from transition laws.

Run with python3 -m unittest discover -s tests -p 'test_r0014*.py'
"""

from fractions import Fraction as F
from itertools import product
import unittest


def solve(matrix, flow):
    rows = [list(map(F, row))+[F(pay)] for row, pay in zip(matrix, flow)]
    for i, row in enumerate(rows):
        # I-discount*P for a finite stochastic P has positive leading minors.
        rows[i] = [x/row[i] for x in row]
        for j, other in enumerate(rows):
            if j != i:
                rows[j] = [x-other[i]*y for x, y in zip(other, rows[i])]
    return [r[-1] for r in rows]


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def market(test, discount, goals, arrivals, transition, strict=True):
    """Independently recover (235) from orders, work cost and prices.

    transition(w,u) gives a distribution of observed offers. Unselected
    alternatives can still be offered for their full participation price.
    """
    n = len(goals)
    idx = {w: i for i, w in enumerate(goals)}
    assert sum(arrivals.values()) == 1
    assert all(sum(a*p for a, p in zip(proj, arrivals.values())) == 0
               for proj in zip(*arrivals))
    rows = [[F(i == j) for j in range(n)] for i in range(n)]
    events = []
    for i, w in enumerate(goals):
        for u, pu in arrivals.items():
            dist = transition(w, u)
            assert sum(dist.values()) == 1
            for z, p in dist.items():
                if p:
                    assert p > 0
                    rows[i][idx[z]] -= discount*p*pu
                    events.append((i, w, u, z, p*pu))
    columns = [solve(rows, flow) for flow in zip(*goals)]
    service = dict(zip(goals, zip(*columns)))
    private = [F(0) for _ in goals]
    for i, w, u, z, prob in events:
        x = add(w, u)
        price = dot(u, u)+discount*dot(u, sub(service[z], service[w]))
        private[i] += prob*(price-dot(x, x)/2)
    net = dict(zip(goals, solve(rows, private)))

    def under(w, z):
        return dot(w, service[z])+net[z]

    for w in goals:
        for y in goals:
            test.assertGreaterEqual(under(w, w)-under(w, y),
                                    dot(sub(w, y), sub(w, y))/2)
    for _, w, u, z, _ in events:
        v = add(w, u)
        for y in goals:
            if y != z:
                if strict:
                    test.assertGreater(under(v, z), under(v, y))
                else:
                    test.assertGreaterEqual(under(v, z), under(v, y))
    return service, {w: under(w, w) for w in goals}


def signs(size):
    return {(size,): F(1, 2), (-size,): F(1, 2)}


def deterministic(next_goal):
    return lambda w, u: {next_goal(w, u): F(1)}


def ordinal(n):
    return [(F(i),) for i in range(-n, n+1)]


class BoundedStorage(unittest.TestCase):
    def test_reflection_and_centering(self):
        for d, m in product((F(1, 2), F(9, 10)), range(1, 6)):
            t = 1/(1-d)
            goals = ordinal(m)
            law = deterministic(lambda w, u: min(max(add(w, u), goals[0]), goals[-1]))
            v, j = market(self, d, goals, signs(F(1)), law)

            # cosh(a*n) and cosh(a*(n+1/2))/cosh(a/2), where cosh(a)=1/d
            def series(second):
                s = [1, second]
                while len(s) <= m:
                    s.append(2*s[-1]/d-s[-2])
                return s

            c, r = series(1/d), series(2/d-1)
            reset = j[(0,)]
            for w, in goals:
                loss = d*t*t*c[int(abs(w))]/(2*r[m])
                self.assertEqual(j[(w,)], (t*w*w+t*t)/2-loss)
                self.assertGreater(j[(w,)], t*(w*w+1)/2)
                if w:
                    self.assertLess(j[(w,)], reset+t*w*w/2)
                    old = j[(w,)]-w*v[(w,)][0]
                    self.assertGreater(old, reset-t*w*w/2)
            if d == F(9, 10) and m <= 2:
                self.assertEqual(reset-t/2, (F(90, 11), F(2610, 139))[m-1])

    def test_three_settings(self):
        for d, b in product((F(1, 3), F(1, 2), F(4, 5)),
                            (F(1, 3), F(1, 2), F(13, 24), F(2, 3), F(1))):
            alpha = F(b >= F(1, 2))
            beta = min(1, max(0, 4*(1+d)*(b-F(1, 2))/d))

            def mixed(w, u):
                dest = (F(0),) if w[0] else (u[0]/b,)
                prob = (0 if w[0]*u[0] > 0 else beta) if w[0] else alpha
                return {w: 1-prob, dest: prob}

            v, j = market(self, d, ordinal(1), signs(b), mixed, strict=False)
            self.assertEqual(v[(1,)][0], 1/(1-d+d*beta/2))
            t = (j[(1,)]-j[(0,)])/v[(1,)][0]
            if 0 < beta < 1:
                self.assertEqual(t, b)
            if beta == 1:
                self.assertEqual(t, F(1, 2)+d*(1-b)/(2+d))

    def test_absorbing_split_and_larger_menu(self):
        origin = F(0), F(0)
        shared = F(1), F(0)
        signs_only = [(F(1), F(i)) for i in (-1, 1)]
        base = [origin]+signs_only
        premiums = []
        for rich in (False, True):
            arrivals = {(F(1), F(3*i, 4)): F(1, 12) for i in (-1, 1)}
            arrivals[(-F(1, 5), F(0))] = F(5, 6)

            def choice(w, u):
                if not u[1]:
                    return w
                if w in (origin, shared):
                    return signs_only[int(u[1] > 0)]
                if rich and w[1]*u[1] < 0:
                    return shared
                return w

            v, j = market(self, F(1, 2), base+([shared] if rich else []),
                          arrivals, deterministic(choice))
            const = sum(p*dot(u, u) for u, p in arrivals.items())
            premiums.append(j[origin]-const)
            self.assertEqual(v[origin], (F(2, 7), 0))
            if rich:
                self.assertEqual(j[shared]-const-1, F(16, 195))
                self.assertEqual(j[(1, 1)]-const-2, F(7, 195))
        self.assertEqual(premiums[0], F(17, 98))
        self.assertEqual(premiums[1]-premiums[0], F(29, 2730))

    def test_switch_after_a_protected_offer(self):
        # Compare pricing at the start of the site with pricing after waiting.
        d, t = F(1, 2), F(2)
        v, c, theta = F(4, 3), F(1, 2), F(1, 3)
        for b in (F(2, 3), F(4, 5)):
            sizes = []
            for upper in (1, 2):
                goals = [(F(i),) for i in range(upper+1)]

                def move(w, u):
                    return (min(upper, max(0, w[0]+u[0]/b)),)

                service, value = market(self, d, goals, signs(b), deterministic(move))
                sizes.append((service, value))
            gain = sizes[1][1][(0,)]-sizes[0][1][(0,)]
            self.assertEqual(gain, F(-1, 60) if b == F(2, 3) else F(7, 300))
            broad = sizes[1][1]
            switch = F(1, 2)+d*(1-b)/(2+d)
            low = c*(b-1+switch)
            high = low+c*b*(v-1)
            for k in (F(0), low/2, low, (low+high)/2, high, high+1, F(1, 5)):
                if k <= low:
                    rho = F(1)
                elif k >= high:
                    rho = F(0)
                else:
                    slope = 1+(high-k)/(b*c)
                    rho = ((1-theta)*(slope-1)
                           / ((1-theta)*(t-1)-theta*slope))
                # Solve for actual payments, service and fitting expense.
                m = [[1-d/2, -d/2], [-(1-rho)*d/2, 1-(1-rho)*d/2]]
                x = solve(m, [0, rho*t+(1-rho)])
                wait = [F(0), F(0)]
                for i in range(2):
                    wait[i] = sum((b*b+d*u*(x[int(u > 0)]-x[i])-(i+u)**2/2)/2
                                  for u in (-b, b))
                net = solve(m, [wait[0], (1-rho)*wait[1]+rho*(broad[(1,)]-t-k)])
                scores = [net[i]+i*x[i] for i in range(2)]
                for i in range(2):
                    exercise = broad[(i,)]-k
                    keep = (i*i+wait[i]
                            +d*sum(net[j]+i*x[j] for j in range(2))/2)
                    self.assertEqual(scores[i], max(keep, exercise))
                    for u in (-b, b):
                        continuation = [net[j]+(i+u)*x[j] for j in range(2)]
                        self.assertGreater(continuation[int(u > 0)],
                                           continuation[int(u < 0)])
                    self.assertGreater(scores[i], net[1-i]+i*x[1-i])
                if b == F(2, 3) and k == F(1, 5):
                    self.assertEqual(scores[0]-broad[(0,)], F(1, 360))
