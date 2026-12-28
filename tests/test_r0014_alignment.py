"""Production and joint preference dynamics in E15, 940–943, 1021–1023 and 1028–1031. Use unittest discovery."""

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


    def test_variable_overlap_scale(self):
        # (693) integrated with u=tan(theta)^2. Compare the resulting
        # derivative in (690) to the original generator using centered
        # finite differences, including the singular circle case.
        def derivative(x, q, d):
            p = (d-1)/2
            stop = math.atan(math.sqrt((2-q)*x/(q*(2-x))))
            width = stop/2048
            integral = width*math.fsum(
                2*(math.sin(t)*math.cos(t))**(d-2)
                for t in ((j+.5)*width for j in range(2048)))
            top = 2**(2*p-1)/(2-q)**p * integral
            return top*(x+q*(1-x))**(2*p-1)/(x*(2-x))**p

        for d in (2, 3, 4, 6):
            for q in (.025, .25, .5):
                for x in (.01, .2, 1, 1.6):
                    h1 = derivative(x, q, d)
                    dx = 1e-6
                    h2 = (derivative(x+dx, q, d) - derivative(x-dx, q, d))/(2*dx)
                    c, rho = 1-x, 1-q
                    a = (1-c*c)*(1-rho*c)
                    b = rho*(d-2+c*c)-(d-1)*c
                    self.assertAlmostEqual(a*h2-b*h1, q**((d-1)/2), delta=2e-6)
                    if d == 3:
                        self.assertAlmostEqual(h1, 1/(2-x), delta=1e-6)

    def test_three_issues_shared_demand(self):
        # Separate common and independent axes, testing (688) at the
        # level of actual angular steps rather than the operator.
        directions = list(axes(3))
        p = [1., 0., 0.]
        for c in (-.9, 0., .99, 1.):
            q = [c, math.sqrt(1-c*c), 0.]
            estimates = []
            for r in (1e-3, 5e-4):
                def increment(u, v):
                    new = dot(step(p, u, r)[0], step(q, v, r)[0])
                    return math.log((1+c)/(1+new))

                common = math.fsum(increment(u, u) for u in directions)/6
                local = math.fsum(increment(u, v) for u in directions
                                  for v in directions)/36
                estimates.append((3*common/(r*r), 3*local/(r*r)))
            # Axis reflection kills odd orders. Cancel the leading r^2
            # error after scaling, significant at c=-0.9.
            for coarse, fine, target in zip(*estimates, (0., 1.)):
                self.assertAlmostEqual((4*fine-coarse)/3, target, delta=1e-6)

    def test_scale_drift_and_signed_steps(self):
        # (720) via quadrature over each actual change in X.
        # The planar scale has zero interior drift. Its variance
        # still detects local buyers as in (726).
        for d in (2, 4, 5, 8):
            p = (d-1)/2
            poles = list(axes(d))
            left = [1.]+[0.]*(d-1)

            def slope(x):
                return x**(p-1)/(2-x)**p

            for c in (-.6, .5, .92):
                x = 1-c
                right = [c, math.sqrt(1-c*c)]+[0.]*(d-2)
                for shared in (False, True):
                    draws = [(u, v) for u in poles for v in
                             ([u] if shared else poles)]
                    estimates = []
                    for step_size in (2e-3, 1e-3):
                        terms = []
                        for u, v in draws:
                            a = step(left, u, step_size)[0]
                            b = step(right, v, step_size)[0]
                            z = 1-dot(a, b)
                            terms.append((z-x)*(slope(z)+slope(x)
                                         + 4*slope((x+z)/2))/6)
                        scale = d/step_size**2
                        estimates.append(scale*math.fsum(terms)/len(terms))
                        if d == 2:
                            self.assertAlmostEqual(
                                scale*math.fsum(i*i for i in terms)/len(terms),
                                2*(1-c*shared), delta=3e-5)
                    target = (not shared)*(d-2)*(2-x)*slope(x)
                    self.assertAlmostEqual((4*estimates[1]-estimates[0])/3,
                                           target, delta=1e-6)

    def test_burst_weights(self):
        # Use exact step weights on small doublings to check the
        # distinction between powering before and after summation.
        for p, a, b in ((.5, .5, 1.), (2., .2, .4)):
            self.assertNotEqual(p*(a+b) > 1, p*a+b > 1)
            for j in (8, 11, 17):
                n = 2**j
                peak = math.ceil(n*j**-b)
                mass = point = 0.
                for t in range(n, 2*n):
                    q = j**-a if t < n+peak else t**-2
                    mass += q/t
                    point += q**p/t
                for exponent, value in ((p*(a+b), mass**p), (p*a+b, point)):
                    self.assertTrue(.25 <= value*j**exponent <= 2)


if __name__ == "__main__":
    unittest.main()
