"""Rational checks for repeated use of a lesson and renewal choices."""

from fractions import Fraction as F
import unittest


def q(t):
    y = 1-t
    return y*max(F(0), (F(".125")*y*y-F(".11"))/F(".0196"))


def flow(t):
    return (F(".375")+F(".625")*t)*q(t)


def slope(t):
    # Derivative of B with respect to actual displacement.
    y = 1-t
    ratio = y*(F(".125")*y*y-F(".11"))/(F(".375")*y*y-F(".11"))
    return F(".375")+F(".625")*(t-ratio)


def pair(t, beta=F(".5")):
    return (1-beta)*q(t)+beta*q(0), (1-beta)*flow(t)+beta*flow(0)


def contact(beta=F(".5")):
    def gap(t):
        x, y = pair(t, beta)
        return y-slope(t)*x
    # Bracket the unique tangency in (413).
    lo, hi = F(0), F(".061")
    assert gap(lo) > 0 > gap(hi)
    for _ in range(60):
        mid = (lo+hi)/2
        if gap(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


LOW, HIGH = F(".02"), F(".045")
ALPHA, G = pair(LOW)
RHO, FEE, LAUNCH = F(".10"), F(".001"), F(".01")


class DurableLesson(unittest.TestCase):
    def test_activation(self):
        old_k, old_x = F(1), F(0)
        for i in range(1, 10):
            beta = F(i, 10)
            lo, hi = contact(beta)
            # q decreases, slope in t increases on the active interval.
            self.assertTrue(F(".375") < slope(lo) < slope(hi) < old_k)
            self.assertTrue(old_x < pair(hi, beta)[0] < pair(lo, beta)[0] < q(0))
            old_k, old_x = slope(lo), pair(lo, beta)[0]
            self.assertGreater(slope(0), F(".20"))
            self.assertLess(slope(hi), F(".50"))
            if i == 5:
                for t in (lo, hi):
                    self.assertTrue(F(".03554") < t < F(".03555"))
                    self.assertTrue(F(".38138") < slope(t) < F(".38139"))
                    self.assertTrue(F(".53696") < pair(t)[0] < F(".53697"))
                    self.assertGreater(slope(t)*q(0)-flow(0), F(".00488"))

    def test_waiting(self):
        self.assertEqual(q(LOW), F(".5025"))
        self.assertTrue(q(HIGH) < q(LOW) < q(0))
        for h, cutoff, old, new in (
            (F(0), ".001550", ".376990", ".329854"),
            (HIGH, ".002259", ".296202", ".346329"),
        ):
            x, y = pair(h)
            threshold = G+slope(LOW)*(x-ALPHA)-y
            self.assertGreater(threshold, FEE)
            actual = RHO+h*(1-ALPHA)+G-LAUNCH-FEE
            unedited = RHO+h*(1-x)+y-LAUNCH
            for a, b in zip((threshold, unedited, actual), (cutoff, old, new)):
                self.assertLess(abs(a-F(b)), F(".0000005"))
            self.assertGreater(actual, 0)
            if h:
                self.assertLess(x, ALPHA)
                self.assertGreater(actual, unedited)
                self.assertEqual(actual-unedited+FEE,
                                 (flow(LOW)-flow(h)-h*(q(LOW)-q(h)))/2)
                endpoint = flow(0)-y-slope(0)*(q(0)-x)
                stop = flow(0)-y-h*(q(0)-x)
                self.assertTrue(threshold < endpoint < stop)
                self.assertLess(abs(stop-F(".091349")), F(".0000005"))
            else:
                self.assertGreater(x, ALPHA)
                self.assertLess(actual, unedited)

    def test_infinite_sequences(self):
        for t in contact():
            x, _ = pair(t)
            prob = F(".25")/x
            self.assertLess(abs(prob-F(".46558")), F(".000005"))
            for alpha in (F(".25"), x/2):
                u = alpha/(x-alpha)
                self.assertTrue(0 < u <= 1)
                self.assertEqual(x*u/(1+u), alpha)
            # For a later bound, the activation dates zero and one suffice.
            alpha = F(".40")
            now = 2*alpha/x-1
            self.assertTrue(0 < now < 1)
            self.assertEqual(x*(now+(1-now)/2), alpha)


def cover_price(t):
    # (426) at beta=.5, t is the service weight above rho.
    return (flow(t)+(q(0)-q(t))*slope(t)-flow(0))/2


def inverse(z):
    lo, hi = F(0), F(".061")
    assert q(hi) < z < q(lo)
    for _ in range(55):
        mid = (lo+hi)/2
        if q(mid) > z:
            lo = mid
        else:
            hi = mid
    return lo, hi


class Protection(unittest.TestCase):
    def test_retention(self):
        self.assertLess(q(0)*(F(".375")-F(".0619")), F(".24"))
        self.assertGreater(F(".125")*F(".9381")**2, F(".11"))
        d2 = flow(0)-flow(LOW)-LOW*(q(0)-q(LOW))
        self.assertTrue(d2 < F(".30") < 9*d2)
        self.assertGreater(d2, F(".087"))
        for t in inverse(ALPHA):
            self.assertTrue(F(".009855") < t < F(".009857"))
            self.assertTrue(F(".000376") < cover_price(t) < F(".000377"))
            self.assertTrue(F(".000563") < flow(t)-F(".0002")-G < F(".000565"))
        self.assertGreater(F(".002"), cover_price(LOW))

    def test_partial_protection(self):
        t = F(".015")
        x, y = pair(t)
        k = cover_price(t)
        prob = (x-ALPHA)/(x-q(t))
        self.assertTrue(F(".32380") < prob < F(".32382"))
        self.assertTrue(F(".000872") < k < F(".000873"))
        self.assertEqual(prob*q(t)+(1-prob)*x, ALPHA)
        intercept = flow(t)-k-slope(t)*q(t)
        self.assertEqual(y-slope(t)*x, intercept)
        self.assertEqual(intercept+slope(t)*q(0), flow(0)+k)

    def test_price_reversal(self):
        left, right = F(".025"), F(".03")
        k = cover_price(left)
        self.assertGreater(k, cover_price(LOW))
        self.assertGreater(cover_price(LOW), F(".001"))
        self.assertLess(pair(left)[0], ALPHA)
        f = 2*cover_price(right)-k
        self.assertTrue(F(".004545") < f < F(".004546"))
        self.assertGreater(f, k)
        prob = (q(0)-ALPHA)/(q(0)-q(right))
        self.assertTrue(F(".33817") < prob < F(".33818"))
        gross = prob*(flow(right)-k-f)+(1-prob)*flow(0)
        self.assertEqual(gross, flow(0)-slope(right)*(q(0)-ALPHA))
        self.assertTrue(F(".23774") < gross < F(".23775"))
        self.assertLess(gross, G-F(".001"))
I, A = F(".11"), F(".0196")


def utility(t, n, k):
    u = q(t)/(1-t)
    return n+(k-n)*u+(1-k)*q(t)-5*u*(I+A*u)


def deriv(t, n, k):
    y = 1-t
    u = q(t)/y
    return k-n+(1-k)*(y+4*A*u/y)-5*I-10*A*u


class OperatingChoices(unittest.TestCase):
    def test_standing_willingness(self):
        for j in range(62):
            k = F(j, 1000)
            s = q(k)/(1-k)
            n = k+3*I+2*A*s
            self.assertEqual(n, k+(1-k)**2/2-I-2*A*s)
            self.assertEqual(deriv(k, n, k), 0)
            self.assertGreater(deriv(k, n-F(".01"), k), 0)
            self.assertLess(deriv(k, n+F(".01"), k), 0)
            self.assertGreater(10*A, 8*A/(1-k))
            self.assertEqual(utility(k, n, k),
                             n+s*(k+(1-k)**2/2-n)-s*(I+A*s))
        self.assertEqual(LOW+3*I+2*A*q(LOW)/(1-LOW), F(".3701"))

    def test_identical_current_offers(self):
        k, beta = LOW, F(".5")
        s = q(k)/(1-k)
        zprime = (1-k)+4*A*s/(1-k)
        for n0, next_rate, fee, launch, now in (
            (".02", q(0), ".001550", ".293669", ".087015"),
            (".45", 0, ".001754", ".503184", ".035816"),
        ):
            n = F(n0)
            actual = utility(k, n, k)
            if next_rate:
                self.assertGreater(deriv(0, n, k), 0)
                best = utility(F(0), n, k)
            else:
                self.assertGreater(n-k+5*I, 0)
                self.assertLess(n-k, 5*I)
                # Negative derivative at u=0, without taking a square root.
                self.assertGreater((n-k+5*I)**2, (1-k)**2*8*I)
                best = n
            self.assertLess(abs(best-actual-F(now)), F(".0000005"))
            tangent = actual+deriv(k, n, k)*(next_rate-q(k))/zprime
            gap = tangent-best
            self.assertLess(abs(beta*gap-F(fee)), F(".0000005"))
            self.assertLess(abs(actual+RHO-LAUNCH-FEE-F(launch)), F(".0000005"))
            for review in (F(".005"), F(".001")):
                self.assertGreater(best-actual, review)
                self.assertTrue(gap+(1-beta)*review > beta*gap > FEE)

    def test_spot_and_standing_manager(self):
        p = F(".25")
        alpha = F(495, 784)
        l = F(33, 116)

        def scores(t, k):
            cap = (1-t*t)/2
            u = (p*cap-I)/A
            flow = u*(cap-k*(1-t)-I-A*u)
            derivative = 3*(I+2*A*u)-k*(1-t+A*u/(p*t))
            return u, flow, derivative

        def manager(k):
            self.assertGreater((1-k)**2/2, I+2*A)
            return (1-k)**2/2-I-A

        t = F(".10")
        u, gain, derivative = scores(t, l)
        self.assertEqual(u, F(275, 392))
        self.assertEqual(derivative, 0)
        self.assertEqual(u*(1-t), alpha)
        self.assertEqual(t+(1-t*t)/2-I-2*A*u, F(".4575"))
        self.assertEqual(I+A*u, F(".12375"))
        self.assertTrue(F(".04555") < manager(l)-gain < F(".04556"))
        self.assertTrue(manager(l)-gain+FEE < F(".06")
                        < manager(F(0))-flow(0))
        self.assertLess(abs(RHO+gain+l*alpha-FEE-LAUNCH-F(".349443")), F(".0000005"))
        k2 = 1-alpha
        self.assertGreater(k2**2, F(".12"))
        _, gain2, derivative = scores(F(".176"), k2)
        self.assertLess(abs(derivative), F(".0003"))
        self.assertTrue(gain2+abs(derivative) < F(".035") < manager(k2)-F(".02"))
        control = RHO+manager(k2)+k2*alpha-LAUNCH-F(".02")
        self.assertLess(abs(control-F(".372459")), F(".0000005"))


class RefusalRecords(unittest.TestCase):
    def test_erasure_boundary(self):
        self.assertEqual(slope(F(0)), F(18, 53))
        previous = F(0)
        for j in range(62):
            t = F(j, 1000)
            y = 1-t
            boundary = slope(t)-t
            numerator = y*(F(".0625")*y*y+F(".0275"))
            self.assertEqual(boundary, numerator/(F(".375")*y*y-F(".11")))
            self.assertGreater(boundary, previous)
            previous = boundary
            # At and above the boundary the fallback still pays t.
            self.assertEqual(max(t, slope(t)-boundary), t)
            self.assertGreater(max(t, slope(t)-boundary+F(".001")), t)
        self.assertLess(previous**2, F(".375")**2*F(".88"))
        self.assertLess(F(".375")**2*F(".88"), F(".40")**2)
        self.assertGreater(q(LOW), 0)
        self.assertGreater(F(".345"), slope(LOW)-LOW)

    def test_both_registration_technologies(self):
        alpha = q(LOW)
        for t in contact():
            surplus = flow(LOW)-slope(t)*alpha
            self.assertTrue(F(".00307") < surplus < F(".00308"))
            k_max = flow(t)-slope(t)*q(t)
            self.assertTrue(q(t) < alpha < pair(t)[0])
            self.assertTrue(F(".001") < cover_price(LOW) < F(".003")
                            < k_max < F(".005"))

    def test_strict_disclosure(self):
        e, p = F(".345"), F(".25")
        for fee in (F(".001"), F(".0005")):
            t = LOW-fee/p
            n = slope(LOW)-fee
            self.assertEqual(max(t, n-e) == t, fee == F(".0005"))
            self.assertEqual(e >= slope(LOW)-LOW+(1/p-1)*fee, fee == F(".0005"))
            self.assertEqual(p*(LOW-t), fee)
            self.assertLess(p*(LOW-F(".0001")-t), fee)
            self.assertGreater(p*(LOW+F(".0001")-t), fee)
            mean = (1+LOW)/2
            self.assertEqual(q(LOW)*((1-p)*mean+p*t), flow(LOW)-fee*q(LOW))
        self.assertGreater(slope(F(".025")), slope(LOW)+F(".0005"))
        self.assertGreater(q(F(".025")), F(".40"))
        self.assertEqual(F(".0005")*F(".40"), F(".0002"))


class LessonInheritance(unittest.TestCase):
    def test_matched_markets(self):
        omega, beta = F(".4"), F(".5")
        x = q(LOW)
        l = RHO+slope(LOW)
        prod = F(".25")+RHO*x+flow(LOW)
        arch = 1-omega*x
        chi = omega*prod/(omega*prod+arch*l)
        self.assertEqual(prod, F(".49496875"))
        self.assertEqual(arch, F(".799"))
        self.assertTrue(F(".348668") < chi < F(".348669"))
        g = chi+(1-chi)*(arch-omega*(1-beta))/arch
        self.assertTrue(F(".836963") < g < F(".836964"))
        self.assertEqual((1-beta)*(1-q(0))*x/q(0), F(".07705"))
        for j in range(62):
            t = F(j, 1000)
            other = F(".25")+RHO*q(t)+flow(t)
            entrant = chi*other/prod+(1-chi)*(1-omega*q(t))/arch
            if t == LOW:
                self.assertEqual(entrant, 1)
            else:
                self.assertLess(entrant, 1)
        # A population of payers creates no prepared births without
        # acquired copying. When the first pulse is positive the
        # continuing growth advantage uses just the recording slot.
        for tau in (F(0), F(1, 10000), F(".5"), F(1)):
            mean = arch-(1-tau)*omega*(1-beta)
            old = chi+(1-chi)*(arch-omega*(1-beta))/mean
            prepared = chi+(1-chi)*arch/mean
            self.assertEqual(tau*prepared+(1-tau)*old, 1)
            self.assertEqual(tau*prepared > tau, 0 < tau < 1)

    def test_same_installed_pair_nearby(self):
        alpha = q(LOW)
        for dk in (-1, 0, 1):
            k = LOW+F(dk, 10000)
            for dn in (-1, 0, 1):
                for high in (False, True):
                    n = (F(".45") if high else LOW)+F(dn, 10000)
                    self.assertLess(n-k, 5*I)
                    if high:
                        self.assertGreater((n-k+5*I)**2, (1-k)**2*8*I)
                        z1, g1 = 0, n
                    else:
                        self.assertGreater(deriv(F(0), n, k), 0)
                        z1, g1 = q(0), utility(F(0), n, k)
                    free_x = (q(k)+z1)/2
                    free_y = (utility(k, n, k)+g1)/2
                    self.assertEqual(free_x < alpha, high)
                    y = 1-LOW
                    slope_here = deriv(LOW, n, k)/(y+4*A*alpha/y**2)
                    self.assertEqual(slope_here < 0, high)
                    offer = utility(LOW, n, k)+slope_here*(free_x-alpha)
                    self.assertGreater(offer-free_y, FEE)

    def test_fixation_loss(self):
        alpha = q(LOW)
        x_star = F(".25")+RHO*alpha+flow(LOW)
        omega, r0 = F(".4"), F(".5")
        y_star, l = 1-omega*alpha, RHO+slope(LOW)
        chi = omega*x_star/(omega*x_star+y_star*l)
        curvature = F(".625")*A/F(".53")
        for j in range(62):
            t = F(j, 1000)
            rate = q(t)
            for extra in (F(0), r0*(1-q(0)), r0):
                x = F(".25")+RHO*rate+flow(t)
                y = 1-omega*(rate+extra)
                loss = 1-chi*x/x_star-(1-chi)*y/y_star
                raw = x_star-x+l*(rate-alpha)+l*extra
                self.assertEqual(loss, chi*raw/x_star)
                self.assertGreaterEqual(raw, curvature*(rate-alpha)**2+l*extra)
                self.assertEqual(loss == 0, t == LOW and not extra)
                if extra:
                    bound = F("5.4")*x_star/(r0*(1-q(0))*chi*l)
                    self.assertGreaterEqual(bound*loss, F("5.4"))
