# Can the replacement supplier pay for its own change?

The plan that maximizes combined output net of all bills in [350](350-buying-more-ways-to-keep-a-partner-and-losing-it-more-often.md) asks P to take a substantial cut in its revenue. The two districts can finance this loss up front. When they cannot transfer that work to a remote partner, they can instead negotiate **a stronger supplier interest in the incumbent's welfare**. That stronger interest supports more revenue on a switch, even with a credible offer to stay.

## Whose receipts change after the last counteroffer?

Keep the uniform $g\in[0,8]$, the three linear objectives and the standing ceiling $4\sigma$. Take $q=u+\sigma<1$. With $0\le B\le4$, put
\[
       G=4q+(1-q)B,\qquad U=4q+(1-u)B.
\]
Both are at most eight. Use the specified ordinary price when a discount is unavailable and the incumbent's best price reduction for C when a sale is inevitable. From [349](349-a-payment-to-stay-can-make-leaving-cheaper.md) the expected actual retention payment $T$ and supplier margin $R$ before setup costs are
\[
 \begin{split}
 T&=\tfrac18\int_{4q}^G(g-4q)/(1-q)\,dg=(1-q)B^2/16,\\
 R&=\tfrac18\{\sigma(4-B)(U-G)+4\sigma(8-U)\}\\
  &=\sigma[4(8-G)-\sigma B^2]/8 .
 \end{split}                                                       \tag{1}
\]
In particular the supplier loses $\sigma^2 B^2/8$ of expected margin purely because of discounts on sales that still occur. The rest of its margin reduction at fixed weights comes from retaining more customers with I. The expected gross gains of C, I and P by their **old** interests are respectively
\[
       (64-G^2)/16-R+T,\quad -4(8-G)/8-T,\quad R .
\]
Their sum recovers the operating gain used in 350. An evaluation according to their *installed* concerns at this early date would give different incentives to sponsor each appointment.

## A gain for all three over the old agreement

Take the quadratic investment case of 350, with $B=2$ and setup cost $64/961$. Let C fund that meter and P fund its route. Count each one's installation bill separately. Relative to the already available no-meter proposal, an explicit distribution of the improvement is as follows.

| Office | No meter, after the transfers of 346 | New plan, before early transfers | New plan after C gives I 2.799 and P 0.215 |
| --- | ---: | ---: | ---: |
| C | 0.05881 | 3.07752 | 0.06352 |
| I | 0.04895 | −2.74516 | 0.05384 |
| P | 0.08172 | −0.12799 | 0.08701 |

All three strict comparisons are made before the programs are installed. P would reject if it had to cover the bill at the new goals without compensation. It can actually fund the improved terms when C can manufacture part of its connection in advance. A measured increase in **supplier willingness to sign** at fixed initial payments would be a poor account of this result. There is a change in bargaining terms as well as in priorities.

### Inaccessible early work

Now suppose C can reassign early work to I locally, but the remote supplier must cover its own setup. The payment account for a working order is still available. This is plausible for an interface accepting completed service receipts while construction at the remote site uses a local crew. The original alternative in the table remains feasible. Keep the two-unit capacity as a specific proposal. How much would the signers have to adjust that proposal?

If P requires at least its old return $210/361-0.5$, (1) gives the condition
\[
      \sigma(3-q)-1.3\sigma^2\ge210/361,\qquad
      q\le H(\sigma)=3-1.3\sigma-\frac{210}{361\sigma}.           \tag{2}
\]
The smaller bill for C's change and the different rate of collecting the markup are now jointly relevant. For fixed $B=2$ minimize
\[
      L(q,\sigma)=(1-q)^2/4+0.4(q-\sigma)^2+0.8\sigma^2
\]
on $\sigma\le q\le1$, with (2) and the preemption bound in 346. Taking $i=0.8$ permits $\sigma\le3/8$. This feasible set is convex since $H$ is concave, and $L$ is strictly convex. The unconstrained solution in 350 violates (2).

For an explicit certificate, solve the boundary equation
\[
       L_q(H(\sigma),\sigma) H'(\sigma)
                         + L_\sigma(H(\sigma),\sigma)=0.         \tag{3}
\]
Substitution at $0.27465$ and $0.27466$ gives negative and positive signs respectively. On this small interval $H(\sigma)$ lies strictly between $\sigma$ and one and below $(5+8\sigma)/13$, the unrestricted minimizer in $q$ for fixed $\sigma$. Hence $L_q<0$. A root exists, with positive multiplier $-L_q$ for $q-H(\sigma)\le0$. At that root the gradient of $L$ is the negative multiple of the convex constraint's gradient, by (3). The supporting inequalities for convex functions give global optimality and strict convexity gives uniqueness. Numerically
\[
                \sigma\simeq0.27465,\quad u\simeq0.25028,
                      \quad q\simeq0.52493 .
\]
P's weight **rises** compared with $5/19$ in the old proposal, even though unrestricted financing in the same installation would reduce it to $5/31$. The resulting allocation must leave P indifferent at the optimum subject to that particular reservation level.

An alternative strictly acceptable offer uses $\sigma=0.275,u=0.249$. Net of actual setup expenses P receives $0.0825875$, I gets $-2.695$ and C gets $2.8038708\ldots$. With $2.7445$ of earlier work from C to I, every founder strictly prefers the upgrade to the old proposal without any advance transfer to P. All preemption constraints have slack. These are small improvements and would not cover much additional legal or measurement work. The calculation optimizes the **specified two-unit upgrade** under (2). A designer with a choice among capacities would reoptimize $B$ as well.

Some of the changes in a contract's goals can therefore serve to **fund the party making them**. The proposed priority has to affect a decision that alters receipts. Raising a stated weight beyond what counterparties can see or beyond any effect on future prices would not pay the same costs.
