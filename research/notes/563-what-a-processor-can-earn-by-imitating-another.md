# What a processor can earn by imitating another

The [two-site calculation](562-when-the-common-offer-loses-a-local-job.md)
uses downward deviations. The ordinary auction problem has
constraints in both directions. Which ones must a supplier respect
when a customer can **also** choose how to resell the license?
This note gives the exact licensing problem for any finite
distribution over successful local changes, in a fixed operating
environment. It gives a way to price deliberate changes of the
offer space. It does not posit that arbitrary office software can
be recognized and checked.

## A single customer with flexible retail prices

Use any finite set $N$ of sites assigned to R before its private
messages. Keep local notation $M_i,C_i,q_i,\beta_i,b_i,\eta_i$
from 557 and 560. Use $\eta_i=b_i-\beta_i\ge0$, $\eta_i<C_i$,
$\beta_i>0$, $\lambda_i\ge k_i$, and no second slot on this
set. An alternative processor can still get jobs **instead**,
before committing these ports. Assume a common holder who
knows its working set $A\subseteq N$ and evaluates money plus
$b_i$ per use for $i\in A$. The prior $\pi$ may be correlated.
First take full support, and no read other than messages initiated
by the buyer. Conditional on its state R can choose its own best
response to one committed offer. A privately chosen restoration
or any further **undetectable** revision with strictly positive
expense cannot improve on this best response. A revision changing
what can be promised publicly before the offer is another game.
The menu can use any imitable sequence of messages and public
draws terminating in fees and nonnegative per-job royalties.
Every chosen assignment fixes those amounts before **any** retail
choices or demand. The holder has no other constraints on its
retail choices, no requirement to produce at a loss, and no more
imitation-relevant messages after those prices. At a fee tie
or a tie between entries use the indicated voluntary selection.
Assume a signing account sufficient for $\sum_i(M_i+b_i)$ and
operating reserves for all tariffs selected. The likelihood of
a retail opportunity is known. R and O have no other interest
in the distribution of prices. All returned money in this note
is net of licensing charges but measured before original
commissioning bills. Costs of opening the negotiation can be
subtracted separately. A finite table of outcomes with public
randomization is available, as in 562. The number of entries,
computational cost and required randomization accuracy matter
for a larger plant.

## An exact program

Put $s_i=q_i(C_i-k_i+\lambda_i)$ and
$D_i=M_i-k_i+\lambda_i+b_i$. There are two increments in R's
valuations,
$$
 v_i=q_i b_i,\qquad
 h_i=M_i+b_i-q_i C_i=v_i+(1-q_i)\eta_i .
$$
Here $h_i$ is the **largest** increment. It is distinct from the
user's gain $q_i(H_i-L_i)$ denoted by $h$ in 532.
For $i\notin A$ let $x_i(A)$ be the probability of selective
availability of job $i$ given $A$, before local demand.
Let $U(A)$ be the current expected value to R with true set $A$.

The maximum current payoff of O is exactly the maximum of
$$
 \sum_A\pi_A\left[
   \sum_{i\in A}D_i+\sum_{i\notin A}s_i x_i(A)-U(A)
 \right] \tag{49}
$$
over $0\le x_i(A)\le1$, $U(A)\ge0$, $U(\varnothing)=0$ and
$$
 U(A)\ \ge\ U(B)+
 \sum_{i\in A\setminus B}v_i x_i(B)
 -\sum_{i\in B\setminus A} h_i,\qquad A,B\subseteq N . \tag{50}
$$
The optimum admits a menu with at most one entry per possible
working set besides outright refusal. All true working interests
are served for both user demand levels in that menu.

**Necessity and normalization.** Copy the entire strategy that
led to an entry under $B$, retaining the option to choose prices
optimally. Before its fixed fee, a monetary license at royalty $w$
has value $Q_0=\max\{q(C-w),0\}$, since $\beta>0$. With the
interest it has value
$$
 Q_1=\max\{M+b-w,q(C+b-w),0\}.
$$
On any sale by the monetary operator, $Q_1-Q_0\ge qb$.
Even when there is no sale this difference is nonnegative.
On a working license $Q_1-Q_0\le h$. Indeed for $w\le C$
the two positive differences are $h-(1-q)w$ and $v$,
and for $w>C$ only selective service can be attractive, giving
at most $v$. A missing license contributes zero. Since all fee
and royalty commitments can be copied, (50) follows, including
for incomparable sets. The gross bounds used in 562 give (49)
as an upper bound. In particular
$D_i-q_i(C_i-k_i+\lambda_i+b_i)
=(1-q_i)(\eta_i+\lambda_i-k_i)\ge0$.
If $U(\varnothing)>0$, subtract it everywhere to improve the
program, preserving participation by the constraints against
the empty set. It therefore suffices to optimize at zero.
**Implementation.** Take any feasible normalized vector.
For report $B$, award every $i\in B$ at zero royalty, and each
$i\notin B$ with probability $x_i(B)$ at royalty $C_i$.
Charge one fixed fee
$$
 F(B)=\sum_{i\in B}(M_i+b_i)-U(B).
$$
Imitating $B$ at the empty set in (50) gives
$U(B)\le\sum_{i\in B}h_i$. Thus $F(B)\ge\sum_{i\in B}q_i C_i$
and it meets the assumed aggregate cap. For an awarded
zero-royalty job a working type pools and a monetary one selects,
with gross difference exactly $h_i$. For a job at royalty $C_i$
the monetary type selects on the usual zero-margin tie and
the working type also selects, with difference exactly $v_i$.
Consequently the right side of (50) is the **actual** return
from choosing $B$ when the true type is $A$. Truthful acceptance
is optimal for every type. The gross bounds are attained on
every job on the selected path, proving (49). The normalized
feasible region is closed and bounded, and contains, for example,
the zero vector $U=x=0$. Thus a maximizing vector exists. The
same construction applies to zero-probability types using their
best menu continuations. One can add these as duplicate actions
with their actual utilities and lower-type allocations inferred
from the chosen actions before applying the construction.

This reduction is an allocation statement as well. Normalizing
rents and replacing tariffs attains at least the former objective.
When $\eta_i+\lambda_i>k_i$ for every offered site, equality in
a positive-probability state requires pooling on each of its
working entries. Otherwise total user receipts, high-price
service and any indifference over working service require
a separate check. The projection is for continuations where a
single actor actually uses each current preference. A monetary
recall decision taken before that choice still requires its own
test as in 559.

## Comparison with ordinary two-value sales

In the single-buyer formulation of [Daskalakis, Deckelbaum and
Tzamos, §2 and §3.1](https://arxiv.org/pdf/1211.1703v2#page=8)
(L181), one puts the difference of two value vectors against
the allocation of the imitated type. For comparison let a buyer
have low value $s_i$ and high value $s_i+v_i$. One can always
raise the allocation of an item at its high report to 1.
The reported type's utility can be held fixed by adjusting the
payment, and the incentive to imitate that report only weakens
for types low on that item. Thus at $h_i=v_i$ the ordinary
binary additive problem is exactly (49)–(50) up to the constant
$\sum_i\Pr(i\in A)(D_i-s_i-v_i)$ in the objective. This
observation needs no independence and follows from the displayed
incentive constraints. A binding change in $h_i$ would instead
relax the price comparison **only for a downward error in the
actual set relative to the purchased entry**. It reflects the
ability to change the resale price as well as the license.
