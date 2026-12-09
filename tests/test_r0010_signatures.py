"""E11, notes 437–438. Direct replacement and unanimous revision checks.

Run python -m unittest discover -s tests -p test_r0010_signatures.py.
Uses exact fractions and the transfer polytope solver, including deviations
by one or both signers and signing unchanged terms without the check.
"""

from fractions import Fraction as F
from itertools import combinations
from math import prod
import unittest

from experiments.r0010_formation import transfer_vertices


OWNERS = (0, 1, 2)
CHARGES = F(".02"), F(".02"), F(".08")


def available(total, opportunities, passes, altered, charges=CHARGES, copy=True):
    """Obtain unscaled prices from each group and possible changed subset."""
    rules = []
    probability = prod(passes)
    for size in (1, 2):
        for group in combinations(OWNERS, size):
            row = tuple(probability if i in group else 0 for i in OWNERS)
            rules.append((row, sum(charges[i] for i in group)))
            for count in range(1, size+1):
                for changed in combinations(group, count):
                    remaining = [i for i in OWNERS if i not in changed]
                    clears = prod(altered[i] for i in remaining)
                    saved = sum(charges[i] for i in changed)
                    if copy or size == 1:
                        rules.append((tuple(probability-clears if i in group else 0
                                            for i in OWNERS), saved))
                    if count == 2:
                        rules.append((row, saved + clears*opportunities[remaining[0]]))
    return list(transfer_vertices(total, rules))


def limits(s, total, mixed, copy=True):
    t = F(".1")
    changed = s - F("1.8")*(1-s)
    vertices = available(total, (mixed, mixed, 9), (1, 1, s), (t, t, changed), copy=copy)
    if vertices:
        awards = [s*row[2]-CHARGES[2] for row in vertices]
        return min(awards), max(awards)


class ReciprocalSignatures(unittest.TestCase):
    def test_replacement_range(self):
        for total, mixed in ((9, 4), (F("13.2"), F("8.3"))):
            for s in (F(".9"), F(".95"), F(".99"), F(".99254"), F(".99255"),
                      F("2214/2219"), F(".99830"), F(".99831"), F(".999")):
                low = F(".0008")/(s-F(".01"))
                high = s*total - F(".08") - max(
                    F(".04") + 9*(s-F("1.8")*(1-s)),
                    F(".04")*s/(F("1.8")*(1-s)),
                )
                interval = None if high < low else (low, high)
                self.assertEqual(limits(s, total, mixed), interval)
        self.assertEqual(limits(F(".9"), 9, 4)[1], F("1.5"))
        self.assertEqual(limits(F(".9"), F("13.2"), F("8.3"))[1], F("5.28"))

    def test_simple_repairs_and_bypasses(self):
        # At a very tolerant H response the deviation retaining the
        # instrument is decisive even with expensive mixed alternatives.
        self.assertFalse(limits(F(".999"), F("13.2"), F("8.3")))
        self.assertTrue(limits(F(".999"), F("13.2"), F("8.3"), copy=False))
        # One unwilling participant leaves a free joint replacement.
        self.assertFalse(available(9, (4, 4, 9), (1, 1, F(".9")),
                                  (1, F(".1"), F(".72")), (0, F(".02"), F(".08"))))
        # The old unguarded intervals are recovered at free unconditional signatures.
        for total, mixed, target in ((9, 4, (0, 0)), (F("13.2"), F("8.3"),
                                                      (F("3.4"), F("4.2")))):
            vertices = available(total, (mixed, mixed, 9), (1,)*3, (1,)*3, (0,)*3)
            self.assertEqual((min(v[2] for v in vertices), max(v[2] for v in vertices)),
                             target)

    def test_gap_from_unanimous_revision(self):
        T = F("13.2")
        for s, displaced in [(F(".98999"), False), (F(".99"), True),
                             (F(".997"), True), (F("2214/2219"), True),
                             (F(".99775"), False), (F(".9983"), False)]:
            h = limits(s, T, F("8.3"))[1]
            peer = (s*T-sum(CHARGES)-h)/2
            # Directly ask for any feasible old-style price respecting all three.
            minima = (peer, peer, h)
            outside = (F("8.3"), F("8.3"), F(9))
            rules = []
            for i in OWNERS:
                rules.extend([(tuple(int(j == i) for j in OWNERS), minima[i]),
                              (tuple(int(j != i) for j in OWNERS), outside[i])])
            self.assertEqual(bool(list(transfer_vertices(T, rules))), displaced)


if __name__ == "__main__":
    unittest.main()
