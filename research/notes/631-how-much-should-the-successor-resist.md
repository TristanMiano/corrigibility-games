# How much should the successor resist?

In [628](628-what-one-holder-wants-the-next-to-keep.md)
each holder cares directly about the first change of
its own goal. Suppose a holder also cares about the
frequency with which **its successors** change their
goals. They can still reconsider. Now ordinary work
may be available for a small extra cost each season.
We give a condition under which each current holder
can arrange its best continuation upon a change,
and its successors will want to maintain that
arrangement while facing fresh offers.

## Two costs on a path

Keep the production and information of
[627](627-a-willingness-chosen-again-at-every-appointment.md).
Let $N$ be the discounted number of future genuine
changes of this owner, including an opening and
an end change in the same season if both occur.
Let $D$ be the discounted indicator of the **first**
such event, zero if there is none. The additional
terms in a holder's utility are

$$
                         -wD-l(N-D).                             \tag{56}
$$

All $0\le w\le\bar W,\ 0\le l\le\bar L$ are
available. In particular a holder can value
only the next change, $l=0$, all future changes
the same, $w=l$, or stability more after the
next change than now. A simple motivation for
the last case is a founder seeking a durable
**settlement**, willing to reorganize to get
there. It can dislike further disruptions even
to a successor. These are preferences on the
actual record, not real work expenditures. The
real costs still enter through product. Holdings
that differ only in $l$ can reverse a ranking
between histories with a common first and a
different second change, holding the quantity
awarded to the same client fixed. Use a lottery
if necessary to vary the incremental penalty
within a small available product difference.
There is no mechanical force making a successor
continue to count a predecessor's $l$.

Suppose the first change occurs now. In the
current evaluation it incurs $w$. **All** later
changes, including another in this season, then
cost $l$ each to this evaluator. Thus the old
criterion values future continuations by product
less $l$ per change. It retains any still-relevant
client interest, which here settles at the
current conversion. The next actual criterion
may instead have any two costs $w',l'$.

Allow an ordinary protected order with extra
cost $0\le d\le M$. For the unchanged controls
include both direct assignments and managers
with authority through production, each priced
at the cheapest available real extra work for
that service. If no such purchase gives positive
surplus set $d=M$. Fitting it must leave the
reserved end slot available for a separate
choice of future standard. The extra charge
includes the work of making this possible.
The equipment in 619 could use less of its
job stock to secure a simpler order. To serve
a general client as cheaply as the goal write
set $d=0$. A single order giving standing
authority over **all** future sites is considered
separately. A current protected order can be
chosen in every season.

## A family of one-season bounds

Use $a(t),q(t),B(t)$ in (44). For each value
of the continuing concern $l$ compute

$$
 \begin{aligned}
    b_l&=\max\left\{a(d),\ \max_{0\le t\le d}
                       [B(t)-lq(t)]\right\},\\
    \Phi_l&=\frac{b_l}{1-\beta}.                                 \tag{57}
 \end{aligned}
$$

The first choice is ordinary work. The second
is a new client goal at effective threshold $t$.
At $t=d$ we use the selection of an actual
change at a tie when that candidate wins. If
one chooses different tie resolutions the
corresponding maximum may only be approached.

To see why (57) is the right **upper bound**
on a predecessor's continuation, take a
stationary equilibrium with the stated information.
At a failed negotiation any current holder can
make the best solitary change in its appointment.
In comparing a new client goal to that fallback
its required product is a nonnegative threshold
$t$ independent of $x$. This follows exactly as
in (46) with the supremum of future product less
the holder's continuing charge in place of $P$.
If that best successor would already be in place,
keeping is available. Its actual utility at the
next opening could differ from the continuing
valuation by at most one first-rate adjustment
$w-l$ in absolute value. In particular the
gain of counting all changes at $l$ instead of
using (56) is at most $w$. Discounting it cannot
justify a fictitious identical write. This
establishes the fallback comparison even then.

As in 628 the proposer wants to secure the
largest available continuation on a genuine
agreement. On an ordinary assignment the end
choice remains the same as on refusal. Thus the
proposer surplus is $[x-\min(t,d)]_+$. With
$t<d$ the expected physical product to the
owner from the season is $B(t)$ and a joint
change occurs with probability $q(t)$. With
$t>d$ the product is $a(d)$ and no joint
change occurs. At $t=d$ search is the same
under either implementation. On every sale
choosing the goal instead of the order saves
$d$ in physical product for the owner and
incurs one change, a difference of $d-l$
for the predecessor. This holds for either
proposer. Even mixing by job cannot beat the
better of the two entries in (57).

Solitary end changes and opening changes cost
additional nonnegative amounts in the predecessor's
evaluation. A season operating at any standard
therefore yields at most $b_l$ to that evaluator
in expectation before search. Sum the discounted
conditional bounds over seasons, or truncate
and bound the remaining tail. The ceiling
$\Phi_l$ holds before an opening and just after
one. It also applies to a deviating choice of
which state to enter at such a date, given the
specified responses in those states. This is
an incentive bound within the appointment game.
A different game allowing arbitrary earlier
orders to investors need not have the same
one-season menu.

## Reaching the bound and keeping the next holder's consent

Suppose the menu has $\bar W>d$ and, for every
$l$ where ordinary work is strictly below $b_l$,
there is a maximizing $t_l$ in (57) for which

$$
   w_l=t_l+\frac{\beta}{1-\beta}
                      (t_l-l)q(t_l)\in[0,\bar W].               \tag{58}
$$

This is an implementability test on actual goals.
Use the same test if selecting a genuine maximizer
at a tie with ordinary work. A choice with $t_l<l$
may require **less** initial resistance than its
effective threshold. In particular (58) can
fail at the lower end of the available range.

**Continuing design.** There is a stationary
equilibrium in which an incumbent changing with
continuing charge $l$ can reach a continuation
worth $\Phi_l$ to it, and does. On a genuine
maximizer choose the new goal with $(w_l,l)$.
On an ordinary maximizer use any available
$(w_o,l)$ with $w_o>d$. These holders keep
their standards at future openings. The
former negotiates genuine changes at rate
$q(t_l)$ with the corresponding client goal
and again chooses $(w_l,l)$ on every new
agreement. The latter keeps the same goal,
using ordinary assignment at rate $q(d)$.
When $q(d)=0$ this can be indefinite abstention
from all new trades. There is no need to
induce a first change just to make use of the
ordinary alternative if the existing criterion
already selects it.

**Proof.** For every current $(w,l)$ solve for
its actual opening utility $V$ using

$$
 \begin{aligned}
   D_0&=\max\{\beta V,\beta\Phi_l-w\},\qquad
   t=w+D_0-\beta\Phi_l,\\
   V&=\max\{\Phi_l-w-c,\ D_0+a(\min(t,d))\}.                     \tag{59}
 \end{aligned}
$$

Here $D_0$ denotes the fallback **value**, not
the count indicator $D$ in (56). The right side
minus $V$ is again continuous and strictly
decreasing with the same limits as in 628.
The first branch charges $w$ on the opening
change and evaluates the target starting with
**this season**, hence including $l$ on any
further change this season. At the end, any
solitary adjustment or actual productive change
looks forward to the following season. If a
mandate is used the end choice remains available.

On the genuine target put $t=t_l$ and
$V=a(t_l)/(1-\beta)$. Equation (58) gives
$D_0=\beta V$. The gain from changing at the
opening is

$$
          b_l-a(t_l)-t_l-c
        =-t_l(1-q(t_l))-lq(t_l)-c<0 .                            \tag{60}
$$

Thus it keeps. At the end after a miss it can
keep, strictly when $t_l>0$. If $t_l=d$ select
the genuine split on positive jobs. With these
choices each new season yields the preceding
criterion exactly $B(t_l)-lq(t_l)=b_l$ on
average. For the ordinary target take
$V=\Phi_l=a(d)/(1-\beta)$, $t=w_o>d$. It
keeps its coefficient at both opportunities.
There is no change and the owner gets $a(d)$
per season. This proves the promised continuation
values on the targets. At a tie one can select
ordinary or genuine whenever their respective
tests fit. For definiteness one can select
ordinary at an outer tie and otherwise use
the least feasible maximizing $t_l$. Measurability
follows by minimizing over compact sections
defined by continuous equalities and inequalities.
For example the set admitting a maximizing
feasible $t$ up to any fixed bound is the
projection of a compact set on a bounded
parameter domain.

Prescribe the corresponding target on a joint
change, a voluntary solitary change or an
opening change, and use the best branches in
(59), keeping on a tie. Offer the best immediate
split as in 628 using $\min(t,d)$ and the
appropriate implementation. On any new target
the higher earlier value of future product less
the incumbent's $l$ cannot be improved by a
different standard. Indeed under the constructed
behavior, every season at every state satisfies
the component bound (57), including those after
an unexpected opening choice. This upper bound
uses the **evaluating** $l$, which need not be
the new holder's own continuing charge. It
covers an arbitrary sequence of subsequent
selected standards, not just proposals preserving
$l$ mechanically. The proposed continuations
attain it. The worker gets its maximal receipt
as proposer when it secures this same value for
the owner. Changing to an identical criterion
is never needed in (59) since a target strictly
keeps at the opening and weakly keeps on a miss.

Before a first change the acting criterion
uses (59) after any retention. After it, future
play is evaluated by the preceding holder
net of its $l$ at each subsequent change. These
are the actual payoffs along the specified
continuations. Truncation as in 628 now uses
the bound of two charges per remaining season
and the bounded coefficients. This verifies
optimality through the first change for each
successive decision maker. The physical attack
option is no better than peaceful withdrawal
before a sale, with the same outside appointment.
After authorization any current charges are
sunk and the active client cap is optimally
implemented. This completes the construction.

It is an existence and payoff result, not
uniqueness across stationary equilibria with
heterogeneous attitudes toward subsequent
changes. The supremum before a possible opening
decision and the supremum just after that
decision need no longer be achieved by types
whose interests coincide with a particular
old holder's $l$. We verified both directly for
the targets.
