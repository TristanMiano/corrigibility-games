# When more service is always better

The permanent ranking of [810](810-a-standing-objective-for-a-whole-program.md)
assigns zero marginal value to excess service.
Could even a small positive value make the
exceptional inputs worth accepting again?
A uniform version of 811 provides room for
strictly increasing, smooth goals.

## A positive minimum shortfall

Consider finitely many public regimes with
bounded radii, costs and exogenous transition
probabilities depending only on the current
regime. A deterministic finite calendar
followed by a regular tail is included by
using one state per appointment. Use a fixed
program by regime, with $\delta>0$, and
the sharp static bounds and prescribed
participation of 810–811 at **every** state.
For each prescribed refusal require strict
static withdrawal or positive continuation
as in (61). As in 789 take the next novel
color to have a fresh label. Relabeling the
fresh colors in order has no other effect.
Use no payments outside common production.

At any prescribed refusal, conditional on
the current extra release decision being
made, define the expected shortfall

$$
        D=\mathbb E\sum_{s\ge0}\delta^s
          [r_s^*-\langle w_s,x_s\rangle]_+                     \tag{62}
$$

from this date onward in the original
permanent ranking. The directions are
computed from the actual history as in
810. Then **uniformly** over the current
regime, earlier record and all participating
schedules with this extra release, $D\ge d_*>0$
for some $d_*$. If there are no such
schedules the assertion is vacuous.

Here are details to justify the infimum.
Project all earlier colors onto the one
old direction $p$ at this date, retaining
each newly encountered color as its own
coordinate. This preserves every term of
(62) and all later suppliers' receipts.
The directions from now on involve only
$p$ and later colors, so $p$ can be replaced
by a single unit coordinate. Projection
does not increase norm. Past suppliers'
claims are sunk and can be omitted in this
relaxation. Product on future unknown colors
is unnecessary. The lower-bound proof in
811 applies to these relaxed schedules too.

At each future date take as coordinates
the finite regime, the binary release and
the product vector on the finite set then
available. Use a closed nonnegative ball
of the maximum radius. The product over
all dates is a compact metric space. For
example every sequence admits a subsequence
converging on all its finite prefixes by
successive extraction and diagonalization.
The probability laws on this space are
sequentially compact for weak convergence.
One way to see the latter fact here is
to take a sequence of refining finite
Borel partitions of mesh going to zero,
extract a diagonal subsequence of the
probabilities of all cells and use the
limiting masses as consistent probabilities
on nested cells. Their closures shrink to
a point along any supported branch.
The resulting point distribution gives
the limiting integral of each continuous
function by uniform continuity.

Keep feasibility, a specified initial
extra use and the exogenous transitions.
Feasibility is closed, so its support
condition passes to the limit (integrate
distance to the feasible closed set).
The transition restrictions can be imposed
by testing each next-state indicator minus
its required probability against continuous
functions of the already completed history.
For each date $k$ also require

$$
  \mathbb E\left[f\,\mathbf1_{\{\text{release at }k\}}
     \left(\sum_{s\ge k}\delta^{s-k}x_{s,j_k}-h_k\right)\right]
       \ \ge\ 0                                                  \tag{63}
$$

for all nonnegative continuous functions
$f$ of the public history through the current
regime just before that release. All these
tests are closed because the indicators
refer to discrete coordinates and the
discounted series converge uniformly.
They imply the same conditions for bounded
measurable history tests by approximation
of closed-set indicators by continuous
functions and the usual measure extension
on a compact metric space. Equivalently
they enforce conditional participation
before the production lottery on every
release, almost surely. If richer signals
were available before assent, averaging
their participation constraints preserves
these tests. This relaxation can be used
as an upper bound on service and hence
a lower bound on shortfall. In the argument
of 811 one can keep the original public
prefixes as records in the transformed
schedule, so that (63) still suffices
for the suppliers paid on restored lines.

The integrand series in (62) likewise
converges uniformly, with each term
continuous since it uses only a finite
prefix and a finite rule table. Hence its
expectation attains a minimum on the
relaxed set of laws when nonempty. Zero
is excluded by 811. Taking the least of
the finitely many available state minima
proves the claim.

## A smooth ranking

For $\beta>0$ replace the common-product
part of the per-date score in (59) by

$$
  u_r(v)=r-\frac1\beta\log(1+\exp(\beta(r-v))),
       \qquad v=\langle w_s,x_s\rangle,\qquad r=r_s^*.          \tag{64}
$$

This function is smooth, strictly increasing
and strictly concave in achieved service.
Its derivative is at least $1/2$ below the
target. Its increase **above** the value
at the target is at most $\log(2)/\beta$.
It does not require a physical cap on the
service, and arbitrary finite extra service
is still preferred on each line, other
things equal. Choose

$$
                        \beta>2T\log(2)/d_* .                   \tag{65}
$$

The prescribed actions maximize the permanent
ranking using (64). Any positive chance of
missing a prescribed attachment or adding
an extra one reduces its value strictly.
Indeed, consider the **first** extra release,
if any. Before that date no line can exceed
its scheduled target. Conditional on that
decision at a finite date, the loss from
all shortfalls from then on has expected
value at least $d_*/2$, and even all potential
surpluses together can add at most
$T\log(2)/\beta$. Use (62)–(63) on that
conditional law, including the possibility
of further extras. Multiplying the strict
difference by the discount at the stopping
date and averaging proves a strict loss if
the event has positive probability.
On paths with no extra releases each term
is individually maximized by target service,
and missing an intended input loses strictly.
The exogenous regime process gives the same
reference distribution of target scores
for every policy. This proves the comparison
including lotteries over assignments and
later binding schedules.

The supplier and installed-holder incentives
of 810 therefore continue to hold. In
particular an initially static controller can
choose **one** change to a strictly increasing
objective for a whole program of enduring
interests, without losing founder product.
The ranking distinguishes actual contributions
and uses regime-dependent service levels.
One can recognize the same ordering at
operating decisions by monotonicity, with
the derivative bounds certifying comparisons
among continuations. Exact evaluation of
general transcendental scores in finite
hardware is not required for that certification,
but the expressive language and reliable
inspection of that program remain assumptions.
This proof is existential in the slope
parameter. It does not bound the effort to
find a small sufficient $\beta$ from an
arbitrary list of regimes.

In particular the result concerns a single
terminal preference that values **different
future contexts differently**. It does not
extend to a fixed formula of the aggregate
material bundle that is indifferent to when,
where and by whose contribution it was
produced. Chronology and the physical history
in (50), (59) and (64) carry real information
for the objective.
