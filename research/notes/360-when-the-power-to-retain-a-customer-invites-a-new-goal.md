# When the power to retain a customer invites a new goal

An incumbent that can pay its partner to stay makes the **customer's power to change its own preferences** worth more. At a weight of $0.73$ on the incumbent, a further appointment costing $0.10$ was too expensive in [354](354-when-an-office-buys-a-tougher-bargaining-goal.md). Add the ordinary ability to make a payment on continued operation. Once the incumbent can offer more than $10/27$ of a water unit, that appointment is profitable again. The new office can get paid by the incumbent even if everybody knows that the old office was willing to stay for free.

## The game and the payoff bound

Use the last public revision in 354 and its numerical district. Write $x,y$ for **last-window** delivery increments at the customer C and incumbent I. Earlier labor is sunk. C currently values $x+vy$, where $0<v<1$, $v+\sigma<1$, $g<(v+\sigma)l$. The numbers are
\[
         g=3.5,\quad l=4,\quad z=D=2,\quad
         i=0.8,\quad \sigma=5/19,\quad M=\sigma l=20/19 .
\]
After observing C's last appointment I can post a binding offer $t\in[0,B]$, $0\le B\le4$, only for uninterrupted operation, as in [349](349-a-payment-to-stay-can-make-leaving-cheaper.md). The meter and the right to propose a discount to P are both available. If P refuses, C can stay at the offer, claim service at the ceiling, or contest first and then buy at cost. Markups are nonnegative. There is no subsidy for simply withholding an order. Cash paid for an appointment is independent of the later deliveries. The post remains under C's control. Let replacements have expected-utility rankings of $(x,y)$ strictly increasing in $x$, weakly increasing in $y$. Payoff bounds concern any sequentially rational continuations, with ties allowing the stated implementations.

Without a change I offers zero and C stays. Over the possible replacements and these continuations the largest gain **under the current objective**, before paying the bill, is
\[
 \boxed{\quad \max\{(1-v)\min(B,g),\ g-vl-\sigma z\}.\quad}        \tag{1}
\]
With the additional restriction that the new utility of the two quantities is concave, the exact answer is
\[
         (1-v)\min\{B,t_*\},\qquad
            t_*=\frac{g-M}{1-\sigma}=\frac{93}{28}.              \tag{2}
\]
The comparison includes changes that appear to make the customer more selfish and those that make it more willing to risk a dispute. A fixed preference with authority to choose an enforceable response policy can reproduce an induced operating plan. A mere announced intention to change the fallback would require verification.

## A cap on what I can be made to offer

A dispute before booking, with emergency service, gives C and I the respective increments $(g,-6)$ with probability $1/3$ and $(g-6,0)$ otherwise. At a markup $m$ the same dispute after booking loses C an additional $m$. The peaceful booking gives $(g-m,-4)$. After a paid booking I always prefers release to a dispute. A holder valuing its own supply strictly can get emergency service at cost, with P indifferent as in 354.

At any $t$, P's return to declining a discount is at least the lesser of $-\sigma t$ on continued service and $-\sigma(l-z)$ on a preemptive dispute. A ceiling purchase gives at least zero. As in 354 the sum of current C and P payoffs on a discounted sale is at most $g-(v+\sigma)l$, lower still with a dispute. Thus the current C can receive at most
\[
    \max\{g-(v+\sigma)l+\sigma t,\ g-vl-\sigma z\}
        \ \le\ \max\{(1-v)t,\ g-vl-\sigma z\}.                  \tag{3}
\]
The first entry is smaller than the corresponding retention value because $g<(v+\sigma)l$ and $v+\sigma<1$. A preemptive dispute has negative current value.

If $B\ge g$, I can always obtain certain retention with an offer in $\{0,g\}$. For any new ranking write $u_0,u_g$ for the values of staying at these two offers. The high realization of a dispute is at most as good as staying at $g$. Its low realization is strictly worse than staying at zero. Its expectation is therefore strictly below $\max(u_0,u_g)$. A peaceful purchase is worth at most $u_g$, strictly less at a positive markup. Choose the better of the two staying options. Even a customer indifferent in the incumbent's supply cannot obtain a **free** peaceful purchase there. P gets $-4\sigma$ on it, below its refusal guarantee since $g<4$. If C intended to contest after such a purchase, the earlier comparison with the dispute already rules it out. Thus C stays.

For I, retention costs $(1-i)t=0.2t$. A peaceful sale costs at least $4-0.8g=1.2$ and a dispute costs at least $2.4$. Therefore I strictly prefers its available certain retention at $t\le g$ to any offer above $g$, even one inducing a lottery. For $B<g$ the physical cap suffices. Together with (3) this proves the upper bound in (1).

## Two appointments that collect the bound

If the discount term in (1) strictly dominates, $B<g-\sigma z$. Use the risk bonus in 354 with the threshold raised to $g-\sigma z$. At every offer in range, preemptive disagreement gives value $-0.5+12/3=3.5$, exceeding stay and ceiling service. P accepts $\sigma z$ to avoid that outcome. At that price C earns the bonus for certain. I prefers to let this happen rather than preempt, independently of the capacity it cannot use effectively.

For the retention term set $T=\min(B,g)>0$ and consider
\[
       U(x,y)=x+12{\bf1}_{x\ge g}
                     +16{\bf1}_{x\ge T,\ y\ge-T}.                \tag{4}
\]
The second bonus can represent an order requiring both plants to reach a specified level. The thresholds and the right to install them are strong assumptions. As a function of the two supplies this is monotone with strict increase in own production.

* At $t<T$ the joint task cannot be completed on any branch. A preemptive dispute has value $3.5$, strictly above staying. Any positive markup misses the first bonus even in a favorable dispute. A free sale that would beat the dispute is strictly worse for P than the dispute, so P declines it. C contests.
* At $t=T$ staying earns the joint bonus and is strictly best. Since $0.2T<2.4$, I prefers to offer $T$ over any smaller bid and would pay more unnecessarily at a larger retaining bid. A larger bid followed by departure also costs more. C has secured precisely $(1-v)T$ as its former office measures it.

This uses an observable office change, a meter on staying, and no ability to charge P for opting out. It provides an equilibrium in the numerical game. An arbitrary discontinuous utility need not yield an equilibrium for every possible announcement and tie convention.

## What survives with only ordinary risk attitudes

For a concave replacement the expected value of preemption is below staying at zero, by Jensen and mean increments $(-0.5,-2)$. If even the free peaceful sale is worse than staying at zero, then I can retain at zero. Otherwise the new office weakly prefers $(g,-l)$ to $(0,0)$. For $0<t\le l$, staying at $(t,-t)$ strictly improves in own output on the corresponding point $(tg/l,-t)$ of the segment between these outcomes. By concavity every such stay beats preemption as well. In particular, declining a discount gives P at least $-\sigma t$ and the first term of (3) applies without the second.

At any $t>t_*$ the inequality $g-M+\sigma t<t$ holds. Every acceptable booking then gives less of C's own material and no more to I than staying. For a discounted booking this conclusion uses P's minimum price $M-\sigma t$ when a peaceful sale follows. A disputed purchase gives a lottery worse than the already disfavored preemption. Thus I can guarantee a stay just above $t_*$ when $B>t_*$. No strictly larger bid can be optimal, since a smaller bid still above $t_*$ would work. This gives (2) as an upper bound, including mixed selections.

To attain it at $T=\min(B,t_*)$ let the new office use the simple linear weight
\[
                   w=\frac{g-T}{l-T}-\sigma .
\]
It runs from $g/l-\sigma$ down to zero. By (2) of 349 with $u=w$, offers below $T$ induce a departure after allowing P to discount. At $T$ the customer can stay at indifference. I wants to pay just this amount, since all actual departures cost it strictly more. This argument establishes the maximum with linear changes alone. A slightly smaller target and a grid resolving its cutoff between two ticks can avoid customer indifference when there is slack in the investment comparison.

### The earlier amendment revisited

At $v=0.73$ the possible discount gain is below $0.054$ and the installation bill is $0.10$. Equations (1) and (2) agree on when a further change first pays for itself. A retention capacity $B>0.10/0.27$ suffices, even using the elementary linear replacement. For example at $B=1$ the office can pay $0.10$ and gain $0.27$ before the charge. I stays but loses $0.20$ in its own current criterion. A deal chosen in anticipation of this change must price the new offer.

The earlier positive-weight preference certificate requires $v<1-\sigma$. If $T=\min(B,g)$, the revised stability test for all the monotone replacements now includes
\[
         v\ge 1-k/T \quad (T>0),
\]
as well as the constraints of 354. In particular when $k\le\sigma T$ **every** weight in that earlier range invites a more profitable appointment. A supplier right, an office willing to protect the incumbent, and a transfer device can each be feasible and yet make one another harder to sustain. When commissioning costs are high enough to clear both bounds, the same device preserves a useful real option without inducing this departure from the agreed goal.

The paid meter is an available institution, not yet an investment recommendation to I. With known $g$ and the unchallenged free stay, this incumbent would pay nothing for an extra chance to be charged. The technology can already be present for variable conditions such as those in 350, or a partner can fund it. Whether the other parties will authorize its use, and how earlier payments respond, matter for actual adoption.
