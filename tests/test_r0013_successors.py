"""Recursive utility on the next and subsequent events, notes 631–634.

Run python3 -m unittest discover -s tests -p 'test_r0013*.py'
"""

from fractions import Fraction as F
import unittest


BETA, P, I, A = map(F, (".90", ".72", ".11", ".0196"))


def stage(t):
    mass = 1-t
    worker = P*mass**2/2
    effort = min(1, max(0, (worker-I)/A))
    q = effort*mass
    # Physical receipts conditional on sale then on proposer identity.
    product = q*(P*t+(1-P)*(1+t)/2)
    return product, q, product-t*q


def psi(t):
    y = 1-t
    return (1-F(".86")*y
            - F(".86")*y*(F(".36")*y*y-I)/(F("1.08")*y*y-I))


def check_target(test, t, later):
    b, q, a = stage(t)
    phi = (b-later*q)/(1-BETA)
    w = t+BETA*(phi-a/(1-BETA))
    test.assertTrue(0 <= w <= 3)
    # Direct history utility using an independent geometric time calculation.
    first = q/(1-(1-q)*BETA)
    all_events = q/(1-BETA)
    active = b/(1-BETA)-w*first-later*(all_events-first)
    test.assertEqual(active, a/(1-BETA))
    test.assertEqual(w+BETA*(active-phi), t)
    test.assertGreaterEqual(active, phi-w-F(".01"))
    return w


class Successors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grid = [stage(F(i, 1000)) for i in range(1001)]

    def test_branches_and_deviations(self):
        peak = F(".40")
        self.assertLess(F(".4477"), psi(peak))
        self.assertLess(psi(peak), F(".4478"))
        self.assertLess(psi(F(".41")), F(".464"))
        self.assertLess(stage(F(".41"))[1], F(".462"))
        for n in range(400, 448):
            t = F(n, 1000)
            charge = psi(t)
            check_target(self, t, charge)
            b, q, _ = stage(t)
            best = b-charge*q
            self.assertGreater(best, 0)
            self.assertTrue(all(a-charge*f <= best for a, f, _ in self.grid))
        self.assertEqual(check_target(self, peak, 0), F("2.56"))
        self.assertEqual(check_target(self, peak, F(".4")), peak)
        self.assertEqual(check_target(self, peak, F(".43")), F(".238"))

    def test_three_paths(self):
        self.assertLess(psi(F(".43")), F(".5"))
        self.assertGreater(psi(F(".44")), F(".5"))
        self.assertLess(F(".448")+9*F(".203")*F(".0184"), F(".5"))
        self.assertLess(F(".4")+9*(F(".0504")-stage(F(".4"))[2]), F(".50"))
        self.assertGreater(F(".447")+9*F(".0504"), F(".50"))
        self.assertTrue(all(a-F(".55")*f <= 0 for a, f, _ in self.grid))

    def test_one_then_stop(self):
        for left, right, d in [(".41", ".42", "1"), (".35", ".37", ".42")]:
            a = stage(F(d))[2]

            def inherited(t):
                return t+9*(a-stage(t)[2])

            self.assertLess(inherited(F(left)), F(".10"))
            self.assertGreater(inherited(F(right)), F(".10"))
        _, q, ordinary = stage(F(".42"))
        self.assertLess(F(".3285"), q)
        self.assertLess(q, F(".3286"))
        critical = (F(".2904")-ordinary)/F(".60")
        self.assertLess(F(".4395"), critical)
        self.assertLess(critical, F(".4396"))
        self.assertLess(critical, psi(F(".4")))
        self.assertGreater(F(".2904")-F(".43")*F(".60"), ordinary)

    def test_guard(self):
        outside = F(".0896")
        for g, t, best in [("0", ".20", ".2496"), (".05", ".40", ".2904")]:
            g, t, best = map(F, (g, t, best))
            self.assertEqual(stage(t)[0], best)
            self.assertGreaterEqual(stage(t)[2], outside-g)
            for charge in map(F, ("0", ".05", ".12", ".18", ".20", ".30",
                                  ".37", ".40", ".45", ".55", "1")):
                available = max((a-charge*f for a, f, value in self.grid
                                 if value >= outside-g), default=0)
                expected = max(outside, best-charge*stage(t)[1])
                self.assertEqual(max(available, outside), expected)
        self.assertEqual(check_target(self, F(".2"), 0), F("1.64"))
        self.assertEqual((F(".2904")-F(".2496"))/(1-BETA), F(".408"))
        self.assertLess(max(a for a, _, _ in self.grid), F(".30"))
