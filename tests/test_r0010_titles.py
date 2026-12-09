"""E11. Exact examples of early human claims and costly revisions.

Run python -m unittest discover -s tests -p test_r0010_titles.py.
Checks selected constructions and independent bounds, notes 393–399 and
435–436. Arbitrary preferences and all-lottery results use the proofs.
"""

from fractions import Fraction as F
import unittest


class Titles(unittest.TestCase):
    def test_old_goals_at_authorization(self):
        # Give each of the two first movers the least human award.
        for y in (F(0), F(".1"), F(".2684"), F(".2685"), F(".8")):
            g = 1 + y
            w = g/(4+g)
            self.assertLess(w, F(".35"))
            payments = F("7.92")-g, F("7.92"), F("5.16")+y
            self.assertEqual(sum(payments), 20)
            self.assertEqual(payments[0]+w*payments[2], F("7.92")+w*F(".16"))
            # First holder's best attainable rescue gain, before reset fee.
            self.assertEqual(w*(F("4.16")-F(".16")), 4*w)
            price = F(".05")+w+4*w/4
            self.assertLess(price, F(".6")*g)
            self.assertGreater(price, F(".2")*g)
            increment = F(".8")-price-y
            self.assertEqual(increment > 0, y <= F(".2684"))
            self.assertEqual(increment*(5+y), F("1.75")-F("6.25")*y-y*y)

    def test_accepted_lottery_with_routing(self):
        p, Q, L, theta = F(".48"), 120, 4, F(".48")
        ph = 1-2*p
        T = F("4.25")
        A, B, H = (p*Q, p*Q-F(".25"), ph*Q+T)
        residual = B+T
        # Duplicate actual wins on the human and A branches. B contributes.
        for gift in (0, 1, 4, 5, 50, Q):
            means = [F(0)]*3
            for prob, a, h, left in ((p, Q-gift, gift, L),
                                      (p, 0, 0, Q+L),
                                      (ph, 0, Q, L)):
                lottery = (a, left*B/residual, h+left*T/residual)
                self.assertEqual(sum(lottery), Q+L)
                self.assertGreaterEqual(min(lottery), 0)
                for k, value in enumerate(lottery):
                    means[k] += prob*value
            self.assertEqual(means, [A-p*gift, B, H+p*gift])
            # A can use any such rerouting, but its original goal keeps Q.
            self.assertLessEqual(means[0]+theta*means[2], A+theta*H)
        adv_a = A-p*Q+theta*T
        adv_b = B-p*Q+theta*T
        self.assertGreater(adv_b+F("2.05"), theta*L/(1-theta))
        self.assertGreater(F("2.05"), adv_a)

    def test_two_incompatible_demands(self):
        # Price even the most generous payment A can get given B's reset.
        Q, L, p, theta, r = 120, 4, F(".48"), F(".48"), F(".05")
        S = L-(1-2*theta)*F("4.25")
        a_upper = S + F("2.05") - theta*L/(1-theta)
        self.assertLess(a_upper, F("2.19"))
        for s in (0, 5):
            # Start with the changed contested split and use extra stock on H.
            z = p*s
            h_gain = z + L/(1-theta)
            b_award = p*Q - theta*(h_gain-z)
            self.assertEqual(p*(Q-s)+b_award+(1-2*p)*Q+h_gain, Q+L)
            self.assertGreater(-z+theta*h_gain-r, a_upper)
        self.assertGreater(Q+5, Q+L)
        self.assertGreater(p*(Q+Q-5), p*Q+a_upper-theta*F("4.25"))

    def test_price_of_retaining_choice(self):
        # At a fixed weight split examine endpoints and kinks of both
        # counterpart demands. Include both optimizers and nearby weights.
        prob = F(".495")
        fixed, drawn, optional = [], [], []
        for theta in [F(i, 200) for i in range(40, 81)]+[F(50,151)]:
            S = 5*theta-1
            for w in (F(0), max(0, S-theta*prob*4), S):
                a, b = S-w, w
                r_a = max(4*theta-a, b)
                fee = F(".04")+theta/5
                fixed.append((fee+(r_a+a)/2, theta))
                drawn.append((fee+(r_a+max(0, a-theta*prob*4))/2, theta))
                optional.append((fee+r_a/2, theta))
        self.assertEqual(min(fixed), (F(".48"), F(".2")))
        self.assertEqual(min(drawn), (F(".54")-F(15,151), F(50,151)))
        self.assertEqual(min(optional), (F(".42"), F(".4")))


if __name__ == "__main__":
    unittest.main()
