# A smooth objective of lifetime production

A stock preference can encode much more than
a static weighted sum. Meeting a need, increasing
balance or approaching a target inventory can
change the marginal value of every good.
Can this alone deliver the permanent solution
of [812](812-when-more-service-is-always-better.md)?
Here is an obstruction with no restriction
to linear preferences, known next arrivals
or equal discounting across different goals.

## Regular stock objectives

On the common histories of 789 take a terminal
objective to be expected utility of

$$
         V(Y),\qquad Y=\sum_{t\ge0}\xi^t x_t,\qquad 0<\xi<1,    \tag{66}
$$

apart from the common depot stream. Each
criterion can have its own $V,\xi$. A fixed
past contribution or an origin of discount at
installation can be absorbed by translating
and scaling the argument. Include **all**
material histories in the comparison. Operating
decisions can condition on history and on the
inventory already seen. We will require:

* Production vectors are nonnegative with
  lengths at most some finite $D$. At every
  opening the holder can withdraw from all
  further agreements and operate independently
  along any one available unit direction for
  all future dates, with no loss in its other
  income. In particular each already introduced
  color remains accessible and independent
  radius is at least one. Use equal radius
  one for the fallback. Orders expire,
  and there is no ongoing threat of violence
  on this plan.
* $V$ is Lipschitz on feasible bounded
  inventories and Fréchet differentiable
  at the realized lifetime inventory. That
  is, on the space of square summable
  products there is a square summable
  gradient $g(Y)$ with
  $V(Y+v)=V(Y)+\langle g(Y),v\rangle+o(\|v\|)$.
  It suffices to have this expansion on
  feasible increments. Assume a nonnegative
  gradient with **some** strictly positive
  entry on a color accessible from some
  finite date onward on the paths tested.
* While this is its criterion a holder
  evaluates the entire ensuing history in
  it, including any further changes.
  Earlier supplies, information and utilities
  can be retained. We impose only the
  revealed choice inequality against the
  available withdrawal policy. Earlier
  actions are sunk.

For instance discounted service valued by
a smooth concave benefit of several inventory
indices meets these conditions if each
index is a bounded linear function with
nonnegative weights and at least one
accessible weight has a strictly positive
marginal benefit. Nonlinear interactions,
including complementarity or substitution,
are allowed subject to the stated regularity.
A function of **current** inventories with
a new origin at each decision would define
another preference over histories.

## Permanent use of this goal is impossible on a turnover path

Consider any implemented process in which
the product vectors become weakly zero
almost surely, i.e. $\langle v,x_t\rangle
\to0$ for every square summable $v$ along
almost every path. This occurs in (7):
every fixed coordinate vanishes while the
total length stays bounded. It also occurs
under the active role draws of 801, since
the two possible coefficients are bounded
strictly below one. Then there is **zero
probability of eventual permanence** of a regular
stock objective satisfying the above conditions.
In particular a deterministic efficient path
of 793 cannot be supported by just a last
such change. The conclusion is necessary for
the implemented production path. It is not
a claim that the regular preferences must
choose that path, or that every change is
negotiated.

**Proof first for one criterion.** Let
$T_\xi=1/(1-\xi)$ and $Y_{<n}$ be the
inventory before opening $n$. Define

$$
       Z_n=\sum_{k\ge0}\xi^k x_{n+k},\qquad
       Y_{n,i}=Y_{<n}+\xi^n T_\xi e_i .
$$

The normalized remaining vector $Z_n$ has
norm at most $D T_\xi$ and is weakly zero
by geometric summability. This applies
pathwise even with the test vector $g(Y)$
itself, since on such a path weak convergence
holds for **all** fixed test vectors on the
space. Coordinatewise convergence with the
uniform norm bound suffices by finite
approximation. For an accessible color $i$,

$$
  \frac{V(Y)-V(Y_{n,i})}{\xi^n}
   =\langle g(Y), Z_n-T_\xi e_i\rangle+o(1)
       \longrightarrow -T_\xi g_i(Y).                           \tag{67}
$$

The comparison is between a realized
continuation and one feasible deviation
after its observed prefix. It makes no
assumption that the agent knows the future
realization. The Lipschitz condition bounds
the absolute quotient by a constant
$L_V(D+1)T_\xi$. Multiply by the indicator
that $i$ is already accessible, known at
date $n$. Optimality requires the expectation
of the resulting comparison to be nonnegative
for every $n$. Dominated convergence makes
this impossible if $g_i(Y)>0$ on a positive
probability of paths where $i$ eventually
becomes accessible. Such an $i$ exists by
countability under the premise.

**A last change at a random date.** Fix a
date $s$ at which a stock criterion is in
force. It can be randomly selected from a
continuum using the history through $s$.
Assume measurable criteria, constants and
personal histories as needed to evaluate
the comparisons. At date $n\ge s$ multiply
the comparison in (67) for the criterion
recorded at $s$ by the indicator that it
has remained in force through this opening.
This is observable to the holder. The factor
$\xi^{-n}$ uses the positive discount chosen
at $s$ and is known as well. The expectation
must still be nonnegative, since whenever
the indicator is one it is **that** ranking
which evaluates the continuation and the
deviation. Recoding with no change of
lottery preferences does not break the
argument. A positive affine transformation
of either evaluation leaves the choice
inequality unchanged.

To ensure a common dominating bound, also
restrict to histories at $s$ with
$L_V(D+1)T_\xi\le k$ for a fixed positive
integer $k$. These events exhaust all
finite bounds. On paths with a subsequent
change the indicator eventually vanishes.
On paths with permanent retention it stays
one, and (67) applies. Thus the same
contradiction follows for any positive
probability of retention to infinity with
one such $s,k,i$. Take the countable union.
This proof does not condition the current
decision on the possibly as yet unknowable
fact that no further change will occur.

One can even allow non-turnover paths
elsewhere if the event of interest is
measurable from the union of the holder's
increasing information through all dates.
For a fixed $s,k,i$ take the event of
permanent retention, weakly vanishing
output and a strictly positive accessible
$g_i(Y)$. If it has positive probability
the integral of the limit in (67) over
it is strictly negative. Approximate the
event in probability by a finite-prefix
event. Such approximations hold throughout
the generated sigma field since the class
approximable in this way contains the
finite-prefix algebra and is closed under
complements and countable unions by finite
truncation. From that prefix onward
the choice inequality holds on the
approximating event. The difference in
integrals is at most $k$ times the error
probability uniformly in $n$, using the
same truncation and retention indicators.
Taking first a sufficiently accurate
approximation, then large $n$, gives
the contradiction again. The event need
not be predictable at any finite date.

## Even without bargaining restrictions

This is a constraint on a **last preference**
under continued independent production.
It allows any capacity to forecast, delegate
within a period, seek partners, renegotiate
or plan conditional actions. It applies
whenever an unencumbered holder can still
choose the withdrawal policy. A permanent
manager with authority over that decision,
a criterion of the timing and source of
deliveries, or a marginal value that vanishes
on all available interests can invalidate
the test. The comparison does not require
earlier goals to agree or utility differences
of order one at late stages. A terminal
ranking capable of distinguishing arbitrarily
small inventory differences is consequential
here. It can strictly prefer to recover a
fixed color even after receiving nearly all
the discounted value it will ever get.
