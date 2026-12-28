# How many agendas can one installation cover?

The two power assignments in [954](954-uncertainty-over-which-party-will-have-power.md)
can be replaced by a distribution of
advantages at the next meeting. Hold
the willingness to pay for restraining
a personal review fixed, and ask what
can be accomplished by a single pair
of entering weights before the next
advantage is known.

## A quadratic identity

Let $s=2\theta-1$ have any law on $[-1,1]$,
revealed at the same time as in 954.
From the affected appointment onward
assume (450) is attainable after personal
preparation, as in 954. It suffices to
vary the power lottery at **just this
appointment**, with the following
renewals returning to a fixed known
asymmetry. In particular the fair point
$s=0$ is admissible. For $D(s)=(21-s^2)/4$
and given $P,Q$, use

$$
        w_s=(3P+sQ)/D(s),\qquad
      e_s=P-w_s=\frac{(9-s^2)P-4sQ}{21-s^2}.                   \tag{485}
$$

The size $l>0$ is as in 954. At
$\|e_s\|\le l$ use $w_s$, otherwise
coordinate at expense $T'l^2$ and
effective total $P$. The loss from
the full bound, divided by $T'$, is

$$
   \mathbb E\big[
       \mathbf1_{\{\|e_s\|\le l\}}\,\|w_s-v\|^2+
       \mathbf1_{\{\|e_s\|>l\}}\,(\|P-v\|^2+l^2)\big].          \tag{486}
$$

For **exact** zero loss and $v\ne0$
the vector polynomial

$$
                   12P+4sQ-(21-s^2)v                           \tag{487}
$$

must vanish on the entire support,
and $\|P-v\|\le l$. Indeed all terms
in (486) are nonnegative and (487)
is continuous. These conditions also
suffice. Consequently:

* At a single nonzero power advantage
  use 951. With one fair agenda the
  condition is $3\|v\|/4\le l$.
* At two distinct advantages $s_1,s_2$
  exact service with no fee requires
  $$
       P=\tfrac{21+s_1s_2}{12}v,\qquad
       Q=-\tfrac{s_1+s_2}{4}v,\qquad
       \frac{9+s_1s_2}{12}\|v\|\le l .                          \tag{488}
  $$
  These are necessary and sufficient
  by factoring (487) as $(s-s_1)(s-s_2)v$.
  In particular these two incoming
  weights have the **same public direction**
  whenever this solution exists. One
  can be larger than the other, but
  $\|P\|>\|Q\|$. To be literally
  identical they require $s_1=-s_2$.
* At three or more support points zero
  loss is impossible since some coordinate
  of (487) has a nonzero quadratic term.

The conclusions require range for the
sufficient pairs, and hold with lotteries
before observing $s$. They are exact
constraints on a single vector pair, not
a limit to state-contingent commitments.
Even an arbitrarily small probability
on a third distinct agenda can defeat
exact service. Does it cost much?

## A quantitative gap and existence

For bounded ranges the infimum of (486)
is positive when the criterion for zero
loss fails. In fact for three or more
support points one does not need a bound
on $Q$. If a sequence had loss tending
to zero, the probability of costly
coordination would tend to zero and
$w_s\to v$ in probability. With $v$ fixed
and $\|e_s\|\le l$ on the other events,
$P$ stays bounded. Since the law has
positive mass where $|s|\ge\epsilon$
for some $\epsilon>0$, (485) bounds
$Q$ along the same sequence. Take a
convergent subsequence. The limiting
$w_s$ is identically $v$ on the support
and $\|P-v\|\le l$ in the limit, a
contradiction. This latter argument
also applies to two support points.
For one fair point $Q$ is irrelevant.

Under an atomless law (486) is continuous
in $P,Q$. At any parameters the equality
$\|e_s\|^2=l^2$ reduces to a polynomial
of degree at most four that cannot
vanish identically. Its leading and
constant coefficient conditions would
require respectively $\|P\|^2=l^2$ and
$81\|P\|^2=441 l^2$. Dominated convergence
therefore applies locally, giving attainment
on compact feasible sets. Under laws with
atoms, indifference selection at the
threshold can affect attainment. If
future owners are indifferent, selecting
whichever of their tied actions gives
smaller loss to the earlier pair makes
the integrand lower semicontinuous
by the two closed branch tests.
Fatou's inequality and compactness then
give attainment. This is a selection
with reference to earlier preferences,
not an incentive to adopt them. The
positive infimum argument in the preceding
paragraph works for either selection.

## When the shared service target is large

Fix $l$ and a unit direction $v_0$.
Set $v=r v_0$ and let $r\to\infty$ in
a family with enough range for the
candidates below. Write $p_*$ for the
largest probability of a single **nonzero**
advantage, zero if there is no such atom.
Then

$$
        \lim_{r\to\infty}
            \frac{\inf\text{ loss at }r v_0}{T'l^2}
                               =1-p_* .                         \tag{489}
$$

This uses the original loss, so the
normalizing denominator is the price
of suppressing preparation. With a
continuous law even a very well chosen
pair cannot save a fixed fraction of
that price as the target grows. A common
nonzero power assignment can be worth
designing for even when other possibilities
require revision of the plan.

For the upper bound, use $P=v$ and
choose $Q$ to give $w_{s_*}=v$ at a
maximizing nonzero atom, as in (477).
If none exists use $Q=0$. At every other
realization personal preparation either
loses at most $l^2$ in (486) or induces
coordination at that expense. Now take
any sequence within this cost bound up
to a vanishing error. In every state the
effective total is within $l$ of $P$.
Thus $\|P-v\|$ stays bounded by the
triangle inequality in mean square.
Pass to subsequences with $Q/r$ converging
to a finite vector or diverging in norm.
In the latter case $e_s$ diverges for
every fixed $s\ne0$ and also at $s=0$
by (485). In the former case, with
limit $q_*$, $e_s$ diverges except
possibly when

$$
                  q_*=\frac{9-s^2}{4s} v_0 .
$$

Again zero cannot qualify. The scalar
factor decreases strictly on each side
of zero, with opposite signs, so at
most one such advantage exists. The
probability of coordination has lower
limit at least $1-p_*$ by Fatou's
inequality. Since each purchase incurs
the full fee, this proves the lower bound
on every subsequence approaching the
lower limit, as required.

The comparison is conditional on the
target at a particular appointment.
It also applies after many previous
large cumulative additions. It does
not require the entire preceding market
to anticipate repeated uncertain priorities
every date, which would change the
personal preparation incentives. Under
any one of these laws, choosing $P=v$
and designing $Q$ for a given nonzero
advantage bounds loss by the probability
of **other** advantages times the fee.
Thus tiny contamination of an otherwise
exact mechanism can have a small cost
even when it destroys exact implementation.
