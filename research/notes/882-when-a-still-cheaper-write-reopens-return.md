# When a still cheaper write reopens return

Continue [881](881-fees-that-let-the-agent-leave-but-not-return.md) on
the next fee interval. Lower $k$
again. A customer at the new outer
position may now be willing to pay
enough to get a return to the old
range. Solve this incentive with
the service it permits in **subsequent**
negotiations, rather than granting
it an exogenous value.

## The second mixing regime

For

$$
                k_{n+1}^{\rm in}\le k\le k_n^*                   \tag{322}
$$

use the full steps from every position
through $|w|=n+1/2$ including its
outward move. At $|w|=n+3/2$ stay
on an outward demand and return
inward with probability $\beta$
on an inward demand. All more distant
positions remain absorbing. Set
$g_{n+1}=0$ and solve (318) with

$$
   l=d_{n+1}=g_n-k/\delta
                =(H+1/\delta)(k_n^*-k),\quad
   d_n=E+\gamma l,\qquad
   \beta=\frac{2(1-\delta)l}{\delta(d_n-l)}.                   \tag{323}
$$

The first equality makes $B_{n+1}=k$,
and the last is the actual service
equation at $n+1$. At $k=k_n^*$
this gives $\beta=0$, coinciding
with (320) at $p=1$. As $k$ is
lowered, $l$ increases linearly,
$\beta$ increases strictly up to
one and $d_n-l$ stays strictly
positive. Indeed at $\beta=1$ one
has $d_n-l=2(1-\delta)l/\delta$.
The closed solution of 880 at
width $n+1$ and fee $k_{n+1}^{\rm in}$
has precisely $g_{n+1}=0$,
$d_{n+1}=D_{n+1}$ and $B_{n+1}=k$.
It satisfies (323) with $\beta=1$.
Since $D_{n+1}>0$ this proves the
claimed strict ordering of prices
and the bounds on the probabilities.

## All other directions

First $A_{n+1}=\delta l<k$ by
$\delta D_{n+1}<k_{n+1}^{\rm in}$
in (313). The reverse premium from
$n+2$ is zero. The last interior
edge has

$$
 A_n-k=\delta\left[2/\delta-
                (1-\gamma)(H+1/\delta)\right](k_n^*-k)
             \ \ge0 .                                          \tag{324}
$$

This follows from (310) and (323),
and the coefficient is strictly
positive since $H<1/\delta$.
Together with $B_{n+1}=k$, (312)
gives $Z_n\le0$. Every preceding
inward and outward premium is thus
strictly above the fee. All deficits
are positive through $n$ and decrease
by backward substitution from
$d_n>d_{n+1}\ge0$. The income
equation holds at $n+1$ because
its best potential change has zero
net advantage over keeping the goal.
The outer private reviews again
admit the unchanged selection.
This proves the announced equilibrium.

At $\beta>0$ the larger interval is
a recurrent class. The invariant
probabilities are common across
the $2n+2$ inner positions with
mass $1/\beta$ times as great at
each of the two new endpoints.
Balance each pair of adjacent
flows. Repeated positive signs and
the favorable selection on the
negative endpoint couple every
starting position inside with
positive probability in a finite
block, so 855 applies. Thus the
almost sure amendment frequency
from the old interval is

$$
                   \frac{2n+3}{2n+2+2/\beta}.                 \tag{325}
$$

Every inner position always changes
and the outer two change with
probability $\beta/2$ each.
The return to perpetual amendment
takes place from a rate arbitrarily
near zero on this side of $k_n^*$.
Coming down to the same price from
above gives absorption instead.

## The whole price sequence

Equations (313), (319) and (322)
give, in decreasing order,

$$
   k_n^{\rm in}>k_n^{\rm out}>k_n^*
                              >k_{n+1}^{\rm in}>0.              \tag{326}
$$

The thresholds tend to zero, so
the pieces of 880–882 plus (316)
and high-price freezing provide
an equilibrium **for each** $k>0$.
At zero cost the full cumulative
walk is feasible and attains the
bound of 841 with the delayed customer
coefficient $\epsilon u$ in current
service, $u$ on all later service.
Specifically $F(w)=\mathbb E
\sum_{i\ge0}\delta^i(1+|W_i|)$
on the half-integer lattice because
current-optimal production is always
$\operatorname{sgn} W_i$. Each
private review is supported by the
same common-draw argument. Between
every two distinct lattice arguments
a shift to opposite current signs
occurs at a finite future draw with
positive probability, since an
integer step walk can reach any
integer displacement. Hence support
loss is strict there. The new
operator can be relied on to take
its genuine step every time.
The single weight thus visits all
levels infinitely often by the
argument of 874. This conclusion
at zero fee refers to growth of
the utility register, not to growth
of the physical line.

The positive-fee construction is
an **existence** and selection result.
For each central start all observed
quotes and weights in one of its
positive-fee regimes fit in a finite
apparatus, with sufficiently many
rational price subdivisions for
rational data and mixing probabilities.
The exact sequence on a single
unbounded register still idealizes
off-path access to arbitrarily large
weights. A finite register permits
any specified finite prefix, with the
outer absorbing states included in
the technology. The width result
does not require that one fixed
finite apparatus implement every
positive price regime.

The effect of a price reduction need
not be monotone even at arbitrarily
small fees. In the displayed selection
there are open intervals of fees with
infinitely many future changes almost
surely alternating with open intervals
where the **same** reciprocal opportunities
end in lasting entrenchment. The switch
can occur while genuine change remains
valuable to the founder. But the
end of change on (319) uses indifference
about the last move and a stationary
mixed choice. It is not a proof that
a cheaper ability to update will
generally terminate corrigibility.
The important next check is whether
an agent can be **strictly** willing
to take the irreversible-in-practice
last step with even the slightest
asymmetry in its physical costs or
surrounding incentives.
