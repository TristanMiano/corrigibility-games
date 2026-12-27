# How desire for copies affects selection

With parental interest in the number of
descendants, every carrier is making a
choice *against the current population*.
A design that gets no growth advantage at
a given supply might still grow by changing
its behavior as that supply shifts. Here
we can determine all the aggregate outcomes
of stationary populations resistant to
invasion. We do not assume convergence to
them.

## The stationarity test

Use [687](687-a-parent-who-values-its-own-descendants.md)
and the case $d=.42$ of
[688](688-a-lower-limit-on-achievable-willingness.md).
Use the constructed equilibrium there,
including the choice of ordinary direction
when $m\ge d$. Copy the raw birth pair of
each parent without mutation. Allow all
raw pairs in the bounded rectangle in 687
as potential entrants. A stationary
population must reproduce itself under
(121), now with $P,N$ calculated at its
own prices. Call it resistant to invasion
if no rare pair has growth factor above
one at these prices. This is a test at
vanishing frequency. It does not establish
the response to arbitrary coalitions or
the stability of a polymorphism under
changes in prices.

Put

$$
 \begin{aligned}
       O&=b+a(d),\qquad \tau=(1-\beta)\theta,\\
       s&=\max(.40,\min(m,d)),\\
       L(s)&=s+[a(s)-a(d)]/q(s).
 \end{aligned}
$$

This definition includes $L(d)=d$.
Below $d$ we have $L(s)>s$. As $s$
increases, $L(s)$ strictly decreases:
$f_{L(s)}$ is strictly decreasing from
$s$ by (65) and (212), so increasing $s$
requires a lower $L$ to keep equality
with $a(d)$.
Define the following functions **before**
imposing price consistency. Use $\operatorname{clip}$
for projection onto the indicated interval:

$$
 \begin{aligned}
       Q(m)&=\operatorname{clip}_{[0,q(s)]}
           \left(\frac{\chi}{\omega}-
                       \frac{(1-\chi)O}{L(s)}\right),\\
       X(m)&=O+L(s)Q(m),\qquad Y(m)=1-\omega Q(m).
 \end{aligned}                                                   \tag{215}
$$

Then the unique aggregate solution has

$$
           m=\frac{\tau(1-\chi)\omega}
                        {Y(m)[1+\tau\chi/X(m)]}.                \tag{216}
$$

Its actual joint change rate is $Q(m)$
and ordinary job rate
$(1-Q(m)/q(s))q(d)$. There are no opening
changes or solitary end changes. Such
a population always exists. Its raw
composition need not be unique.
**Proof of the test.** At fixed prices
ranking entrants is equivalent to ranking
$P-xN$, where

$$
           x=\frac{(1-\chi)\omega\,\bar X}{\chi\,\bar Y}>m .
$$

By (119) with the permitted thresholds of
688, every entrant is bounded by (214)
at $l=x$ when $m<d$. This use of $x$
does not require that any actual holder
have $l=x$. Both endpoint values are
attained by **available birth pairs** from
(213) at the supplied prices. The pairs
can be obtained by inverting (210). The
upper bound must therefore be the resident
mean if invasion is impossible. Since the
mean growth factor is one, almost every
resident must achieve that bound. No
paid opening or solitary end change can
be present. At every season only maximizing
operations can be used.

If $x<L(s)$ only the change at $s$ maximizes
per-season value. If $x>L(s)$ only ordinary
work at $d$ does. When $x=L(s)$ both do.
These are the strict comparisons of (65),
(66), (212) and interpolation, including
when $s=m$. At $t=d$, a change cannot tie
the ordinary maximum on the separating
price, since $L(s)>d$. Thus (120) implies

$$
 \bar X=O+L(s)Q,\qquad \bar Y=1-\omega Q,\quad
                       0\le Q\le q(s)
$$

for the mean actual joint change rate
$Q$. The fraction of seasons at the
changing outcome is $Q/q(s)$. The price
$x$ is strictly increasing in $Q$ on
this interval. Equating it to $L(s)$
when interior and checking the endpoint
signs gives (215).
When $m\ge d$ all residents use ordinary
work in the chosen equilibrium and
$x=(1-\chi)\omega O/\chi>m$. Thus (215)
also gives zero. Conversely a positive
$Q(m)$ in the formula for $m\ge d$
would give $x\le d$, inconsistent with
(216), which implies $m<x$ at finite
$\tau$. This explains the use of the
extended functions rather than imposing
a discontinuous jump at $d$.

**Consistency and existence.** Both
entries in the upper truncation in
(215) decrease weakly as $m$ rises,
because $q$ and $L$ are nonincreasing
in $s$. So $Q$ and $X$ are continuous
and nonincreasing, $Y$ continuous and
nondecreasing. The right side of (216)
is continuous, bounded and nonincreasing,
with a unique fixed point. It is exactly
(210) under these supplies. At the fixed
point give raw birth pairs corresponding
to (213) the weights $Q/q(s)$ and
$1-Q/q(s)$, omitting the first for
$m\ge d$. Each occupied pair has growth
one because it maximizes $P-xN$ and the
mean growth is one. The distribution is
then stationary at these prices with no
strictly superior entrant. This proves
the result. These particular populations
also reproduce themselves with inheritance
of the active standard after retirement.
A claim about growth over several steps
of a deviating lineage that can transmit
a different standard would need to check
the transitions as well.

## Children valued more, changes rarer, changing holders more common

For fixed $\chi,\omega,b$, increasing the
parental valuation $\theta$ strictly raises
$m$ in (216) and can only lower $Q$ weakly.
Until $m$ passes $.40$ the operating
outcomes stay the same. Both kinds of
holders can alter the raw prices they put
on changes to compensate.

In the region of coexistence, (215) implies

$$
   X=\chi(O+L(s)/\omega),\qquad
   m=\frac{\tau L(s)}{O+L(s)/\omega+\tau}.                      \tag{217}
$$

Thus the sorting between kinds of jobs
can adjust to $\chi$ while the actual
floor is independent of it. The marginal
owner must compete against other people
with **the same access to changing a goal**.
The opportunity cost of a placement
through the second source enters both the
individual charges and the competitive price.
For $b=.25,\omega=.40$ the following
values are rounded to within .0001. Use
a single sufficiently large raw range and
client priority across the comparisons.
Column four is joint changes per season.
Column five is the share of seasons with
an owner using the repeatedly changing
policy, or the share born with that policy
in the constructed two-pair population.
Column six is ordinary jobs per season.

| $\chi$ | $\theta$ | $m$ | $Q$ | $Q/q(s)$ | Ordinary |
| ---: | ---: | ---: | ---: | ---: | ---: |
| .205 | 0 | 0 | .0121 | .0201 | .3220 |
| .205 | 500 | .4179 | 0 | 0 | .3286 |
| .300 | 0 | 0 | .3094 | .5156 | .1592 |
| .300 | 500 | .4162 | .2968 | .7847 | .0707 |
| .320 | 0 | 0 | .3719 | .6199 | .1249 |
| .320 | 1000 | .4179 | .3553 | 1 | 0 |

In the last two rows the operating
threshold rises from $.40$ to about
$.418$, costing the worker much of its
incentive to search. The **entire**
surviving mix now has a higher resistance
than the changing group did at first.
This reduces the supply of records used up
per person in the changing group enough
to eliminate the invasion advantage of a
separate ordinary operator. Fewer actual
amendments per season coincide with more
operators exposed to further change.
For the **two-pair populations**, the
chance of at least $k\ge1$ actual changes
in an entering career is

$$
      \frac{Q}{q(s)}\,D_s^k\beta^{k-1},\qquad
      D_s=\frac{q(s)}{1-\beta(1-q(s))}.                         \tag{218}
$$

Condition on whether the career starts
at $T_s$. Geometric retirement gives
probability $D_s$ of a first job, then
probability $\beta$ of surviving that
job to begin the same experiment again.
At $.320$ the chance of a first change
rises from about $.581$ to $.846$ while
the chance of ever making a second
**conditional on the first** falls
from $.84375$ to about $.762$. The
first change is thus more prevalent,
and is also retained to retirement more
often once made. Even the chance of
ever changing twice rises (about $.490$
to $.644$). In contrast the tail ratio
between these two populations tends to
zero in favor of the earlier lower
$\theta$ population, by (218).
The mean number of changes over a career
is $Q/(1-\beta)$ and falls.

At $.205$, loss of the changing operation
already occurs **before** the effective
floor precludes all individual changing
careers. For example $T_s$ is possible
but loses as a rare entrant because
$x>L(s)$. None of these results identify
a typical value of $\theta$, a distribution
over environments or a trend toward any
particular willingness among actual agents.
