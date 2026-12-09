# Who gets to name a coalition?

**E11, formation II.** A small mixed opportunity can break a governing monopoly when it is the human turn to name a partner. A time limit can restore the monopoly while **increasing** human receipts. Here is an exact comparison with the [unblocked filing set](367-what-the-peers-can-keep-and-what-two-rivals-must-offer.md).

## One early offer with room for one more

Assume (1) of 367, free division of the funded totals and the same available operations. Charge preparation of both rounds to the opening budget. A prepared slot gives first access to the filing channel. A second window survives rejection with probability $\lambda\in[0,1]$, publicly known. Missing it leaves the contested default. If it survives, there is still time for the same production. This is a random closing date, not depreciation of output on every branch.

1. Founder $i$ can table a whole agreement, one requiring only $j$'s assent, one requiring only $k$'s assent or stand down. A whole agreement can designate any governing group. A bilateral offer can use a voluntary outsider response on the specified terms but cannot command an outside asset.
2. Required recipients decide in public sequence. A refusal by any ends the offer. On failure or withdrawal, the other two can use the second window. The first founder has used its appointment. This matters. An institution allowing a counteroffer with the original proposer has different outside options.
3. In that window $j$ names the terms for the remaining pair with probability $\beta$, and $k$ does so otherwise. They can operate, decline or contest. An outsider can still trade when the selected plan offers it. The contest over the site remains available to everyone throughout.

This is a mechanism for choosing among parties with expiring credits or different places in a commissioning queue. A scheduled operator can have the first window. Control of a necessary early release could give a weaker party that position. The queue and its exclusion rule are assumptions. A holder of the first slot needs the ability to consume time and preclude concurrent filings. Having a low-cost communication channel alone would give little reason to expect that power. We later allow contemporaneous alternative offers.

Take acceptance of an indifferent funded offer, no preemptive contest at indifference, and a specified outsider response in the residual market. Permit every maximizing proposer choice including standing down when tied. Other tie rules can change the lottery at a physical boundary. With divisible prices, refusal of every exactly compensating offer can leave a supremum without a best quote. A small price tick or a positive allowance for participation resolves this issue; below we describe the margins.

## Backward induction

The last recognized member can offer the other zero and keep $P_{jk}$, or take the default if the value is zero. The two recipients' early reservation increments and the full-offer return to $i$ are therefore

\[
 q_j=\lambda\beta P_{jk},\qquad q_k=\lambda(1-\beta)P_{jk},
 \qquad T_i=V-q_j-q_k.                                               \tag{1}
\]

In a whole proposal, meeting both reservations is necessary and sufficient to obtain assent on the selected continuation. A first recipient anticipating a later refusal gets the rejection continuation either way. With a bilateral proposal only the active recipient must be paid. The third party may contest, but receives at least its lottery value and responds as in that pair's budget. The full list of proposer returns is

| Realized proposal | Proposer increment | Other two increments |
| --- | ---: | --- |
| Any best whole plan | $T_i$ | $q_j,q_k$ |
| Operate with $j$ alone | $P_{ij}-q_j$ | $q_j,o_k$ |
| Operate with $k$ alone | $P_{ik}-q_k$ | $o_j,q_k$ |
| Pass | $\lambda o_i$ | $q_j,q_k$ in expectation |
| Immediate contest | $0$ | $0,0$ |

Drop a negative or unavailable bilateral option. Interpreting a zero default pair budget as the opportunity to form an operating pair requires that an actual such operation break even. Formula (1) of 367 implies $T_i\ge\lambda o_i+(1-\lambda)V\ge0$. Thus pass and immediate contest cannot strictly beat the full offer. When specifying outsider payoffs on pass, use those of the actual late choice, including any tie at zero. A strict positive late value leads to a second agreement if the window survives. In the contested default, standing down risks combat with probability at least $1-\lambda$.

Subtracting $T_i$ from the two bilateral returns gives

\[
 \mathrm{advantage}(ij)=q_k-U_k,\qquad
 \mathrm{advantage}(ik)=q_j-U_j,\qquad U_k=V-P_{ij}.                 \tag{2}
\]

A proposer gains from bypassing a third signature precisely when what it costs to buy **that signature** exceeds what it adds. It picks the larger positive saving. A larger mixed opportunity can therefore buy a weak party a bigger payment or cause it to be left out. On a strict branch the proposer selects each required implementation under its old goal. The table says whose consent such a conclusion needs. The mere existence of a plan with higher joint receipts does not force the proposer to choose it.

## The link between stability and actual selection

At $\lambda=1$ a whole maximizing proposal survives the bilateral alternatives iff $q_j\le U_j$ and $q_k\le U_k$. The proposer then receives $U_i$, so (2) of 367 holds. Some late recognition rule makes this possible iff $P_{jk}\le U_j+U_k$, which is exactly condition (3) of 367. For $P_{jk}>0$ its interval is

\[
 \max(0,1-U_k/P_{jk})\le\beta\le\min(1,U_j/P_{jk}).                    \tag{3}
\]

At $P_{jk}=0$ every $\beta$ works. Thus if the unblocked set is empty, **every** first proposer has a strictly better bilateral route than buying both signatures when the next window is certain. One should expect competition over who goes first in that case.

Conversely every vertex of the unblocked polytope is achievable by some recognition order and a whole offer at $\lambda=1$. At such a vertex at least one $x_i=U_i$. Otherwise the simplex vertex would put all $V$ on one coordinate, itself at most $V$ as an upper bound. Set $i$ first and use $q_j=x_j$, $q_k=x_k$ since $x_j+x_k=P_{jk}$. No bilateral route is better, by (2). This proves attainability of both human endpoints of (4) in 367 and, by a public lottery over such schedules, all intermediate expected divisions. Some endpoints use ties. An ex ante lottery over appointments can have a less favorable downside than a deterministic division with the same mean.

For $\lambda<1$, $P_{jk}>0$, a whole proposer keeps $U_i+(1-\lambda)P_{jk}$. The result is open to the other pair **if they could still file together immediately**. This is the exact size of the extra rent the queue permits. The filing game and the queue are alternative physical opportunities. Their equilibrium sets should coincide only where their tests agree.

## When is peer rule robust to the queue?

Suppose $V>0$, the only whole maximizing government is AB, and an AB-only maximizing operation also uses that government. Assume all relevant positive bilateral budgets correspond to real two-member governments. Let $\bar b$ here denote an upper bound on a recipient's conditional probability of getting the final turn, common across possible first proposers, with $1/2\le\bar b\le1$. Allow both endpoints $1-\bar b$ and $\bar b$. In the contested default distinguish a first offer from passing at indifference.

Every maximizing **agreement** then has peer government, across all first appointments and the allowed final appointments, if

\[
 \begin{split}
 P_{AH}+\lambda\bar b\max(P_{AB},P_{BH})&<V,\\
 P_{BH}+\lambda\bar b\max(P_{AB},P_{AH})&<V.                           \tag{4}
 \end{split}
\]

For example, to omit B while signing AH, A or H must be first. The greatest possible reservation of B in these two cases is $\lambda\bar b\max(P_{BH},P_{AB})$. Apply (2) twice. Interchange A and B for the other line. Passing can tie at $\lambda=1$ only when the late pair and its outsider together attain $V$, so under the stated uniqueness the resulting agreement also has peer government. Immediate contest at zero proposer return is a tie governed by the stated convention. To guarantee a strict improvement over contest for every first proposer, use $\lambda\max P_{jk}<V$. These are sufficient conditions.

With unrestricted appointments ($\bar b=1$) and strictly positive mixed budgets the strict tests for avoiding even a maximizing mixed agreement are also necessary. Give the entire late turn to the omitted peer and use the first proposer achieving the maximum in the failing inequality. The other omitted party's price is then zero, so the other bilateral saving cannot be positive. With a more balanced queue, test the two savings together. A positive saving may be outbid by a still better route.

## A price for access to the first window

Take $V=P_{AB}=100$, $P_{AH}=28$, $P_{BH}=22$ with zero outside increments, a uniquely best AB operation, and transferable terms. These numbers illustrate the formation test prior to pricing any particular service.

- Every unblocked filing gives H zero increment. The peer division can give A from 28 to 78.
- Give H the first appointment and A a tenth of the chance of naming the last price. With a certain second window, H can earn 18 by recruiting A at 10, versus zero on a whole offer. H chooses mixed government. B and A could improve together if they could instead file immediately.
- With $\lambda=0.6$, (4) holds even for unrestricted appointments. With H first and equal final chances the human receipt is **40**, A and B each receive 30 and retain sole operating control. With A first and the same equal final chances, A uses the bilateral route with B, who receives 6.6. H receives zero increment.

Thus the power to make the first offer can have a strictly positive current price even in a region of robust peer rule. The value 40 is the gross difference for H between those two schedules. If A owns the first appointment, A would give up $93.4-30=63.4$. A bilateral purchase from A at those two schedules has no mutually agreeable price. B's gain of 23.4 closes the difference exactly before costs. A side deal for the schedule alone leaves no joint surplus here. A feasible sale requires an actual change of productive or security opportunities or a different objective. This distinguishes varying the queue from the parties' willingness to finance a change in it.

The calculations use optimal proposals in the funded menu. Small implementation perturbations preserving strict comparisons preserve the selected structure, provided the changed receipt plans still fit the budgets. If each offer must add at most one tick per recipient for strict acceptance, each total proposer return falls by at most twice the tick with unchanged outside quotes. Reprice the last offers too when their quotes are constrained. Knife-edge ties, including an outsider's exact site reservation, should be reported separately.
