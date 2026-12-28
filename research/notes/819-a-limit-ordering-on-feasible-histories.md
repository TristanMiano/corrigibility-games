# A limit ordering on feasible histories

Uniform convergence on the unit ball is only
one way for terminal preferences to stabilize.
In [818](818-when-a-growing-list-of-values-stabilizes.md)
all older colors retain their relative priority.
One can ask for a single ordering of **histories**
that preserves these settled comparisons.
This question is different from whether
installing that ordering would induce the
same agreements.

## Retain a fixed scale for blue

Fix a deterministic path of arrivals and
positive capacities $D_t$, with
$\sum_t\delta^t D_t<\infty$. At date $t$
allow all introduced designs including
the present one, as in 814, and no later
designs. Use the common domain of physical
histories with $\|x_t\|_r\le D_t$, including
unused capacity, ignoring the negotiation
needed to obtain those capacities. It can
also be a domain using independent capacities
at every site. Hold private income fixed.
Let $p_n$ be the preference of 818 after
$n$ dates. For numerical comparisons rescale
the **whole** utility by the reciprocal of
the remaining coefficient of $p_0$,

$$
          c_n=A_{0,n}^{-(r-1)},\qquad
          d^{(n)}=c_n p_n.                                     \tag{83}
$$

The new scale leaves all current lottery
preferences unchanged. It does not keep
the relative importance of private income
fixed across different negotiations.
We compare product on its own here.
On old coordinates $d^{(n+1)}$ agrees
exactly with $d^{(n)}$. They are truncations
of a fixed list $d$, with the new coordinate
at date $t$ equal to $c_{t+1} b_t^{r-1}$.
An omitted coordinate at a refusal has
weight zero. Include all initial coordinates
of $p_0$. The dual norm on the set then
available is $c_{t+1}$.

Define the series

$$
                     J=\sum_{t\ge0}\delta^t D_t c_{t+1}.        \tag{84}
$$

**If $J<\infty$**, the scaled scores converge
uniformly on all these histories and lotteries
to the bounded linear product evaluation

$$
                     \sum_{t\ge0}\delta^t\langle d,x_t\rangle.
                                                                    \tag{85}
$$

Through date $n-1$ the scores are identical
to (85). Later omitted terms are nonnegative
and bounded in sum by the tail of (84).
This proves uniform convergence, so every
strict comparison in (85) eventually has
that same sign. One can have $J<\infty$
even though $c_n\to\infty$ and no normalized
preference limit exists in 818. Discounting
and late physical access then control the
growth of the scaled weights.

**If $J=\infty$**, along a feasible physical
history the scaled scores can grow without
bound. Use $D_t v_{t+1}$ at each date.
Every finite truncation of (84) is obtained
on its prefix once those interests are
included. In fact one can find two common
histories whose ranking switches infinitely
often with **unbounded margins** on this scale.
Use successive finite blocks of dates,
assigning $D_t v_{t+1}$ to just the first
history on odd blocks, just the second on
even blocks. Leave zero product to both in
the gaps. A block can make its contribution
to (84) exceed all preceding contributions
by any prescribed amount, since every tail
diverges. At the end $n$ of each block,
future assignments can still change the
comparison at the older criterion $d^{(n)}$.
Before starting the next block, leave a gap
so long that
$c_n\sum_{t\text{ after gap}}\delta^t D_t<1$.
This suffices since the two histories never
both produce on the same date. Make the
successive block margins grow beyond the
block number plus one. The claimed rankings
follow even after all later material is
included.

When $p_0$ is blue, (85) is also forced up
to scale by requiring an additive discounted
criterion with fixed color weights matching
all the eventual finite-color lottery rankings.
On any finite set containing blue, comparing
small amounts at a common accessible date
pins down each substitution rate against
blue by indifference, including zero weights.
In the divergent case no such extension
gives a finite value on **every** feasible
history. This concerns the additive
representation with those fixed weights,
not all possible preferences over infinite
histories.

## Exact ties, and a connection with bargaining sensitivity

Even when (85) exists and even when the
normalized vectors converge, it is too
strong to require stabilization of **all**
weak orderings including ties on the full
infinite domain. Suppose there are infinitely
many additions. At the $k$th such date $t_k$
the new color alone can deliver a positive
scaled amount
$z_k=\delta^{t_k}D_{t_k}d_{j_{t_k}}$.
Choose $\epsilon_k>0$ tending to zero with
$\epsilon_k<\min(z_k,z_{k+1},2^{-k})/3$,
and put $\epsilon_0=0$. At that date give
a scaled contribution of
$\epsilon_{k-1}+\epsilon_k$ solely on that
new color to one of two histories, alternating
the recipient. This is feasible by the
two consecutive bounds. The difference
evaluated immediately after the $k$th
addition is $(-1)^{k+1}\epsilon_k$, since
all subsequent new colors still have zero
weight. In the limiting score the histories
tie. Every new preference reverses this
particular ranking, with vanishing margins.

The series (84) has an economic interpretation.
For a deterministic sequence in (77),
the derivative of the selected trade branch
in the next value is $\delta/a_t^{r-1}$,
and for refusal it is $\delta$ when
$a_t=1$. Use the derivative of the selected
branch on ties. A product of these derivatives
through date $t$ is exactly
$\delta^{t+1}c_{t+1}$. Multiplication by
$D_t/\delta$ gives that term of (84).
Sensitivity of today's payout to additional
downstream service and the growth of the
fixed substitution rates are linked. In
the quadratic constant market at the upper
separated solution, $\delta/a<1$, so a bounded
history score exists even as the founder's
weight disappears. At the higher-expense
tangency in 795, $\delta/a=1$, and at the
distinct lower active root $\delta/a>1$.
Both give divergent (84) for constant
positive radii.

## Installing the limit can invalidate the participation calculation

Use the separated stationary active example
of 792 with the expanding catalog of 814.
Let the undiluted list (83) itself be the
one installed objective for all remaining
dates. It is well-defined by (84) at $D_t=R$.
Assume opportunities following a withdrawal
do not condition on how the independent
line was assigned that day. In particular
one can choose the current allocation and
the future criterion separately at a failed
meeting, with a Markov continuation that
uses only the date, available designs and
operative goal. Give the installed holder
personal control at this conversion.

The current independent optimum at a failed
meeting points along $v_{t+1}$ by (68). The
supplier obtains at least $b>0$ on its new
color if it withholds. Under the very path
of allocations giving the founder $K^*$,
it would get exactly $h$ in all if it
released, **before** deducting $h$, by
793. It will withhold. Thus in this comparison
the permanent ordering matching all eventual
finite comparisons cannot implement that
path. Changing the terms to overpay it
can restore participation only by foregoing
the optimum under the pure release bound.
By contrast (50) can realize the optimum
since the supplier's prospect after withholding
is different. The same projected product
trajectory has different strategic consequences
under different ways of representing it
as a standing objective.
