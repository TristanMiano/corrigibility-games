"""Production and joint preference dynamics in E15, 940–943. Use unittest discovery."""

import math
import unittest


def dot(p, q):
    return math.fsum(x*y for x, y in zip(p, q))


def step(p, demand, r):
    y = [x+r*u for x, u in zip(p, demand)]
    a = math.sqrt(dot(y, y))
    return [x/a for x in y], a


def difference(p, q):
    return [x-y for x, y in zip(p, q)]


def axes(d):
    for j in range(d):
        for s in (-1, 1):
            yield [s if i == j else 0 for i in range(d)]


class Alignment(unittest.TestCase):
    def test_strategic_effort_at_equal_productivity(self):
        # r=2, delta=1/2, H=sqrt(2), gamma=1/4, nu=10.
        # Backward induction over 70 more arrivals, ending in the
        # feasible lower forecast. Check (439) using the actual
        # derivative (101) and both proposals, not its expansion.
        for t in (10**6, 10**7):
            k = 2*(t+70)**.25
            for u in reversed(range(t, t+70)):
                a, future = u**.25, .5*k
                lo, hi = 0., 1.
                for _ in range(45):
                    y = .5*(lo+hi)
                    radius = math.hypot(a, y)
                    slope = (1+future/radius)/math.sqrt(1+2*future/(a+radius))
                    if slope-math.sqrt(2) < 20*y**9:
                        hi = y
                    else:
                        lo = y
                k = .5*(a+future+math.sqrt((radius+future)**2-2*y*y))
            for gain in (2*y*y, y*y*(1+2*future/(a+radius))):
                self.assertAlmostEqual(t*gain/(radius+future)**2,
                                       1/3, delta=.0001)

    def test_joint_small_step_calculation(self):
        # A discrete pair law with the same second moments is enough
        # to check the small-step coefficients in (442), (443), (445).
        # Use symmetric axes for the draws and pair equal or opposite.
        r = 1e-4
        for d in (2, 3, 6):
            for c in (-1, -.4, .8, .9999):
                p = [1]+[0]*(d-1)
                q = [c, math.sqrt(1-c*c)]+[0]*(d-2)
                for rho in (1, -1):
                    terms, logs = [], []
                    for u in axes(d):
                        m, a = step(p, u, r)
                        n, b = step(q, u, rho*r)
                        terms.append(dot(m, n)-c)
                        if rho == 1:
                            shift = difference(m, n)
                            ratio = dot(shift, shift)/(2-2*c)
                            self.assertAlmostEqual(
                                ratio, (1-(a-b)**2/(2-2*c))/(a*b), places=10)
                            logs.append(.5*math.log(ratio))
                    self.assertAlmostEqual(
                        math.fsum(terms)/(2*r*r),
                        rho*(d-2+c*c)-(d-1)*c, delta=.00001)
                    self.assertAlmostEqual(
                        math.fsum(t*t for t in terms)/(2*r*r),
                        2*(1-c*c)*(1-rho*c), delta=.00001)
                    if logs:
                        self.assertAlmostEqual(
                            math.fsum(logs)/(2*r*r), -(d-1)/2, delta=.0001)

    def test_overlap_distribution(self):
        # Integrate the generator of (446) against (444) by angle.
        for d in (2, 3, 6, 10):
            for rho in (-.95, 0., .25, .9):
                n = 512
                angles = [math.pi*(i+.5)/n for i in range(n)]
                weights = [math.sin(x)**(d-2) for x in angles]
                zs = [math.cos(x) for x in angles]
                cs = [(z+rho)/(1+rho*z) for z in zs]
                for ell in (1, 2, 3, 10):
                    terms = []
                    for c, w in zip(cs, weights):
                        b = rho*(d-2+c*c)-(d-1)*c
                        a = (1-c*c)*(1-rho*c)
                        terms.append(w*ell*(b*c**(ell-1)
                                     + a*(ell-1)*c**max(0, ell-2)))
                    self.assertAlmostEqual(
                        math.fsum(terms)/math.fsum(weights), 0., delta=.0001)


if __name__ == "__main__":
    unittest.main()
