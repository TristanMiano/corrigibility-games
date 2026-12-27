"""Rational checks on demand, project substitution and post-refusal incentives."""

from fractions import Fraction as F
import unittest


def clip(x):
    return min(F(1), max(F(0), x))


def project(t, mean, prob, proposal=F(".5")):
    # Conditional values when every positive design clears t.
    a = (1-proposal)*prob*(mean-t)
    return a, a+t*prob, proposal*prob*(mean-t)


def mix(t, h, remote=F(".5"), local=F(".5"), scale=1):
    n = project(t, local, F(1))
    r = project(t, F(1), remote)
    return tuple(scale*((1-h)*l+h*v) for l, v in zip(n, r))


def h_min(t):
    return clip(F(".5")+(t-F(".2"))/F(".004"))


class Demand(unittest.TestCase):
    def test_upgrade_gap(self):
        s = F(".41")
        q = (1-s)*(F(".36")*(1-s)**2-F(".11"))/F(".0196")
        x = F(".14")+F(".86")*(s-q*F(".0196")/(F("1.08")*(1-s)**2-F(".11")))
        gain = q*(F(".14")+F(".86")*s-x)-(F(".2904")-F(".6")*x)
        self.assertGreater(gain, F(".001"))
        self.assertGreater(F(".98")*F(".38")*gain, F(".00037"))
        self.assertGreater(F(".02")*(x+F(".01")), F(".00037"))

    def test_reversal(self):
        for t, q, p, cost, net in (
            (".1", ".3", ".8", ".064", ".104"),
            (".1", "1", ".2", ".04", ".100"),
            (".5", ".3", ".8", ".064", ".008"),
            (".5", "1", ".2", ".04", ".02"),
        ):
            a, b, v = project(F(t), F(".8"), F(q), F(p))
            self.assertEqual(v-F(cost), F(net))
            if net == ".104":
                self.assertEqual(a, F(".042"))
            if net == ".02":
                self.assertEqual(b-F(".11"), F(".63"))

    def test_forecasts(self):
        bound = F(".44")
        for v, t, h, val in (
            (".34", ".195", "0", ".3225"),
            (".35", ".2", ".5", ".35"),
            (".39", ".22", "1", ".39"),
        ):
            t, h, v = F(t), F(h), F(v)
            self.assertEqual(t, F(".465")+(v-2*bound)/2)
            self.assertEqual(h_min(t), h)
            a, _, _ = mix(t, h)
            self.assertEqual(a+v/2, F(val))
            self.assertEqual(max(F(val), 2*bound-F(".465")-F(".075")), v)
        t = F(".76")
        a, b, v = mix(t, h_min(t))
        self.assertEqual(b, bound)
        self.assertEqual(v, F(".06"))
        self.assertEqual(t+b-a, F("1.14"))
        self.assertEqual(F(".305")+F(".25")*(F(".7") + 2*b), F(".7"))
        self.assertEqual(F(".7")-F(".465")*F(2, 3), F(".39"))

    def test_early_directions(self):
        for b, c, w, scale, margin in (
            (".44", ".075", ".465", F(1), ".0175"),
            (".29125", ".01", ".4", F(".5"), ".01"),
        ):
            b, c, w = F(b), F(c), F(w)
            v = 2*b-c-w
            s = w+(v-2*b)/2
            self.assertEqual(s, F(".195"))
            a0 = mix(s, h_min(s), scale=scale)[0]
            self.assertEqual(b-c-s-a0, F(margin))
            t = F(".202")
            a = mix(t, h_min(t), scale=scale)[0]
            self.assertGreater(a-a0, F(margin)+(t-s))
        t = F(187, 900)
        a = mix(t, h_min(t), scale=F(".5"))[0]
        self.assertEqual(t+F(".29125")-a, F(".4"))
        self.assertGreater(2*a, F(".1725"))
        self.assertLess(abs(2*a+F(".16")-F(".35806")), F(".000005"))

    def test_local_instrument(self):
        z = F(".1275")
        self.assertEqual(F(".4325")/2-F(".15")/2-F(".01375"), z)
        self.assertGreater(F(".4325")+F(".15"), 4*z)
        self.assertEqual(z*F(2, 3), F(".085"))
        def near(t):
            # Full near route after scaling both probabilities and costs.
            return (F(".5")*(F(".5")-t)-F(".01")+F(".0005")/2)/2

        self.assertEqual(near(F(".15")), F(".082625"))
        self.assertGreater(F(".085"), near(F(".15")))
        self.assertLess(F(".07"), near(F(".195")))
        self.assertGreater(near(F(".405")), 0)
        self.assertEqual(F(".5825")-F(".4")-F(".01"), F(".1725"))
        self.assertEqual(F(".4325")-F(".15"), F(".2825"))


LOW, HIGH = F(8607, 13750), F(".649")
LEFT, RIGHT = F(".598"), F(".602")


def renewal(t):
    h = clip(F(".5")+250*(t-F(".60")))
    u = clip((F(".803")-t)/F(".003"))
    a, b, _ = mix(t, h, F(".4"), F(".7"), u)
    q = u*(1-F(".6")*h)
    return a, b, t-9*a, q


class Coverage(unittest.TestCase):
    def test_overlap(self):
        low_t = 2*(LOW-F(".35"))
        self.assertEqual(low_t, F(7589, 13750))
        self.assertEqual(renewal(low_t)[2], renewal(RIGHT)[2])
        self.assertEqual(renewal(LEFT)[1], HIGH)
        self.assertGreater(renewal(RIGHT)[0]+RIGHT, HIGH)
        self.assertLess(F(".803")+9*LOW, F("6.5"))
        self.assertGreater(F(".803")+9*HIGH, F("6.5"))
        for i in range(100):
            t = LEFT+i*F(".00004")
            a, b, j, q = renewal(t)
            a1, b1, j1, q1 = renewal(t+F(".00004"))
            self.assertTrue(a1 > a and b1 < b and j1 < j and q1 < q)

    def test_coverage_and_holes(self):
        for i in range(20):
            for lo, hi in ((F(".35"), LOW), (LOW, HIGH)):
                b = lo+(hi-lo)*i/20
                t = 2*(b-F(".35"))
                top = 9*b+renewal(t)[2]
                bottom = 9*b+renewal(RIGHT)[2]
                self.assertEqual(top, 10*t)
                if b < LOW:
                    self.assertLess(top, bottom)
                    s = max(F(0), top/10-F(".009"))
                    self.assertGreater(renewal(s)[0]+s, b-F(".01"))
                else:
                    self.assertGreaterEqual(top, bottom)
                    entry = t-F(".02")
                    f = 9*b+renewal(entry)[2]
                    self.assertEqual(f/10-F(".009"), entry)
                    self.assertEqual(renewal(entry)[1], b-F(".01"))

    def test_remote_value(self):
        w = F("6.50")
        lo, hi = F(".80"), F(".803")
        for _ in range(50):
            t = (lo+hi)/2
            if renewal(t)[2]+9*HIGH < w:
                lo = t
            else:
                hi = t
        for t in (lo, hi):
            a, _, _, q = renewal(t)
            product = 10*a+w*q/(F(".1")+F(".9")*q)
            for x, y in zip(
                (t, q/F(".4"), q, 10*a, product),
                (".80180", ".40027", ".16011", ".15867", "4.42212"),
            ):
                self.assertLess(abs(x-F(y)), F(".000005"))
            self.assertGreater(10*a, F(".1"))

    def test_conditional_refusal(self):
        beta, f, c = F(".9"), F(".10"), F(".01")
        a, b, _, q = renewal(LEFT)
        self.assertEqual(q, 1)
        self.assertEqual(b, HIGH)
        self.assertGreater(beta*(renewal(F(0))[0]-f-renewal(RIGHT)[0]), f)
        for z in (F(0), F(".08"), F(".102")):
            w = LEFT+z+f
            v = 9*b-z-f+a
            refusal = 9*b-z-f
            self.assertLessEqual(w, F(".8"))
            self.assertEqual(w+refusal-9*b, LEFT)
            self.assertGreater(refusal, beta*v)
            self.assertEqual(v-(10*b-w-c), c)
        old = renewal(F(".08"))[1]
        self.assertEqual(old, F(".39"))
        self.assertEqual(F(".80")-9*old, renewal(F(".08"))[2])
        self.assertEqual(10*HIGH-F(".81")-10*renewal(F(".08"))[0], F("2.58"))
        for i in range(81):
            w = F(i, 100)
            edit = 10*old-w-c
            if w <= F(".69"):
                v = edit
            else:
                target = (w-F(".36"))/F("5.5")
                v = 10*renewal(target)[0]
            d = max(beta*v, 9*old-w-f)
            raw = w+d-9*old
            t = max(F(0), raw)
            a, product, _, q = renewal(t)
            self.assertLessEqual(product, old)
            self.assertEqual(v, max(edit, d+a+(t-raw)*q))
