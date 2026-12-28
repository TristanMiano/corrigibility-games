"""Delayed tests and financing, 961–967. Run with unittest discovery."""

from fractions import Fraction as F
import unittest


D = F(19, 20)
T = 1/(1-D)
GAMMA = 13*D/12


def terminal(p):
    return T*(1-D*p/4), T*(1-D*p), 0


def site(future, active):
    l, h, present = future
    q = F(1, 3) if active else 0
    return (1+D*(1-q*F(1, 2))*l,
            1+D*(1-2*q)*h,
            D*(present+q*(l/6-h/2)))


def delayed(j):
    return (F(266, 205)-F(76, 5)*F(19, 24)**j+F(570, 41)*F(19, 60)**j)/3


class TerminalProspect(unittest.TestCase):
    def test_all_schedules_through_twelve(self):
        # Check both hidden states including schedules an informed
        # operator might never choose. Measure actual premium by (516).
        for p in (0, 1):
            candidates = [terminal(p)]
            always = terminal(p)
            for n in range(1, 13):
                candidates = [site(x, action) for x in candidates for action in (0, 1)]
                always = site(always, 1)
                high = max(y[2] for y in candidates)
                self.assertEqual(high, always[2] if p else max(0, delayed(n)))
                self.assertEqual(sum(y[2] == high for y in candidates), 1)
                if not p:
                    self.assertEqual(always[2], delayed(n))
                    self.assertEqual(delayed(n) > 0, n >= 11)

    def test_propagation(self):
        for p in (F(3, 4), F(160, 209), F(4, 5), 1):
            before = terminal(p)
            for _ in range(40):
                l, h, _ = before
                self.assertEqual(l >= 3*h, p >= F(160, 209))
                before = site(before, l >= 3*h)
            if p > F(160, 209):
                self.assertGreater(before[2], p*delayed(40))

    def test_staged_diagnosis(self):
        for m in (12, 100, 250):
            r = 3+F(1, m*m)
            gamma = D*(F(5, 6)+F(1, 2)/(r-1))
            p = 4*(r-1)/(D*(4*r-1))
            l, h, gain = terminal(p)
            original = p
            for j in range(m):
                self.assertEqual(l, r*h)
                self.assertGreater(l, 3*h)
                sl, sh, success = site((l, h, gain), True)
                a = T/(T-1+(gamma-D/3)*h)
                self.assertGreater(a, 0)
                self.assertLess(a, 1)
                # Actual Bayesian test on residual failures, no false negatives.
                false_positive = a*(1-p)/(1-a*p)
                self.assertTrue(0 < false_positive < 1)
                prior = a*p
                self.assertEqual(prior/(prior+(1-prior)*false_positive), p)
                p = prior
                l, h = a*sl+(1-a)*T, a*sh+(1-a)*T
                gain = a*success
            self.assertEqual(l, r*h)
            self.assertLess(p*GAMMA**m, 2*original)
            self.assertGreater(p*GAMMA**m, original/3)
            self.assertGreater(site(site((l, h, gain), True), True)[2], F(1, 30))

    def test_funded_handoffs(self):
        a = F(49, 50)
        common = T*(1-a*D)
        lim_l = common/(1-5*a*D/6)
        lim_h = common/(1-a*D/3)
        cap = a*D*(lim_l-3*lim_h)/18
        self.assertGreater(cap, 0)
        for f in (cap/2, cap, 2*cap):
            l, h, _ = terminal(1)
            funded = True
            # (515) at epsilon=sqrt(3)/24 and eta=2/3.
            net = (F(9, 4)+F(1, 192)+D*T*(F(1, 2)+F(1, 24)))/2
            for j in range(250):
                self.assertGreater(l, 3*h)
                net = -f+a*D*((l-3*h)/18+net)
                if net <= 0:
                    funded = False
                    break
                l, h, _ = site((l, h, 0), True)
                l = a*l+(1-a)*T
                h = a*h+(1-a)*T
            self.assertEqual(funded, f <= cap)
            if funded:
                self.assertAlmostEqual(float(net), float((cap-f)/(1-a*D)), places=6)


if __name__ == "__main__":
    unittest.main()
