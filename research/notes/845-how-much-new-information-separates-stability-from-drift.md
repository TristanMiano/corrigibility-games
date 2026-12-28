# How much new information separates stability from drift?

The repeated public forecasts of
[843](843-what-a-public-forecast-removes-from-the-next-goal.md)
give an alternative way for old interests
to remain or be displaced. An issue might
be a new combination of familiar values
about the same physical outcomes. Even a
sequence of entirely genuine changes may
go nowhere at the ends of the appointments.

## Infinite operation

Allow the quadratic adjustment and private
payments of 843 indefinitely, $0<\delta<1$
and $\|u_t\|\le1$. At each finite date
use radius $b+2t+2$, ready supplies for
both opposing uses, corresponding quadratic
work, at least $T$ transferable goods in
each private stock, and sufficient independent
contested depots to outweigh even lost
assignments and recovered work at that
date. Keep the two decision opportunities
and operative weight ranges of 843. No
inheritance or reproduction is needed.
The public process of demands can be any
bounded process with known conditional
means at the review gates and unaffected
by negotiation. Persistent service and
the controller's valuation of its own
future private stocks continue. Costs
and radii growing at most quadratically
give vanishing discounted terminal
remainders from any initial history.
Availability of such growing access,
enough time to process it in parallel
and the ability to resolve the relevant
signals are substantive assumptions.

Use (192) with payment $T\|u_t\|^2$.
The equations in (193) hold with $T$
and the bounded constants obtained
by iteration. At a review the constant
is explicitly

$$
     C_t=\tfrac12 T\,\mathbb E_t
           \sum_{j\ge t}\delta^{j-t}
                         (\|u_j\|^2+\|m_j\|^2).                 \tag{200}
$$

Indeed the expected product is $T v_t$
at a review by summing the martingale
identity for $v_t$ in (192). Compute
private and public value by (199) and
conditional orthogonality of the innovations.
Reorder the geometrically bounded sums
to obtain (200). Alternatively the finite
recursions give these same limiting values.
At a realized demand (194)–(196) then
verify best responses at every contingency.
A longer deviation while holding the same
criterion can be truncated with a vanishing
geometric times polynomial remainder,
uniform over admissible moves. The
same voluntary equilibrium therefore
continues indefinitely, rather than just
approximating a collection of finite
outcomes. Each nonzero arrival gives
a strict realized gain in the currently
operative goal. A preparatory change has
a strict interim gain iff $m_t\ne0$.
A zero arrival need not buy anything.
This verification assumes enough precision
for the indicated computations, especially
when forecast errors become very small.

## A pathwise condition

Define the cumulative conditional variance

$$
           L_N=\sum_{t<N}\ell_t,\qquad
           \ell_t=\mathbb E[\|u_t-m_t\|^2\mid\mathcal H_t].
                                                                    \tag{201}
$$

For almost every history the following
dichotomy holds.

* If $L_\infty<\infty$, the review goals
  $v_t$ converge to a finite vector.
* If $L_\infty=\infty$, the review goals
  are unbounded in norm along a subsequence.

In particular with a finite limit the
**whole** sequence of installed weights,
including preparation slots, converges
iff $m_t\to0$. The extra condition follows
exactly from $w_t-v_t=-m_t$. If the
arrivals have unit norm, convergence of
the full sequence is impossible: the
negotiated change itself always has
length one. This is in the units of
(176), relative to an invariant private
good. Directions for public product
alone need a separate analysis.

**Proof.** Put $e_t=u_t-m_t$. These
increments of $v_t$ have zero conditional
mean and norm at most two. For a fixed
integer $k$, retain only increments
through times with $L_{t+1}\le k$,
an event known before the draw. The
sum over all dates of the expected
squared norms of retained increments
is at most $k$. The modified partial
sums converge almost surely. For
completeness, for any finite block
the probability of ever reaching
distance $\epsilon$ from its starting
sum is bounded by the sum of its
expected squared increments divided by
$\epsilon^2$. Stop adding at the first
such crossing and use orthogonality of
the stopped increments. The estimate
survives increasing the block's end
to infinity. Choose successive tail
starts with remaining expected square
sums at most $2^{-4j}$ and thresholds
$2^{-j}$. Summability of the crossing
probabilities gives the Cauchy property.
On $L_\infty\le k$ this process is
unchanged. Take a countable union.

Conversely stop after the first crossing
of $\|v_t\|>k$, with $k\ge\|v_0\|$.
The stopped process has norm bounded
by $k+2$. Consequently the expected
sum of conditional variances through
that crossing is finite by the same
orthogonality and monotone convergence.
On paths never crossing the bound
the entire sum in (201) must be finite
almost surely. Take the union over $k$.
This proves both directions without
assuming that demands at different
appointments are independent.

## The agent can buy its own side of the boundary

Take independent fair signs in one
division. At each date before observing
a new sign, the holder can commission
a public reading whose error variance
parameter $a$ is in $(0,1]$. Concretely
the reading is a sign equal to the
eventual demand sign with probability
$(1+\sqrt{1-a})/2$. Use independent
randomness each date. The forecast
$m_t$ is the displayed sign times
$\sqrt{1-a}$, and $\ell_t=a$ on
either signal. The normal on-site
orientation check at bargaining is still
exact.

Let a unit of sensing effort cost
$\kappa_t>0$ in private work, and let
effort $x\ge0$ permit $a=e^{-x}$.
Independent observations that remove
a constant fraction of remaining
forecast variance per effort unit
motivate this technology. The particular
accuracy curve and two-message experiment
are modeled assumptions. The effort
purchases only a forecast, without
control of the later customer. Keep
a private sensing reserve of at least
$T/2$ at every date, with unused work
convertible into private goods. No
extra authority is gained by spending.
Before seeing a signal all controller
goals have the same incentive to buy:
expected incremental payoff is

$$
                  \tfrac12 T(1-a)+\kappa_t\log a.               \tag{202}
$$

This follows from (196) or (200).
Later opportunities, payment streams
and forecast distributions are independent
of this choice, since the sign will be
revealed fully on arrival. Future sensing
costs and optimized gains do not depend
on earlier criteria. The new equilibrium
is verified by adding those common net
constants to the recursions and maximizing
(202) at the effort decision. The unique
optimum by strict concavity is

$$
                      a_t^*=\min(1,2\kappa_t/T).                \tag{203}
$$

The largest actual charge over any
price is $T/(2\mathrm e)$ by maximizing
$-\kappa_t\log(2\kappa_t/T)$ on the
active interval. The stated reserve
therefore suffices. Prices and information
are public and a sensor cannot be
turned off by the customer here. The
attempt to protect that customer's
outside option would change (202).

For $\kappa_t=\kappa(t+1)^{-\alpha}$
with $\kappa>0,\alpha>0$, review
preferences stabilize almost surely
iff $\alpha>1$, by (201). The controller
chooses increasingly accurate signals
in either regime. For $\alpha>1$ there
are almost surely only finitely many
wrong signs by summability of their
probabilities, each at most $a_t^*/2$.
On correct signs the residual change
is at most $a_t^*$. Thus in this example
even the sum of **absolute** review
changes is finite. On both sides each
new bargain still buys a unit change
and the forecast preparation eventually
approaches a unit change too.

For $0<\alpha\le1$, the review goals
reach arbitrarily high positive and
negative values almost surely. To see
both conclusions together, the process
$v_t-v_0$ exits any interval $(-b,c)$,
$b,c>0$, almost surely by (201).
At the exit its expectation is zero:
stop first at a deterministic date
or exit, then let that date grow using
the uniform overshoot bound two.
If $p$ is the probability of upper exit,
$0\le(c+2)p-b(1-p)$, so $p\ge b/(b+c+2)$.
Let $b$ tend to infinity for any fixed
$c$ and repeat for the opposite sign.
Countably many levels prove the claim.
A continuing series of cheaper and
better observations with vanishing
one-step variance is therefore consistent
with unlimited excursions to either
side of the old disagreement.

This is a capability comparison with
optimal sensing, not a general prediction
that forecasting technology will be
developed at a particular rate. At
$\alpha=1$ and below even very late
updates can be important in total.
At $\alpha>1$ stability concerns the
criteria carried **between** negotiations.
An observer seeing only the conditional
goals used during bargaining would still
record continuing radical movement.
