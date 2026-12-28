# When a growing list of values stabilizes

Take the actual negotiated installation in
[817](817-a-family-of-changing-production-frontiers.md)
and follow any public history. For this
calculation it suffices to have a sequence
of additions on distinct new coordinates,
whether the size is chosen by a controller,
a supplier, or by random proposal roles.
Let $v_t$ be the current direction at
opening $t$, with $p_t=p(v_t)$, and let

$$
 \begin{aligned}
   s_t&=b_t^r,\qquad a_t=(1-s_t)^{1/r}>0,\\
   A_{m,n}&=\prod_{t=m}^{n-1} a_t\qquad (0\le m\le n).
 \end{aligned}                                                  \tag{80}
$$

The new color's share of actual material on
a full line is $s_t$. Take it to be zero on
a refusal. This is a share **conditional on
the end negotiated**, not the probability of
meeting someone. In the controller case
(78) it is precisely the $r$th power of the
cost-to-service ratio on a selected input,
and zero on refusal. Selection is governed
by (79) and the tie rule.

## Exact retention and a dichotomy

The old and new terms remain on disjoint
coordinates. Iteration gives

$$
 \begin{aligned}
   v_n &= A_{m,n}v_m+
          \sum_{t=m}^{n-1} b_t A_{t+1,n} e_{j_t},\\
   \langle p_m,v_n\rangle&=A_{m,n},&
   \langle p_n,v_m\rangle&=A_{m,n}^{r-1},\\
   \|v_n-v_m\|_r^r
       &=(1-A_{m,n})^r+1-A_{m,n}^r,\\
   \|p_n-p_m\|_{r'}^{r'}
       &=(1-A_{m,n}^{r-1})^{r'}+1-A_{m,n}^r .                   \tag{81}
 \end{aligned}
$$

In particular the total variation distance
between the **two distributions of material
shares** $(v_{n,i}^r)_i$ and $(v_{m,i}^r)_i$
is exactly $1-A_{m,n}^r$, by summing their
absolute differences and halving. Each old
share is multiplied by $A_{m,n}^r$ and the
rest goes to new uses. The two middle evaluations
in (81) quantify the disagreement on the
same two feasible normalized bundles even
when the old contributors have long since
left. The old holder prefers the old bundle
by $1-A_{m,n}$ and the new holder prefers the
new by $1-A_{m,n}^{r-1}$.

1. If $\sum_t s_t<\infty$, the objectives
   converge in their dual norm to a normalized
   composite. Every positive old interest
   retains a strictly positive limiting weight.
   There can be infinitely many genuine, mutually
   approved additions. This is a stable
   composite in the sense of **uniform service
   rankings in value** on the unit ball, not
   necessarily an eventual halt to revision.
2. If $\sum_t s_t=\infty$, every fixed
   finite group's share and normalized weights
   tend to zero. The directions and preferences
   tend weakly to zero in their respective
   spaces, with no norm-converging subsequence.
   This holds even if every individual step
   becomes small. There is no positive
   normalized limiting mixture in those spaces.
   There are infinitely many changes above
   some fixed size exactly when
   $\limsup_t s_t>0$.

For proof, $A_{0,n}^r$ is the product of
$1-s_t$. For $s\le1/2$,
$s\le-\log(1-s)\le2s$, and each larger $s$
adds at least $\log 2$ to the logarithmic
loss. This gives a positive limiting product
exactly in the summable case. There (81)
gives the Cauchy property in both complete
spaces, since $A_{m,n}\to1$ uniformly in
$n\ge m$ as $m$ increases. Find the limiting
weights by letting $n\to\infty$ in the
coordinate formula. In the divergent case
every coordinate tends to zero. Finite
approximation of any test vector and Hölder's
inequality prove weak convergence. A strong
limit of any subsequence would have every
coordinate zero but norm one, which is
impossible. The one-step formulas show
exactly when large changes recur.

There is a further distinction even among
converging histories. The sum of distances
$\sum_t\|p_{t+1}-p_t\|_{r'}$ is finite iff
$\sum_t s_t^{1/r'}<\infty$. Indeed
$1-a_t^{r-1}=1-(1-s_t)^{1/r'}\le s_t$,
so the distance lies between $s_t^{1/r'}$
and $2^{1/r'}s_t^{1/r'}$. A path can have
infinite total variation in its normalized
preference vectors even as its tail becomes
arbitrarily close to a definite composite.
The mere count of amendments cannot separate
these outcomes.

## Remaining welfare in every earlier criterion

At actual opening $n$ in the controller
equilibrium of 817, with the public history
through today's state observed, each earlier
holder $m\le n$ values continued product at

$$
       K_{s(n)} A_{m,n}.
$$

Withdrawal for this date alone at the installed
criterion would give it $B_{s(n)}(K) A_{m,n}$.
Thus every old evaluation agrees on this
particular sign, even for an amendment that
will halve the remaining share of each old
use. Approval compares actual production,
including all the changes still to come.
An earlier supplier entering at $t<n$ counts
$K_{s(n)} b_t A_{t+1,n}$ for the remaining
value of its color. The current weight on
any prior color and the welfare in an earlier
criterion are different quantities.

More explicitly put $D_i=R_{s(i)}$ or
$A_{s(i)}$ according to the actual operating
decision. At opening $m$ the decomposition
of its anticipated product through opening
$n$ is

$$
 K_{s(m)}
   =\mathbb E_m\left[
          \sum_{i=m}^{n-1}\delta^{i-m} D_i A_{m,i+1}
          +\delta^{n-m} K_{s(n)} A_{m,n}\right] .               \tag{82}
$$

This follows from (81) and conditional
expectation, and the last term goes to zero
in expectation by (76). Original-agent
accounting uses $m=0$, not the values most
recently installed. With bounded capacities
and a uniform bound on $K_s$, divergent
shares force the undiscounted **remaining**
product score of each past criterion to
zero. With growing capacities, even an
old weight falling to zero is consistent
with a rising absolute flow to that very
interest. With an initial blue holder the
flow at date $i$ is $D_i A_{0,i+1}$ in
effective product and $D_i^r A_{0,i+1}^r$
in material units.

## A distinction from order stability

Fix any two products involving only a
given finite set of known colors. Once all
these colors have been considered, a later
addition elsewhere rescales all their weights
by the same positive factor. The ranking
of these two products will **never change
again** on this path. This holds also for
lotteries and streams of those products with
the same other income and expected discounted
quantities. Every step can be genuine and
large on its own pair of alternatives, every
finite set can eventually have fixed relative
rankings, and a limiting normalized mixture
can still fail to exist. We next test this
distinction over the full space of feasible
histories, including arbitrarily late products.
