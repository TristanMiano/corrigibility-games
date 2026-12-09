# How small is the human allocation?

**E11, C3.** Three readings of “essentially nothing” give different predictions even when every completed project has the same two governors. The human office may receive no **new concession**, receive a small **fraction** of what everyone produces, or lack a specified **minimum** in the goods it can actually use. These are separate empirical targets. A fourth issue is who can direct those goods after settlement.

## Common units and measurable claims

First keep [366](366-the-common-site-and-the-three-founders.md)'s unit conversion. Each $X_i$ is a nonnegative amount of locally spendable final resources, net of inputs consumed, in units which take the same amount of the reference stock. Material still unusable at the deadline is excluded. Let $\mathcal R=\sum_i X_i$ count those final units **once**. It includes protected resources remaining at the deadline. It excludes intermediate reassignments and the weight one agent gives another's output. A change of unit for one good alone would require its conversion price or its own physical measure. The sum of preference weights has no role in this denominator.

For a **specific** economic question use one or more of the following.

- A small new payment means the original human gain $x_H=E X_H-b_H-d_H$ is at most a stated amount. For nonlinear preferences use the actual utility increment as well. A costed offer can have a high gross receipt and a small gain.
- For a fractional bound $\epsilon$ compare $E X_H/E\mathcal R$ with $\epsilon$ and, separately, the probability of $X_H/\mathcal R\le\epsilon$ on actual outcomes. If the denominator can vanish give that event separately. In particular the mean fraction $E[X_H/\mathcal R]$ weights states differently from the ratio of expectations.
- Choose a need $D>0$ in final resource units and report $\Pr(X_H<D)$, expected shortfall $E[(D-X_H)_+]$ and the minimum possible holding where it exists. Here all human receipts are locally controllable. Below we separate a right to use goods from a right to set the course of the common project.
- Report both control of the **receipt** and the operating vote. A nonmember can own its allocation outright. If a human office can only request a service or holds a nominal title subject to revocation, the premise that $X_H$ is spendable must be checked again.

For any fixed peaceful government with highest total $V$, linear original preferences and mean contested-site reservation $d_H$, one has
\[
            E\mathcal R=\sum_i b_i+Q+V,\qquad E X_H=b_H+d_H+x_H .
\]
In the [transferable filing class](367-what-the-peers-can-keep-and-what-two-rivals-must-offer.md) the exact interval for the ratio of expectations is obtained by using
\[
            [P_{AH}+P_{BH}-V]_+\le x_H\le V-P_{AB}                  \tag{1}
\]
at the two ends. This requires a nonempty unblocked set and a government attaining the best total. For example **every** such division has a ratio no greater than $\epsilon$ exactly when
\[
       b_H+p_H Q+V-P_{AB}\le\epsilon\left(\sum b_i+Q+V\right).
\]
Every division reaches at least a stated *mean* requirement when the corresponding lower bound on $E X_H$ reaches it. The two rival offers can do this even without a human vote. With only a mean, nonnegativity yields $\Pr(X_H<D)\ge [1-E X_H/D]_+$. If $X_H\le M_H$ almost surely and $M_H>D$, then $\Pr(X_H<D)\le\min(1,(M_H-E X_H)/(M_H-D))$. These follow by charging at least $D$ to nondeprived draws and at most $D$ to deprived draws. The second can be a supremum approached just below $D$. An actual financing and risk calculation is often much sharper.

## The poor closed case in physical units

In the first row of [373](373-from-computation-to-government-and-human-receipts.md) with $b_H=0$, each peer starts with 30. The closed operation yields no additional human payment. Its chosen early prices leave H with full local control of 0.16 and no operating vote. Set $D=1$. The office is short by 0.84 with certainty under peaceful completion. The common stock and salvaging costs imply the 0.16 through the opportunity to contest. Human production is not being optimized by a peer.

At the peer order its actual production cost is $2+2t$ for uniform $t$. Therefore $\mathcal R=86-2t$. Its mean is 85, and H's fraction lies in $[0.16/86,0.16/84]$, strictly below **0.2%**. The ratio of means is $0.16/85$. The mean fraction is $0.08\log(86/84)$. If instead H already owns 30 and can keep it, no additional payment still leaves 30.16 out of an expected 115. Its minimum is secure. This changes the absolute and total holdings at once, leaving the identity of the governors and the zero incremental offer unchanged. If only new disputed-site output is of interest, its share in the poor case is $0.16/20=0.8\%$ before the separate order and protected assets are included. The denominator must travel with the claim.

For an example with **random service membership**, take [386](386-the-price-of-an-advance-before-the-assignment.md) at $b=1$, $y=7/13$. The joint award of 12.16 occurs with probability $5/39$, and the other award is 0.16. The mean is about 1.6985 with expected total $86+7/13$. Thus the ratio of means exceeds one percent. On the closed draws total resources lie in $[85,87]$ and on the joint draws in $[88.2,92.2]$ since each full order can vary by one. The probability of receiving **below one percent** is exactly $34/39$, as is the probability of deprivation. The mean shortfall at one is $0.84\cdot34/39$. A stable mean above one leaves large risk to a low-stock constituency.

## Growing the disputed stock while keeping the bottleneck small

Now vary the actual environment rather than changing units. Keep the first, poor closed case, its separate jobs, costs, stocks, peak needs and authorizations fixed. Increase the central stock to $M\ge20$ and set $E=T=M+1$ with the same rates, dispersion and restoration as in 373. The three recovery bounds become $M-6+z,M-3-z/2,M-2-z/2$, so $Q=M-4$. The physical saving from peace is always four. A larger stock with the same small damaged processing stage is one source of this scaling. It presumes neither that the damaged units are a fixed fraction nor that private services grow with the stock.

The coalition budgets and strict preference for closed peer operation in the unblocked game are unchanged. Let $s_H=1$ and $s_A+s_B=C(M/20)^\alpha$ with $C>0$ and equal strong parties. Keep their relative strengths independent of the service and recovery costs. Then
\[
 X_H=\frac{M-4}{1+C(M/20)^\alpha},\qquad
             \mathcal R=M+66-2t .                                   \tag{2}
\]
The holdings and the fraction therefore have the following limits under the peaceful convention. Write $c_\alpha=20^\alpha/C$.

| Relative strength exponent | Usable human amount | Fraction of final resources | Eventually meets fixed $D>0$? |
| --- | --- | --- | --- |
| $\alpha=0$ | Grows proportionally to $M$ | Tends to $1/(1+C)$ | Yes |
| $0<\alpha<1$ | Asymptotic to $c_\alpha M^{1-\alpha}$, diverging | Tends to zero | Yes |
| $\alpha=1$ | Increases to $20/C$ from below | Tends to zero | Exactly for $D<20/C$ |
| $\alpha>1$ | Asymptotic to $c_\alpha M^{1-\alpha}$, tending to zero | Tends to zero | No |

All fractional limits hold uniformly over the local cost. Setting $C=99$ recovers the earlier strength at 20. Already at $\alpha=1$ the limiting amount then falls below one, while $C=10$ gives a limit of two under exactly the same exponent. Equation (2) is a prediction under **maintained influence over the entire recoverable stock**. If separately protected human assets grow with the site, include them in both numerator and denominator. For any broader scaling, the precise condition for the reservation to disappear in amount is $p_H Q\to0$. A condition on the probability alone cannot determine the product.

A contested resolution with the same expected human holding gives H zero with probability $1-p_H$ and the full $Q$ with probability $p_H$. For $Q\ge D>0$ deprivation now has probability $1-p_H$. This tends to one even when $0<\alpha<1$ and the expected holding diverges. At exact indifference H could exercise this lottery itself. With no post-closing intervention changing the side jobs, all contestants have a chance only at the site. An independent strictly positive cost of initiating or an agreed strictly positive margin changes the tie. The risk calculation says what the distribution would be, not that a party will pay for an indifferent dispute.

The levels, scaling laws and ability to direct the surviving local holdings are separate premises. Evidence about who can withhold an indispensable authorization, what fraction of a site remains useful after a dispute, and what is already outside other parties' reach bears directly on (2). The relative strength law is supplied, not derived from intelligence. A proportional increase of both the potential losses and the stakes on offer changes **formation itself**, as in [391](391-when-the-savings-from-peace-grow-with-the-prize.md).
