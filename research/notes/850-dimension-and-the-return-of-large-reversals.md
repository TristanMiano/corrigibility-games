# Dimension and the return of large reversals

Under the voluntary amendments of 840
and [849](849-the-value-of-remembering-intensity.md) let
$W_t=p+\sum_{i<t}u_i$, $L_t=\|W_t\|$
and $P_t=W_t/L_t$ at nonzero weights.
There are almost surely no exact zeros,
by conditioning on each last independent
direction and taking the countable union.
No bounds on $P_t$ directly describe
the full preference. $L_t$ measures
intensity relative to private goods.
Even the smallest rotation can accompany
a genuine unit change in the latter
units.

For any number of continuing issues
$d\ge2$, almost surely **every open
angular region is visited at arbitrarily
large intensity**. There is a second
distinction.

* In two dimensions the public weights
  return arbitrarily close to zero
  infinitely often. Successive rotations
  come arbitrarily close to complete
  reversal infinitely often too.
* In three or more dimensions $L_t\to\infty$
  almost surely. The rotations between
  consecutive agreements shrink to zero.

Neither behavior requires having any
customer return to enforce its earlier
service.

## Wide excursions

For the sum $Z$ of any $m$ independent
directions, the moments in 849 imply
$\Pr(\|Z\|^2\ge m/2)\ge1/[4(1+2/d)]$.
Indeed discard the lower values at a
cost of at most $m/2$ in the second
moment and apply Cauchy–Schwarz on
the remaining event. By rotational
invariance, intersecting this event
with any open cap on the direction of
$Z$ multiplies this lower bound by
the cap's strictly positive uniform mass.
Take disjoint deterministic blocks with
length $m_j$ so large that
$(1+\sum_{i<j}m_i)/\sqrt{m_j}\to0$,
for instance using the fourth power
of two plus the number of prior draws.
The block events are independent and
the chance of missing all of them from
any point on is zero by the geometric
bound. At the end of a successful late
block the old sum is negligible even
at its largest possible norm. Thus the
full vector lies inside a slightly
larger cap and has arbitrarily large
norm. Use countably many nested cap
pairs with closures of the smaller
inside the larger and forming a basis
for the sphere. This proves the claim
simultaneously in all directions.
The construction locates a subsequence.
It makes no estimate of the time fraction.

## The radial calculation

Use
$H(x)=\log\|x\|$ in dimension two and
$H(x)=\|x\|^{2-d}$ in higher dimensions.
Both have Laplacian zero away from
the origin, by differentiating
$h''(r)+(d-1)h'(r)/r$. At a current
point $w$ with $\|w\|>1$,
$\mathbb E H(w+u)=H(w)$.
Indeed the derivative of the spherical
average at radius $s\le1$, $s>0$, is
the average outward normal derivative.
Its integral over the sphere is the
integral of the Laplacian on the enclosed
ball by the divergence formula. Hence
the mean is constant up to radius one
and equals its central limit.

From $a<\|w\|<b$ with $a\ge2$, stop the
walk when its length exits $(a,b)$.
It exits in finite time almost surely
by the block argument, also valid at
any fresh start. The stopped values of
$H$ are bounded since the last step
has length one. Their means equal the
starting value by iteration, hence so
does the mean at exit by bounded
convergence.

In dimension two the probability of
upper exit is bounded by
$(\log\|w\|-\log(a-1))/(\log b-\log(a-1))$.
Let $b$ increase without bound. From
any exterior point the walk almost
surely hits the ball of radius $a$.
This is true from every deterministic
time conditional on that time's position.
Consequently visits to the ball of
radius two occur infinitely often.
Given any point of this ball, two
suitably chosen unit steps can move the
sum exactly to zero. For any $\epsilon>0$
there are open neighborhoods of those
two steps and the initial point that
put the sum within $\epsilon$ of zero.
Compactness gives a finite cover and
hence a positive **uniform** lower
probability of doing so. Try at successive
visits to the ball separated by at
least two steps. The remaining draws
after each attempt starts have their
original independent law, by conditioning
on the countable possible start times.
The chance of missing $k$ trials in a row
is at most $(1-\eta)^k$ for the uniform
lower probability $\eta>0$. Thus every
ball about zero is visited infinitely
often almost surely.

When $0<L_t<\epsilon<1/2$ the next
direction $P_{t+1}$ deviates from $u_t$
by at most $\arcsin\epsilon$. Conditional
on the history through $W_t$, with fixed
positive probability $u_t$ is within
any given positive angle of $-P_t$.
The same repeated trials, now from small
positive lengths with at least one step
between starting times, establish the
claim about reversals. One can make
the small lengths and the angle thresholds
go to zero through a countable sequence.

For $d\ge3$ the probability of lower
exit is at most
$(a/\|w\|)^{d-2}$ since $H$ is positive
everywhere and at least $a^{2-d}$
at lower exit. This bounds the chance
of **ever** visiting the ball of radius
$a$, by increasing $b$. Starting at
the first visit to length at least
$B>a$, which is almost surely finite,
the conditional probability of returning
to that ball is therefore at most
$(a/B)^{d-2}$. Infinitely many visits
would require such a return for every
$B$. Sending $B$ to infinity gives
probability zero. Intersect through
all integer $a\ge2$ to conclude that
$L_t\to\infty$. Once $L_t>1$ the maximum
angle at the next step is
$\arcsin(1/L_t)$, which proves the
small-rotation assertion.

## Release, ongoing conflict and deliberate protection

In particular for any fixed $h>0$ and
$\Delta>0$ the same positive-cost tool
in (179) is bought on **all sufficiently
late dates** in dimension at least three.
In dimension two its use starts and
stops infinitely often. This is because
release is selected exactly at
$L_{t+1}>h/\Delta$, whereas the genuine
revision itself is still strictly wanted
on both sides of that threshold by (185).
At $h=0$ and $\Delta>0$ release is chosen
almost surely on every date, and at
$\Delta=0,h>0$ no one buys it. The
operating line, depots and contest are
unchanged throughout these comparisons.
If the transfer could be made **only**
on tool use there would be a different
participation problem.

There is no inference here that an
operator would pay to **add** an issue.
The geometry describes how many
independent disagreements already affect
production and how incoming demands are
distributed. It can matter for creating
a safeguard against abrupt reversals.
In dimension two a permanent fixed bound
below $\pi$ excluding near reversals
would change an action with positive
probability at some finite date. If the
device binds the implemented productive
direction too, this loses in (180)
under its refusal conditions. The
founder wants no such barrier even if
it has no purchase cost. Similarly in
higher dimensions a cap below $\pi/2$
at the very first proposal loses.
A barrier on a **display** alone with
the same service still delivered is
not covered by that strict comparison.
