# Critical resolution and the entire sphere

Consider the seller who reads just the integer
part of the reciprocal upper-tail probability,
$p=1$ in [1009](1009-how-fine-must-the-early-reading-be.md).
Neither the negative forecast regime nor full
revelation describes this case. In fact every
upper-rate direction on the **whole** sphere
is approached almost surely, while the limiting
law on any single date misses an open cap.

## Distribution at late dates

Choose the leading point $(x,y)$ of 996 at
scaled time one, with $c=1$, using intensity
$\alpha y^{\alpha-1}dx\,dy$ and minimizing
$\gamma x+y$. Draw $z$ uniformly on $[0,1]$
and $U$ uniformly on the perpendicular sphere,
independently of this point and each other.
Define
$$
      \lambda=y^{\alpha+1}/\alpha,\qquad
      B(\lambda,z)=\exp(\lambda z)(1-e^{-\lambda})/\lambda,
$$
$$
      V=\sqrt{1-\mu^2}\,U+\mu(1-B(\lambda,z))e.                  \tag{660}
$$
Then the limiting law of the normalized post-sale
criterion is that of $G(V/\|V\|)$. Its direction
has support exactly $\{v:\|v\|=1,\ v\cdot e\le\mu\}$.
For positive $\lambda$ the factor $B$ is positive.
At large $\lambda$ its range as $z$ varies
approaches the entire positive ray, with lower
endpoint going to zero and upper endpoint growing
unboundedly. The minimizing $y$ has positive
density on every positive interval by the
finite-rectangle law in 996. This proves the
support assertion by continuity.

To justify the extra independent mark $z$,
consider a bounded window of $a X_i$ as in 996,
where $a=t^{1/(\alpha+1)}$. In each complete
cell in the window the within-cell fraction
$z_i=(X_i-l_j)/w_j$ has density tending uniformly
to one by 1009. The scaled widths of cells
in this window tend uniformly to zero by (656).
Thus conditional on membership in the window,
$(a X_i,z_i)$ converges in law to the scaled
power draw and an independent uniform mark.
Indeed replace the first coordinate by its cell
edge for any bounded continuous test, use
uniform continuity, and discard the at most
two cells cut by the edges of a fixed
positive-length window. Their conditional
probability tends to zero by the scaled
power density and shrinking widths. The same
argument applies on each finite rectangle and
at any fixed finite count. It preserves
independence of the perpendicular marks.

For a point with $aX_i\to y>0$ in such a
window and $i=O(t^{\alpha/(\alpha+1)})$,
$(t-i)w_j\to\lambda$. The ratio on the
left in (658) tends to $B(\lambda,z)$
when $z_i\to z$, by integrating
$\exp(\lambda(z-z'))$ over $z'\in[0,1]$.
All public components have the same limiting
upper-rate shape after dividing by the
point's current raw magnitude. This holds
also for its posterior conditional profile
since the cell shrinks to the endpoint.

With arbitrarily high probability only a
fixed rectangle matters, enlarging it as
in the argument of (659) to include every
potentially close conditional coefficient.
To see this explicitly, first obtain a
point of scaled loss below $K$ with the
desired high probability. Include all cells
capable of loss below $2K$ in scaled units.
The gap $K n$ outside beats the number of
entries, where $n=t^{\alpha/(\alpha+1)}$.
Within, (659)'s left side is now bounded
by a constant depending on the rectangle.
Every conditional coefficient is bounded
by a constant times its own realized one.
Hence the positive limiting gap between
the best two scaled losses makes all but
the single leading cell's customer negligible
in probability. This proves (660).

## Directions missing from the one-time law

For all late dates, the distance to the
sphere of upper-rate profiles goes to zero
almost surely. To verify this also when the
negative and positive terms cancel, use the
enlarged growing rectangle of 1009. Write
$M$ for the leading current raw magnitude,
$E$ for the signed net coefficient on $e$
of the purchased and forecast terms, and
$N$ for the norm of the whole current sum
including the founder. The actual perpendicular
terms give $N\ge M/m^D$ for a fixed $D$ on
late doubling blocks, by 998. The sum of
**absolute** current realized coefficients
is at most a polynomial in $m$ times $M$.
The sum of absolute forecast coefficients
is bounded by $|E|$ plus the same estimate,
since they all have the same negative sign.
Thus replacing both sets of rates by $\rho$
at all delays incurs a relative norm error
at most a polynomial in $m$ times $m/a$
plus a negligible term, by the geometric
estimate in 998. Here $|E|\le N+\|w\|$.
This argument avoids requiring a uniform
bound on forecast-to-realized ratios.
It proves the asserted shape, and as in
998 the normalized steps vanish.

For the missing directions choose two small
disjoint rectangles of points with limiting
lines crossing transversely at scaled time
$s_0$ strictly between one and two. Concretely
choose any two distinct positive heights
$y_1,y_2$, take $K>s_0\max y_i$ and set
$x_i=(K-s_0 y_i)/\gamma$. Exclude every
other point in a larger rectangle covering
potential competitors throughout the interval,
including all conditional cells as above.
Allowing a fixed margin for rectangle widths,
this event and any open restrictions on the
two independent pairs of marks have probability
bounded below strictly above zero as the
starting date grows, by the marked limit.
The raw terms have a crossing in the interior
and on the nearest integer date have ratio
tending to one, because the difference of
their log rates tends to zero.

At this crossing the posterior ratios lie
arbitrarily near $B(s_0 y_i^{\alpha+1}/\alpha,z_i)$
by shrinking the rectangles and mark ranges.
Choose them to be near the same number
$1-d$ where $0<d<1$ is small. This is possible
since for any positive first argument the
range in $z$ contains a neighborhood of one.
The resulting net vector in units of either
raw magnitude is arbitrarily close to
$$
       2\mu d\,e+\sqrt{1-\mu^2}\,(U_1+U_2).                      \tag{661}
$$
In perpendicular dimension at least two the
sum can point in any specified direction
with any length between zero and two.
Taking $d$ sufficiently small thus gives
every desired strictly positive latitude,
including $+e$ to arbitrary accuracy.
No exact antipodal or exact calendar tie
event is needed.

Hence every open neighborhood of such a
direction has positive limiting lower
probability of a visit over a doubling
interval. The tail argument of 907 upgrades
this to infinitely many visits almost surely,
using smaller neighborhoods first. Each fixed
prefix of cells has maximum rate strictly below
$\rho$ even in its conditional forecasts,
whereas $N$ has exponential rate $\rho$.
For the other latitudes already use (660).
A countable dense set and closedness finish
the proof. The three ranges of sensor power
in this family support a singleton, an entire
sphere and a perpendicular sphere of limiting
priorities. None changes the strict desire
for a new amendment at every actual sale.
