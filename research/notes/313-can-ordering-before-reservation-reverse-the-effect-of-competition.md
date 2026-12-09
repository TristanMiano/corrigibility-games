# Can ordering before reservation reverse the effect of competition?

Yes. If both crews must reserve before bidding, a stronger ordinary rival can open the market for agreed changes by improving the value of carrying a credential into the next job. If the purchaser can award the job **before** requiring an expensive reservation, the buyer's optimal purchase has the opposite comparative static on a class of markets. Improving ordinary operation then weakly reduces both verified adoption and voluntary retention. This difference survives paying for the earlier order.

## What can the producer credibly buy?

Keep [the same production and equipment choices](309-what-would-a-verifier-or-ordinary-operator-be-selling.md). The new capability is a verified schedule far enough ahead that suppliers can compete before turning down other work. The winner alone pays the reservation cost in addition to execution. Each still privately knows its alternative work value. A report is cheap. The purchase desk can commit its budget conditional on the submitted offers and effective service, and release unselected crews to other work immediately. It cannot quietly recall them after learning their prices. A credible purchase order and a schedule with time to seek bids before reserving are consequential. A buyer unable to bind even its own payment budget has a weaker technology.

The rule below is the single-item procurement form of standard optimal auction design (L131). To see exactly what its assumptions purchase, take any finite number of independent crews in each of the two lines. Each has a public execution cost $c_j$ and private reservation cost $K_j\in[0,\bar K_j]$, continuously distributed with positive density $f_j$ and distribution $F_j$. Assume the adjusted cost
\[
               Z_j=c_j+K_j+F_j(K_j)/f_j(K_j)
\]
is strictly increasing in $K_j$. Crews are risk neutral, with separate budgets and no future stake in this buyer. They may refuse participation after seeing their own cost. Fees are in the buyer's foregone output and can cover the contract's actual critical price.

**Optimal rule for Red.** Against the best available outside, select the crew with the largest strictly positive gross value less adjusted cost and less that outside value. Pay its execution cost plus the largest private booking cost at which it would still win. A sole crew faces the outside alone. No other agent is charged. Under this rule the expected return to the customer, including the outside, equals the expectation of the largest adjusted surplus including that outside.

**Proof.** For a given crew let $Q(u)$ be the probability of being assigned when reporting cost $u$, and $P(u)$ the expected payment net of the execution bill on assigned jobs. Truthful interim surplus is $V(u)=P(u)-uQ(u)$. The two reporting comparisons for costs $u<v$ give
\[
        (v-u)Q(v)\le V(u)-V(v)\le(v-u)Q(u).
\]
Thus $Q$ is decreasing in the weak sense and integration gives $V(u)=V(\bar K)+\int_u^{\bar K}Q(v)\,dv$. Participation requires $V(\bar K)\ge0$. Averaging over private costs, the expected net payment is at least
\[
                \mathbb E[(K+F(K)/f(K))Q(K)] .
\]
Any equilibrium of a more complicated reporting game can be imitated by submitting the corresponding type's equilibrium actions to a direct rule. This upper bound therefore covers random assignments and strategic reporting with the same independent information and payment opportunities. Apply it to each crew, add execution expenses and maximize pointwise over one assignment or the available outside. Regularity makes the minimizing cost threshold monotone. The stated critical payment makes winning strictly preferable below that threshold and losing preferable above, for any reports of the others. It leaves zero rent at the highest cost and attains the bound. A selected supplier voluntarily reserves the slot and performs. The principal receives at least the outside even at the realized payment. With continuous costs the booking decision of a serving supplier is strict almost surely.

For one crew per mode and the normalized uniforms of [note 311](311-when-ordinary-competition-starts-a-market-for-change.md), the adjusted booking cost is $2K$. Define $l=\min(x,t)$, $u=\max(x,t)$ for the two scores before booking. In the absence of a compatible direct order, expected customer surplus is
\[
 \begin{aligned}
 \Pi(x,t)&=\mathbb E\max\{0,x-2K_V,t-2K_D\}\\
         &=(x^2+t^2)/4-ul^2/8+l^3/24 .                          \tag{1}
 \end{aligned}
\]
Integrate the tail probability. The two individual contributions are $x^2/4,t^2/4$ and the overlap subtracts $\int_0^l(x-z)(t-z)\,dz/4$. The probability of actual verification, by the same comparison or the derivative with respect to $x$, is
\[
 A_{\rm early}(x,t)=
 \begin{cases}
 x/2-xt/4+x^2/8,&x\le t,\\
 x/2-t^2/8,&x\ge t .
 \end{cases}                                                     \tag{2}
\]
Interchange arguments for D. The rest take the outside. On a compatible job of value $E$ verification adds nothing to that existing option. The expected return there is $E+(t-E)_+^2/4$ and D's probability is $(t-E)_+/2$.

## The operating market and the value of a living goal

Write $X$ for the minimum adjusted cost of verification and $Y$ for that of ordinary operation. A compatible incumbent has $X=0$ because a direct partner is available. Otherwise draw from the same distributions as for an original. Couple both states on the same costs and compatibility draw. For $i=0,1$ let $X_i$ be the corresponding cost, so $X_1\le X_0$. At each draw, including the local job, the optimum in **expected-payment accounting** is
\[
 L_i(\theta)=[d_i]_+
     +\max\{0,\ G-Y,\ G+\min(d_i,0)-X_i\},
 \quad d_i=\theta-k(1-i).                                       \tag{3}
\]
The maximum is a contribution to expected buyer value. The realized invoice uses the critical cost and can differ. Use the same $G$ and assumptions about approved outcomes as in note 309. The discounted equation is now
\[
                 \theta=\beta\mathbb E[L_1(\theta)-L_0(\theta)]-m .
                                                                    \tag{4}
\]
For the incumbent the direct job is one more way to obtain the same assignment without a booking bill. If there is no outside job one can also use (1) in the earlier equations simply by replacing the late customer surplus.

**Uniqueness and protection against early erasure.** Each $L_i$ is nondecreasing and one-Lipschitz in $\theta$. Until the equipment choice becomes independently worthwhile, only the verification branch rises. After that the whole value rises at slope one. Thus their difference is one-Lipschitz too, and (4) is a contraction for all $\beta<1$. Moreover $L_1\ge L_0$ pointwise. An active holder with the option to revert when it sees the assignment cannot improve expected value by paying to remove its interest before procurement. The buyer can reproduce the original's treatment of a supplier by the terms of its contract. Compare the [early destruction example](312-could-losing-a-goal-attract-better-bids.md), where a change of status did something to the terms of trade that the ordinary booking institution could not do.

**A stronger ordinary offer.** Give Red an additional eligible operating crew, or lower $Y$ pointwise without changing authentication. At fixed $\theta$, the added value of improving the ordinary outside is weakly larger in state zero. Indeed the third score in (3) is at least as large in state one. Therefore the right side of (4) falls weakly at each $\theta$. Its fixed point falls weakly, by the strict decrease of the right side minus the argument. Verification is now weakly less competitive for a basic producer both directly and through the effect on the equipment decision. The active holder's continuing verification or direct service also becomes weakly less competitive. With a fixed convention on zero advantages, **new verified installations, total activation including private preparation, and voluntary retention all weakly fall**. For the last quantity remember that a holder with $\theta>0$ keeps the goal under every assignment. If that sign changes it keeps the goal only on a qualifying job. With a zero-cost tie on actual equipment choose the same action throughout.

This argument accommodates very different continuous regular cost laws across providers. A physical innovation lowering the ordinary execution bill, or an added supplier with the same qualifications, changes the required minimum in exactly this way. It is a comparison at a specified supply technology. Whether a supplier pays to introduce it is an additional condition.

**Cheaper verification.** Suppose every external verification crew cuts its public execution cost by the same $\epsilon>0$ within the feasible range. New verified orders weakly increase, yet a continuing holder may become less willing to carry the goal between jobs. To prove the first statement, test the new equation at $\theta-\epsilon$ using the old root $\theta$. Rewrite (3) as
\[
        \max\{[d_i]_++(G-Y)_+,\ G+d_i-X_i\}.
\]
For a basic producer the second term is unchanged there and the first weakly smaller. For a holder the decline in the maximum is at most $\epsilon$, even on a direct connection receiving no cost reduction. The new right side of (4) is therefore at least $\theta-\beta\epsilon>\theta-\epsilon$. Thus $\theta_{\rm new}>\theta-\epsilon$, enough to make the verification score before booking weakly higher at originals. A different holder effect arises because the value of staying equipped depends on the **difference** in prices and opportunities between the two states.

For instance set $G=1,t=0.4,k=0.15,m=0.316,\beta=0.7,\tau=1/2$, with one crew of each kind. Raising $a$ from $0.8$ to $0.9$ by making external verification cheaper gives

| Score $a$ | $\theta$ | New producer changes | Live holder retains | $W_0$ |
| ---: | ---: | ---: | ---: | ---: |
| 0.8 | 0.00899 | 0.30949 | 1 | 0.46018 |
| 0.9 | −0.00575 | 0.35213 | 0.71356 | 0.55420 |

These are (1)–(4) and the optimal equipment response, with $W_0=\mathbb E L_0/(1-\beta)$. The initial producer buys a verified change more frequently. But half the opportunities of the incumbent were already compatible without a new service. Their value gains little from cheaper outside verification. The advantage of **retaining** the goal through periods in which it is unnecessary falls below the upkeep cost. A decrease in continuing use can be large even at a small strict reversal of the maintenance comparison.

## Is an earlier tender worth buying?

Let a producer be able to spend $j$ on scheduling **before** observing booking costs in a given season. It otherwise uses the late market. Take no familiar outside for this comparison. In normalized units the advantage at a particular pair of scores is $\Pi(x,t)-\mathcal R_t(x)$. For every $0<t<1$ this is uniformly at least
\[
                       t^2(1-t)^2/[4(1+t)^2]>0 .                \tag{5}
\]
For $x\le t$, $\Pi\ge t^2/4$ and the late buyer gets at most $\mathcal R_t(t)=t^3/(1+t)^2$. For $x\ge t$, $\Pi\ge\Pi(t,t)=t^2/2-t^3/12$, while even the peak late return is only $t^2/4$. The resulting difference is again at least (5), since $1-t/3\ge(1-t)^2/(1+t)^2$ for $0<t<1$.

At any price below (5) every current producer buys the schedule whatever continuation values it anticipates. The annual price then cancels from (4) and costs the original $j/(1-\beta)$ over its discounted career. At higher prices insert the maximum of the two returns after fees **at each opportunity**, before comparing future states. A single take-it-or-leave-it institutional choice for a whole region would have a different willingness to pay.

Return to $a=0.6,k=0.45,m=0.152,G=1,\beta=0.7,\tau=0$ and take $j=0.0001$. Both $t=0.05$ and $t=0.45$ satisfy (5) at that price. The new activation probability in the first district is $0.01949$, falling to $0.01282$ under the stronger ordinary alternative. The chance the holder keeps its goal falls from $0.24447$ to $0.21606$. Under late procurement, in contrast, the same change in ordinary effectiveness moved first verified changes from zero to $0.00909$. The installer values and the physical choice at the production gate are identical. Credible advance ordering changes how much a returning user can expect to keep, and thus what an original producer is willing to pay today.

This repair presumes that a private reservation cost already exists and is known before the buyer's commitment. If work opportunities become knowable only after tying up the crew, the procurement proof does not supply that timing. A commitment to the purchasing procedure also has a different scope from a machine that enforces a physical delivery after Red gains the input. The formulas price that distinction. How different activation and retention rates change the working population requires specifying who survives and who takes over a vacated site.
