# Which values dominate time averages?

Consider the actual normalized rankings $Z_t$ of
[996](996-which-earlier-interest-will-govern.md), keeping all
the strategically priced voluntary amendments and (618).
Write $\sigma$ for uniform probability on the sphere and
$G_\#\sigma$ for the law of the ranking $G(e)$ under
$e\sim\sigma$. There is a difference between asking about
the typical priority over equal fractions of operating
history and over equal factors of growth in that history.

## Two clocks

Almost surely the following hold jointly. The logarithmically
weighted empirical law has a deterministic limit,

$$
       \frac{\sum_{s=1}^t s^{-1}\delta_{Z_s}}
            {\sum_{s=1}^t s^{-1}}\ \Rightarrow\ G_\#\sigma.         \tag{631}
$$

Here $\delta_z$ denotes point mass. The ordinary empirical law
$t^{-1}\sum_{s=1}^t\delta_{Z_s}$ has **every point mass**
$\delta_{G(e)}$ among its subsequential limits. Thus for any
public division contrast, both near-unanimity in one direction
and near-unanimity in the other occur on arbitrarily long
initial histories. In each case the agreement refers to the
sequence of the same agent's successive priorities.

To see this, take a bounded nonnegative continuous test
function $f$ on the compact image of $G$. First use
$G(u_{I_s})$ in place of $Z_s$. Within block $[2^j,2^{j+1})$
form the sum of $s^{-1} f(G(u_{I_s}))$. Its expectation
converges to $(\log2)\int f\,d(G_\#\sigma)$ by the exact
uniform law of each mark. Its covariance against the analogous
sum $b$ blocks later is summable in $b$, uniformly in $j$.
Indeed the proof through (630) of
[999](999-counting-which-of-the-old-interests-leads.md)
applies to any uniformly bounded functional of a block's
integer leaders and their marks. On the localization event
the entire marked list of winners can be computed using
only candidates in the rectangle. Copy the independent
marks too when replacing the first $M+1$ observations.
The two error probabilities then bound the covariance up
to a constant by boundedness. The variance and squares
argument of 999 applies to give (631) for these marks,
first for this test function and then simultaneously for
a countable uniformly dense family on the compact image,
adding constants for signed functions.

The transfer to $Z_s$ needs a pathwise estimate. The
fraction of logarithmic time
with top two losses within $4\log(s+1)$ tends to zero
almost surely. Its block contribution is bounded and
has expectation tending to zero by the gap result of 996.
It has the same covariance estimate. For this application
require **two** points in the trial rectangle of (625).
The probability of fewer than two is still at most
$C\exp(-cR^{\alpha+1})$, by the binomial formula or by
requiring a success in each half of the index range.
Thus the argument with block sums works for the two
best losses as well. Off those exceptional dates the
distance from $Z_s$ to $G(u_{I_s})$ tends to zero almost
surely by the norm estimate of 996 and the almost sure
localization (625) with $R=j$. This proves (631), using
uniform continuity near the compact set for bounded
continuous tests. The same proof gives zero logarithmic
frequency for distances larger than any $\epsilon>0$.

For ordinary time, fix an open spherical cap $D$ and an
integer $h\ge2$. With limiting probability
$\sigma(D)P_\alpha(h)>0$ both endpoints $s,hs$ have
the same leading customer with mark in $D$. The uniform
approximation at the end of 997 applies inside this event,
with error tending to zero in probability on the whole
interval. Take a smaller cap about the desired center.
For a corresponding open ball of rankings, the event
that **all** dates in $[s,hs]$ belong to the ball
has positive limiting lower probability. Hence infinitely
many such intervals occur with positive probability.
One can pass to probability one by using the event
that the limiting lower value of the maximum distance
to the center over such an interval is below the chosen
radius. This event is invariant up to null sets under
omission of any finite prefix of purchases, by (386),
and the smaller cap gives strict slack. Independence
makes its probability one. Intersect over integer $h$,
a countable dense set of centers and reciprocal radii.
Let $h$ increase and the desired radius decrease. The
portion of the initial history through $hs$ outside
the interval is at most $1/h$. This gives the point
mass conclusion.

## Dispersion across histories

The histories responsible for the ordinary-time behavior
also produce a nonzero asymptotic variance. For a bounded
continuous real statistic $g$ on the unit representatives,
or the preferred-sign indicator of a fixed nonzero
contrast, put $V=\operatorname{Var}_{e\sim\sigma}g(G(e))$.
Then

$$
 \lim_{t\to\infty}\operatorname{Var}\left(
       \frac1t\sum_{s=1}^t g(Z_s)\right)
    = V\int_0^1 P_\alpha(1/x)\,dx.                              \tag{632}
$$

Represent the double sum of covariances by an integral
over the unit square using ceiling indices. For fixed
$0<x<y\le1$ the limiting covariance at these fractions
of $t$ is $V P_\alpha(y/x)$ by the joint limit in 996–997,
which tolerates rounding by one. The sign statistic is
continuous away from a null set under the limit. Bounded
convergence and integration over the triangle, substituting
$x/y$ and using symmetry, give (632). For $\alpha=1$
the integral is $\pi^2/8-1/2$ by setting $x=\cos^2\theta$
and integrating $2\theta\cos^2\theta$ from zero to
$\pi/2$. About 73 percent of the variance of a single
late observation remains after averaging the entire
history. Here the key information is the overlap of
past influence across dates, even though every
amendment is voluntary, and every single late
observation has the same limiting law with or
without an atom at the upper endpoint.
