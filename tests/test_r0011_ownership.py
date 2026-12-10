"""E12: individually consenting signers, contested settlement and renewal."""
from fractions import Fraction as F
from itertools import product
import unittest


def separate(s_a, s_h, fight_a, fight_h, capacity, c=F(".1")):
    # Backward play over all changes in response to H's bid.
    offers = {F(0), capacity}
    step = fight_a-c-s_a
    if 0 <= step <= capacity:
        offers.add(step)
    candidates = [(fight_a, fight_h-c, "H initiates")]
    for offer in offers:
        if s_a+offer >= fight_a-c:
            candidates.append((s_a+offer, s_h-offer, "operate"))
        else:
            candidates.append((fight_a-c, fight_h, "A initiates"))
    return max(candidates, key=lambda row: (row[1], row[2] == "operate"))


class Ownership(unittest.TestCase):
    def test_new_interest_at_the_strength_transition(self):
        m = F(257, 82)
        for cap in (m-F(".0001"), m, m+F(".0001")):
            p = F(".18")
            # Successor on victory has a choice of how much it actually gives.
            gifts = (F(0), cap/2, cap, (10+cap)/2, F(10))
            best_gift = max(gifts, key=lambda g: 10-g+2*min(g, cap))
            human_challenge = p*10+(1-p)*best_gift-F(".1")
            joint_price = max(F("4.25"), human_challenge)
            self.assertEqual(joint_price+F(".03") >= F("4.30"), cap >= m)
            self.assertGreater(8+2*cap,
                               (1-p)*(10-best_gift)-F(".1")+2*cap)
        self.assertEqual(F("13.50")-F("4.27")-F(".03")-F(".06"), F("9.14"))

    def test_last_bid_including_who_initiates(self):
        for sh, sa, cap in product(
                map(F, ("1.79", "1.83", "2.00", "4.25")),
                map(F, ("7.9", "8.0", "8.2")), map(F, ("0", ".05", ".15", ".4"))):
            a, h, mode = separate(sa, sh, F("8.1"), F("1.9"), cap)
            u = max(0, 8-sa)
            if u and (u > cap or sh-u < F("1.9")):
                self.assertEqual((a, h, mode), (8, F("1.9"), "A initiates"))
            elif not u and sh < F("1.8"):
                self.assertEqual((a, h, mode), (F("8.1"), F("1.8"), "H initiates"))
            else:
                self.assertEqual((a, h, mode), (sa+u, sh-u, "operate"))

    def test_renewal_with_an_exposed_future_outlet(self):
        def best(base, home, token, capacity):
            exposed = F(".81")*token
            fa, fh = F("8.1")+exposed, F("1.9")-exposed
            xs = [F(0), F(".045")*(10-base)]
            if 0 <= capacity-exposed <= F(".1")*xs[-1]:
                xs.append((capacity-exposed)/F(".1"))
            res = []
            for x in xs:
                v = base+x/F(".045")
                y = home+3-F(9, 2)/v-x
                res.append(separate(8-x/10, y+x/10, fa, fh, capacity)[1])
            for fallback in (home+2, home+3-F(".75")):
                res.append(separate(8, fallback, fa, fh, capacity)[1])
            return max(res)
        for job, expected_n, expected_e in (
                ((".05", ".08"), "4.2095", "4.2795"),
                ((".08", ".08"), "4.1852", "4.2552"),
                ((".08", ".06"), "1.8352", "1.8352")):
            l, tau = map(F, job)
            self.assertEqual(best(F(10, 3), F(2), l, tau), F(expected_n))
            self.assertEqual(best(F(28, 3), F("1.8"), l, tau), F(expected_e))
        for p in (F(".35"), F(".37")):
            saved = F(".09")*(F("2.8")+F(".1"))
            catchup = (saved-p)+2*(saved-F(".20")-F(".015"))
            self.assertEqual(catchup, F(".353")-p)
        self.assertEqual(F("4.2795")+F("4.323")+F("4.32")-F(".045")
                         -F("4.2095")-F("4.28")-F("4.25"), F(".138"))

    def test_pivotal_local_signers(self):
        d, z, fit = map(F, (".0003", ".20", "1.90"))
        fee = F(".0004")
        m = F(".496")
        # Max over peer payments to the cheapest holder; enumerate every mix
        # of automatic release, purchased interest and voluntary paid release.
        rows = []
        for modes in product(("old", "new", "auto"), repeat=2):
            bill = sum(fee if mode == "new" else F(".00065") if mode == "auto"
                       else 0 for mode in modes)
            deposits = [max(0, d+z-(F(".1") if mode == "new" else 0)*fit)
                        for mode in modes if mode != "auto"]
            if sum(deposits) <= F(".06") and sum(deposits) < fit:
                rows.append((bill+3*m*2*d, modes))
        self.assertEqual(min(rows), (F(".0016928"), ("new", "new")))
        self.assertEqual(F(".002")-min(rows)[0], F(".0003072"))
        self.assertEqual(2*F(".1")*2*(1-F(".9712")), F(".01152"))


if __name__ == "__main__":
    unittest.main()
