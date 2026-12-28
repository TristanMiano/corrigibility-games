# What remains of the earlier goals on average

Almost sure returns to a direction of
strong disagreement in [850](850-dimension-and-the-return-of-large-reversals.md)
need not describe a typical date.
What would an older priority expect
to retain, how well would its service
be preserved, and how informative is
a census over one long-lived agent?

## Earlier goals in expectation

For $0\le i\le n$,

$$
   \mathbb E[W_i\cdot P_n]=
          \frac{i+1}{n+1}\mathbb E L_n,\qquad
   \mathbb E[W_i\cdot x_{n-1}]=
          \frac{i+1}{n+1}\mathbb E[D(L_n)L_n]\quad(n\ge1),       \tag{214}
$$

where $D(l)=A+\Delta\mathbf1_{\{\Delta l>h\}}$
and $x_{n-1}$ is the actual product
associated with the $n$th agreement.
Rotate the initial vector uniformly
independently of all arrivals. This
leaves the scalar distributions unchanged.
The $n+1$ terms of $W_n$ are now
exchangeable conditional on their sum.
Each has conditional mean $W_n/(n+1)$.
Summing the first $i+1$ and taking the
two inner products gives (214).
In particular expected original alignment
and expected original public score are
both positive of order $1/\sqrt n$ by
the moment bounds of 849 with $A>0$.
Every single early customer gets that
same positive expected public service,
measured in its own public direction.
This says nothing about its **net**
surplus after payment, which is zero
over reservation under (183).
Given $W_i$ and the later $W_n$, the
earlier criterion's actual residual value
at opening $n$ before discount back is
$W_i\cdot V(W_n)+\Pi(W_n)$, with the
functions of (181) and common endowments
suppressed. Its loss to a restart at
$W_i$ is the support gap in (182).
It is strict whenever the two differ.

## Most late dates have high intensity

For the independent sum $Z_m$ of $m$
arrivals, any center $z$ and $r>0$,

$$
         \Pr(\|Z_m-z\|\le r)
                      \le C_d(1+r)/\sqrt m,\qquad m\ge1 .       \tag{215}
$$

Here is an elementary argument to cover
also the two-dimensional case of
infinitely many returns. Project on
a fixed axis and condition on the absolute
projections. Among them count the ones
at least $1/2$. This count has binomial
parameters $m$ and some $\rho_d>0$.
By Chebyshev the chance of fewer than
$m\rho_d/2$ is $O_d(1/m)$. Condition
also on all other signs. The remaining
$k\ge m\rho_d/2$ signs are independent
and fair. Any set of choices producing
a scalar sum within a given interval
of length less than one is an antichain
of subsets of the $k$ positive signs.
Indeed changing a negative sign to a
positive increases the sum by at least
one. A random ordering of the $k$
indices gives a chain of initial
segments meeting such a family at most
once, and it contains a particular
size-$j$ subset with probability
$1/\binom kj$. Hence the family has
size at most $\binom k{\lfloor k/2\rfloor}$,
at most $C 2^k/\sqrt k$ by the central
binomial estimate (or the product of
$1-1/(2j)$ for the even case after
dividing by $2^k$). Cover the projected
interval with $O(1+r)$ short intervals
to prove (215).

Consequently, almost surely every fixed
bounded region has **zero** asymptotic
time fraction. For each integer radius
the expected number of visits through
$N$ is $O_d((1+r)\sqrt N)$, by summing
(215) with center $-p$. Markov's
inequality and the summability of
$2^{-k/2}$ show the fraction tends to
zero along $N=2^k$ almost surely, first
at each fixed positive rational tolerance
and then as the tolerance tends to zero.
Monotonicity of the count proves the
same conclusion between these dates.
Take all integer radii. With $\Delta>0$
and finite $h$ the realized input
frequency thus tends to one in dimension
two **as well**. Missing a late shipment
can be almost inevitable somewhere in the
future and very unlikely at any one date.

## Uniform distributions and a weighted census

For bounded Lipschitz $g$ on the sphere
let $\bar g$ be its uniform mean. With
$H_N=\sum_{n=1}^N n^{-1}$ one has

$$
 \mathbb E g(P_n)\longrightarrow\bar g,\qquad
   \frac{1}{H_N}\sum_{n=1}^N\frac{g(P_n)}n
                  \longrightarrow\bar g\ \text{almost surely}. \tag{216}
$$

Write $W_n=W_i+Z_{n-i}$ for $i<n$.
The new sum is independent of earlier
history and gives an exactly uniform
direction when normalized. Its probability
of being exactly zero is zero by its
last draw. When $\|Z_{n-i}\|>r$, its
normalized direction differs from $P_n$
by distance at most $2L_i/r$ by the
triangle inequality on lengths. Apply
(215) on the complement, and
$\mathbb E L_i\le\sqrt{i+1}$ elsewhere.
For $i<n$ choose $r=((i+1)(n-i))^{1/4}$.
Using the trivial bound for $i\ge n/2$
gives

$$
 \mathbb E|g(P_n)-g(Z_{n-i}/\|Z_{n-i}\|)|
                \le C_{g,d}((i+1)/n)^{1/4}.
$$

Take $i=0$ for the first limit. Multiply
the difference by $g(P_i)-\bar g$ and
use independence to bound the absolute
cross moment centered at $\bar g$ by
a constant times the same power. Thus
the mean square error in the second
limit is $O(1/H_N)$, since
$\sum_{i=1}^n i^{-1}((i+1)/n)^{1/4}$
is bounded uniformly in $n$. Along
$N_k=\lceil\exp(k^2)\rceil$ the errors
are square summable in expectation, so
convergence holds almost surely. Between
such dates the extra weight is a vanishing
fraction of the total and $g$ is bounded.
This proves (216). A countable dense
family of Lipschitz tests on the compact
sphere gives simultaneous weak convergence
for all continuous functions by uniform
approximation, for example using rational
polynomials restricted to the sphere.

## Ordinary observations can favor any one interest

Fix an open cap $C$ of positive radius
and $0<\epsilon<1$. Almost surely, for
arbitrarily large $N$ a fraction at least
$1-\epsilon$ of **all** dates through
$N$ lie in $C$. In particular the
ordinary empirical measures have point
masses in every direction as subsequential
limits and have no weak limit almost
surely.

To prove this, take the deterministic
fast-growing independent blocks of 850,
of lengths $m$. In a block use the first
$k=\lfloor\epsilon m/2\rfloor$ steps
to build a sum in the cone of a strictly
smaller cap about the same axis. Require
length at least $B\sqrt m$ for a constant
$B$ to be chosen. This has a strictly
positive lower probability independent
of large $m$, even for large fixed $B$.
Indeed divide the $k$ steps into $q$
roughly equal subblocks of length at
least $\epsilon m/(4q)$ each, with
$q$ fixed before taking $m$ large.
Ask that **each** displacement land
within a still smaller cap of half-angle
below $\pi/3$ and have length at least
the square root of half its block
length. These independent events have
the lower bound from 850. Their sum
is in the smaller cone by convexity
and has axial projection at least
$\sqrt{q\epsilon m/32}$. Take $q$ large
enough for the required $B$.

For the remaining steps ask that the
partial sums of those steps alone stay
within radius $2\sqrt m$. This succeeds
with probability at least $3/4$. Stop the
sum at first crossing or the block end,
and use mean squared norm at most $m$
by centered independent unit increments.
The condition is independent of the
first $k$ steps. The sum from earlier
blocks has norm $o(\sqrt m)$ deterministically.
For sufficiently large $B$ a perturbation
of at most $3\sqrt m$ of the constructed
vector still lies in the cone of $C$.
Thus on these independent block events
the last $m-k$ directions are all in $C$,
and the fraction up to the block end is
at least $1-\epsilon$ for large $m$.
There are infinitely many successes by
the same independent trials argument
as in 850. Apply this to a countable
basis of caps and tolerance sequence.
For any chosen point take successive
successful dates for caps contained in
shrinking neighborhoods of the point.
This proves the empirical claim.

Thus repeated revisions sold on the
basis of a common long-run forecast can
give strikingly different retrospective
pictures with two quite ordinary ways
of looking at the same product history.
When $\Delta>0$ the assignment at
almost every date in the frequency
sense is $R P_n$ by (215), so the same
subsequence behavior occurs for actual
allocations at radius $R$. The frequency
of agreements itself remains one.
