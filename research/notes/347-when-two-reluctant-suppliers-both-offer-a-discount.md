# When two reluctant suppliers both offer a discount

Suppose two replacement suppliers have each genuinely agreed to care about the old district's livelihood. Either one, as the only available alternative, would decline to undercut the agreed exercise price on a poor day. When they can compete on that day, **both can strictly want to offer discounts**, given that the other one will. The difference is whether the old district will already lose its business to someone else.

## Two independent routes with the same realized yield

Take [346](346-why-a-replacement-supplier-might-value-the-incumbents-output.md) with $n\ge2$ suppliers offering the same service quality $g$ when available. They may be separate processors drawing on the same new catchment. Only one replaces the incumbent. Each can honor the standing exercise ceiling $M$, with $M\le D$ and incumbent weight $i>z/(z+D-M)$. Use strict slack, $M<D$. The same preemption check therefore applies at any clearance markup between zero and $M$ when a switch occurs. For dates on which C stays take $g\le l$. A contest at higher receipt prices is considered separately. Routes and communication are already funded. A survivor who could previously earn another payment for withholding its service has that opportunity cost included in its cost of supply.

Let $x=g-ul$ be C's maximum exercise markup for a peaceful switch. Each supplier has new weight $\sigma$ on I's production and values losing this business for I at $s=\sigma l$. After observing weather the suppliers simultaneously decide whether to leave their existing offers in place or file a discount. Preparing a discount costs $c$ in work, even if another offer gets the order. C awards to the lowest affordable price, with equally likely selection at a tie. The charge is enforced once applied. To isolate a precise coordination question, take a dated account with smallest positive price increment $\delta$ and a low date with
\[
                       \delta<x<\min(2\delta,M),\qquad
                       \delta<s+c.                              \tag{1}
\]
Thus apart from the standing offer the only possible bids that attract C are zero and $\delta$. An unaffordable discount wastes work. A zero quote earns nothing even when it wins. The suppliers are free to stay out of the discount round. The two offers at $M$ remain available to C even with no discounts.

When no one offers a discount, any one sale costs a supplier more in the foregone output it cares about and preparation than it earns. So unanimous refusal to discount is an equilibrium. Now suppose $k\ge2$ suppliers quote $\delta$. Each would earn $\delta/k-c-s$. By withholding, it would save the work but still lose $s$, because someone else would get the business. Underbidding to zero sacrifices the markup and keeps both costs. A further supplier wants in exactly when $\delta/(k+1)>c$. Hence **exactly $k$ positive bids** form a pure equilibrium whenever
\[
              \delta/k\ge c,\qquad
              k=n\quad\text{or}\quad \delta/(k+1)\le c.           \tag{2}
\]
These conditions are necessary for such a profile as well. Strict slack makes every role strict for positive filing costs. The prices can be very small. What counts is whether the preparation cost is smaller still and the rival would already cause the loss. Every supplier prefers the equilibrium in which no discount is filed. All $k$ active sellers acting together could block the discount outcome by withholding while the rest kept their offers. No smaller group of those $k$ can suppress the sale by withholding alone. This distinguishes unilateral stability from stability against a concerted withdrawal.

### A threshold for expectations

When $0<c<\delta/n$ there is also a symmetric interior mixed equilibrium. If each other supplier bids $\delta$ with probability $p$, let $K$ count those bids. An added bid changes its own probability of incurring the loss $s$ only if $K=0$. Its expected advantage is
\[
      L(p)=\delta\frac{1-(1-p)^n}{np}-c-s(1-p)^{n-1}.             \tag{3}
\]
The first fraction is the expected share $\mathbb E[1/(K+1)]$, obtained by integrating the binomial expansion of $(1-p+pt)^{n-1}$ over $0\le t\le1$. At zero take the continuous limit. Conditions (1) and $c<\delta/n$ give opposite signs at zero and one. With $r=1-p$ the polynomial is $\delta(1+r+\cdots+r^{n-1})/n-c-sr^{n-1}$. Dividing by $r^{n-1}$ leaves a strictly decreasing expression in $r>0$ because every lower coefficient is positive. There is exactly one interior crossing, with bidding preferred above the corresponding $p$. Dropping the price to zero in the mixed equilibrium earns no positive margin in any event and is worse than refusing to file. Thus this also solves the incentives with zero available.

For example use $l=4,z=D=2$, $u=5/8,\sigma=3/8,i=0.9,M=1.5$, $\delta=0.5$ and $c=0.05$. With $g=3.4$, $x=0.9$ and $s=1.5$. For two suppliers the crossing is
\[
                   p=(s+c-\delta)/(s-\delta/2)=0.84.
\]
Each when alone would refuse. With two, either a certain switch or a certain stay is a strict equilibrium. The symmetric mixed choice switches with probability $1-0.16^2=0.9744$. These are alternative predictions of the **same** game. In the certain-discount equilibrium C gains $0.4$ by its new criterion. The change in original material product, summed over all four participants, is $3.4-4-0.1=-0.7$. The late decisions do not reverse any of the commissioned preferences. Competition changes what is pivotal for them.

## A procedure the participants can finance

Instead, allow public successive discount decisions, with an affordable quote binding through the close. On the low date a sale cannot occur in subgame-perfect play starting without an affordable quote. The last supplier would lose by making the first such offer. If all following suppliers will withhold in the absence of an offer, an earlier one can avoid the loss by withholding too. Starting the sale always costs it $s+c$ and pays at most $\delta$, even if it wins for sure. Backward induction proves the conclusion, permitting all subsequent undercutting once an affordable quote is on file. It also holds when the possible prices are continuous and every individually affordable price is strictly below the loss plus filing cost, provided later best replies exist.

Booking one supplier and requiring a public decision before the next are different institutions. The second maintains both replacement rights. The districts can jointly fund public dates rather than eliminating backup suppliers. Suppose the low date has probability $0.4$ and the high date $g=8$ has probability $0.6$. Both routes are otherwise active. At eight the ceiling already gives C a strict gain. On either procedure the service goes ahead peacefully at some price no greater than $1.5$. High-date combined filing work is between zero and $0.1$. If simultaneous bidding would select the certain-discount outcome on low dates, the public procedure therefore gains at least $0.4(0.7)-0.6(0.1)=0.22$ jointly. A common appointment service costing $0.15$ can leave all four original parties better off with sufficiently flexible earlier work shares. Those work shares must also cover any loss of a customer's expected bargains. From the no-discount equilibrium the extra service has no such low-date advantage and cannot pay that price from at most $0.06$ of expected savings on high dates.

There is a physical issue behind the market specification. Two remote processors can both promise to supply, and can each want to recover a margin, but their initial reasons for paying to join the arrangement still require a funding and timing story. An additional partner who can simply begin **without** accepting any goal at all is a sharper test of the incentives behind this kind of control.
