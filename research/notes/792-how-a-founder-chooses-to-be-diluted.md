# How a founder chooses to be diluted

Write $p_t$ for the criterion **before** bargaining
at date $t=0,1,\ldots$ and $j_t$ for that date's
new color. Take any active stationary solution of
[791](791-each-successor-chooses-another-color.md)
with $K>T$. Then the controller strictly prefers
the proposed change to declining at every date,
including with full knowledge of the entire
sequence. We analyze this case first. Retention
can also be rational, as the second example shows.

## The path

For every $n\ge1$ the solution (6) gives

$$
 \begin{aligned}
 p_n&=a^n p_0+b\sum_{k=0}^{n-1}a^{n-1-k}e_{j_k},
            &x_{n-1}&=R p_n,\\
 \langle p_i,p_n\rangle&=a^{n-i}\quad (0\le i\le n),
            &\|p_{n+1}-p_n\|^2&=2(1-a).
 \end{aligned}                                                  \tag{7}
$$

Substitute repeatedly, using orthogonality of
every new end to the entire history. Every prior
positive interest remains strictly positive after
each finite number of steps. Its marginal value
for a new unit of effective product falls even
when it keeps receiving its allocation. All the
ends still compete on the *same* scarce line.
The new term takes fraction $b^2$ of each current
plant's material, reducing all earlier material
shares by the factor $a^2$. There is no retirement
rule on any old concern.

For $0<a<1$ these preferences have no subsequence
converging in norm. Even consecutive terms are
separated, and nonconsecutive ones are farther
apart. They converge weakly to zero on the space
of square summable vectors. To see this, approximate
a fixed test vector by a finite list. Every fixed
coordinate goes to zero and the tail inner product
is uniformly bounded by the norm of the omitted
coordinates. Thus **no normalized limiting objective
of this kind** describes the path. There is
increasing inclusion in support, disappearance
of the influence of any fixed finite group, and
perpetual turnover of the most recent priorities.
These statements concern one decision lineage.
They involve no copying or reproductive selection.

## Three questions about consent

**At the start.** If $K=K^*>T$, the original
holder would authorize the entire sequence in
advance even with full control over feasible
future production plans subject to supplier
participation, since 790 bounds them all. The
bound uses the same release opportunities and
the same outside options for suppliers. This
conclusion will change if a binding lottery over
release is introduced. At a lower active root
the holder gains relative to withdrawal in
that equilibrium but can prefer a different
anticipated sequence.

**Veto while leaving the installed criterion in
place.** From the start of date $n$, a holder
from date $i\le n$ assigns the ongoing plan
remaining value $a^{n-i}K$. This uses the
same orientation of all old interests in (7)
and sums their actual outputs. Withdrawing
just once and returning to this market and
forecast next date gives that earlier holder
$a^{n-i}(1+\delta K)$. So every old self,
*if given just this comparison*, strictly favors
the next change. Going back to the start of
date $i$, the decomposition of its welfare
through the end of date $n-1$ is

$$
      \sum_{s=0}^{n-i-1}\delta^s R a^{s+1}
           +\delta^{n-i} a^{n-i} K=K .                          \tag{8}
$$

The controller gains from the deals on the way
to being displaced. It need never approve its
displacement for free.

**Retaking control.** If instead it could freely
recover its original authority after the earlier
inputs had become sunk, it could always secure
$T$ from then on by producing to its own criterion
forever. For $a^{n-i}K<T$ this strictly beats the
remaining sequence in the old evaluation.
It could even begin the stationary sequence
again from $p_i$ for $K$. None of the earlier
holders has that power under the actual
installation. Granting a known future return
right would change past suppliers' willingness
to contribute. These are distinct comparisons
even with the very same forecast. The difference
does not require mistaken foresight or inconsistent
time discounting.

## A large voluntary change at every appointment

Let $\delta=1/2$, $R=3$, $h=24/7$. Then
$T=2$, $h^2=576/49<12=h_c^2$, and the unique
scalar value is $K=18/7$. We have

$$
                      a=3/5,\qquad b=4/5 .
$$

Blue was the sole initial active priority. After
the first revision it receives $9(3/5)^2=3.24$
material units. The new color receives 5.76.
When another supplier enters, the material
shares become .1296 for blue, .2304 for the
first addition and .64 for the second. The
former supplier still receives its color despite
having no claim, no control of a present input
and no opportunity to object. The two new
suppliers are identical in cost and in the
type of return they require.

At every date the pre-change holder receives
$18/7$ in effective units, compared with $16/7$
on withdrawal followed by a fresh opportunity,
and 2 on permanent self-production. Each
supplier expects $12/5$ now and $36/35$ in
discounted later delivery. Removing future
delivery would lose the input. **Already at
the next date** the original blue holder
values remaining delivery at $54/35<2$,
despite having strictly favored the change
with correct foresight. It would favor another
agreement over veto under the existing red-blue
criterion. Giving it an option to restore
exclusive blue for free is quite different.

## A strong tool needs a market for future compromises

Now take $\delta=1/2$, $R=5$ and $h=\sqrt{33}$.
The quantity $h_c^2$ is 32 and $h_m^2$ is
$100/3$. The three continuation values are
$2,8/3,4$. The first retains the original
goal and withholds every input. The higher
two make the changes in (7) every period,
with respective retention factors $8/19$
and $4/7$. The new color takes **less**
material share at the highest value since
it can also count on more discounted product
later. The share of dates with actual
amendments is the same at the two active
solutions.

At the inactive forecast even an offer
giving all current and future production
to the supplier can cover its costs, since
$5+.5(2)=6>\sqrt{33}$. But the best trade
leaves the controller $\sqrt3<2$. In the
higher continuation the same technology
supports old value 4 against withdrawal
for 3. The controller's choice of whether to
adopt is strict at all three forecasts.
Only the responder is indifferent on the
accepted terms. These are predictions under
different consistent expectations, not
frequencies of different beliefs. A pure
change of the present proposal with the
other forecast held fixed does not implement
the more lucrative continuation.
