"""Checks for E15 notes 1024–25. Run with python3 -m unittest discover -s tests."""

from math import ceil, cos, dist, log, pi, sin, sqrt, tau
from random import Random
from unittest import TestCase


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def difference(x, y):
    return tuple(a-b for a, b in zip(x, y))


def orbit(n, frequencies):
    """Return actual weights and service, also computing the law via (705)."""
    b = .662
    delta = 1 - n**-2
    radii = [1/(2*sin(pi/n))] + [n/100/sqrt(len(frequencies))]*len(frequencies)
    cycles = [1] + frequencies
    w = [tuple(r*t for f, r in zip(cycles, radii)
               for t in (cos(tau*j*f/n), sin(tau*j*f/n))) for j in range(n)]
    u = [tuple(b*x for x in difference(w[(j+1) % n][:2], w[j][:2]))
         + (0.,)*(2*len(frequencies)) for j in range(n)]
    steps = [difference(w[i], w[0]) for i in (1, -1)]
    q = 1
    while True:
        mu = [1 - cos(tau*f/n) for f in cycles]
        service = [1/(1-delta+delta*q*a) for a in mu]
        cutoff = .5 + sum(r*r*a*v for r, a, v in
                           zip(radii[1:], mu[1:], service[1:]))/service[0]
        elected = sum(max(dot(draw, step) for step in steps) > cutoff
                      for draw in u)/n
        if elected == q:
            break
        assert elected < q and elected >= 1/6
        q = elected
    return w, u, [tuple(x*service[i//2] for i, x in enumerate(v)) for v in w], q


class IssueCount(TestCase):
    def test_logarithmic_code(self):
        n = 256
        count = ceil(8*log(n))
        rng = Random(106)
        fs = [rng.randrange(1, n) for _ in range(count)]
        w, _, _, q = orbit(n, fs)
        self.assertGreater(q, 1/6)
        self.assertGreater(min(dist(x[2:], w[0][2:]) for x in w[1:]), n/100)

    def test_all_competing_tangents(self):
        n = 256
        w, u, v, q = orbit(n, [4, 16, 64])
        spacing = min(dist(x, w[0]) for x in w[1:])
        self.assertGreater(spacing, 2*.662)
        actual = []
        for buyer in u:
            target = tuple(a+b for a, b in zip(w[0], buyer))
            scores = [dot(target, x) for x in v]
            best = max(range(n), key=scores.__getitem__)
            self.assertGreater(scores[best] - sorted(scores)[-2], 1e-7)
            actual.append(best)
        self.assertEqual(set(actual), {0, 1, n-1})
        self.assertEqual(actual.count(1), q*n/2)
        self.assertEqual(actual.count(n-1), q*n/2)
        # (700) and (701), normalized by B. One state suffices by rotation.
        m = q*dist(v[1], v[0])/.662/n**2
        self.assertLess(m*m/q, 2*m)
        self.assertLess((spacing/.662)**2, 24*n*n*m)
        self.assertLess(dist(w[0], [x/n**2 for x in v[0]])**2,
                        .662**2*(n*n-1)*m)
