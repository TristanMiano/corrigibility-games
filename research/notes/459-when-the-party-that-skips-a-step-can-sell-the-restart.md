# When the party that skips a step can sell the restart

**E12, buying and bargaining over a substitute.** If a producer can cheaply recreate an input it would otherwise have to earn, it may decline a useful human deal. There is a less immediate possibility. *Improving* its ability to replace the input can make the deal easier to sustain. It can lose the ability to make the users pay to restart a stalled project. The switch depends on who can set prices, make a final repair or give up the option of doing so.

## A private shortcut

In a single step of [458](458-an-exchange-that-can-run-after-a-missed-step.md) the active owner is due to do work $z$. Its remaining payoff is $W\ge0$ before loss of the next opportunity. Withholding fraction $h$ saves $hz$ and puts $\alpha h$ of the remaining capacity out of use. Suppose the owner can also restore any fraction $b\le\alpha h$ at cost $K(b)$ per unit of the initially active capacity, with $K(0)=0$ and all costs nonnegative. For example it can rerun preparatory work in a different facility at a setup price plus a small unit cost. Require all costs and values to scale with *incoming* capacity for the test to hold after a previous impairment.

The exact full performance condition, for $\alpha>0$, is
$$
              z\le\alpha\min\left(W,\inf_{0<b\le\alpha}\frac{K(b)}b\right).
              \tag{1}
$$
Indeed, refusing everything without repair tests $\alpha W$. Choosing $h=b/\alpha$ tests the other term for every $b$. Conversely the effective loss $(\alpha h-b)W+K(b)$ is at least $h$ times the right side of (1). This checks all partial imitations of cooperation that reproduce the next opportunity by another route. With $\alpha=0$ the bound is zero.

A large future profit cannot secure a step costing more than the cheapest restoration of its link. In particular if $K(b)=p_j b$ then $\sum_{j\ {\rm odd}}\alpha_j p_j\ge X$ is necessary to obtain the human inputs and $\sum_{j\ {\rm even},\, j<2n}\alpha_j p_j\ge Y-e$ to obtain the voluntary producer work. Each step in (2) of 458 has an additional cap $\alpha_j p_j$. This gives a linear program for the least terminal obligation even with inexpensive privately chosen repairs. If restoration instead costs a multiple $m$ of the work size per unit restored, every positive such lot needs $m\alpha_j\ge1$. Subdivision loses much of its advantage when it makes imitation cheap too.

## When a customer can help pay

Here is a concrete replacement for the refusal continuation at a producer step. Take $\alpha=1$ there. The next opportunity, per lost unit, is worth $W$ to the producer A and $Z\ge0$ to H. The current deliverable, already lost on the omitted fraction, is a dated service. Restoration reopens **later** work only.

A has an expiring reservation on replacement capacity. It can submit a shared order naming how much of its price $p$ H must cover, in $[0,p]$. H can accept or decline. The facility uses both recorded allocations to run the replacement if the shares are confirmed, otherwise neither party is charged. For example, the two principals have separate local work quotas and the provider must get the whole work allocation to start. Joint procurement closes before the next stage. A can still use its own local resources to restore the same capability, also at cost $p$, immediately after a failed request. H lacks the local capability. There is no time for a second jointly funded job in this version. The last option is in A's control and remains privately available. The provider can verify deposits of its own work inputs, with no power to verify the missed local delivery, divert the contracted goods or transfer work credits between owners. A universally enforceable exchange for a local service would be a further option.

This is one way to implement an offer sequence. The time order of access, two sources with a common price, expenditure on actual restoration and inability to dispose of the private option at zero cost all matter. The limiting cases below retain separate prices and the ability to remove that option. No refusal commits a party to ignore a profitable use of its **own** residual capacity. All remaining production is proportional to the part restored. Use self-restoration at equality and accept indifferent funded offers.

* If $W\ge p$, H receives $Z$ even after refusing a shared expense. It declines every strictly positive contribution. A pays $p$ to continue.
* If $W<p$, A will leave the work undone after a refusal. It can ask H for up to $\min(Z,p)$. At a positive joint gain A requires the largest available contribution, keeping $W-[p-Z]_+$. Otherwise it can give up the restoration.

Thus A's actual loss from an omitted step, per unit omitted, is
$$
   D(W,Z;p)=
      \begin{cases}
        p & W\ge p,\\
        \min(W,[p-Z]_+) & W<p .
      \end{cases}                                                    \tag{2}
$$
Complete delivery is privately optimal exactly for $z\le D$. Prorating the quote or splitting it into differently priced sublots cannot raise returns above the per-unit maximum. In the first case the common order clears only at zero human cost. If A can cancel the private order *after* H refuses to pay, the last decision to cancel an individually profitable restoration is still incredible. A binding cancellation **before** asking is a different instrument.

A protocol for issuing a quote can be much less important than the ability to **make it stick**. Suppose the private price is $p_a$ and the shared price is $p_c$. When $W\ge p_a$, the most A will have to spend is $\min(p_a,p_c)$, and a human contribution is still refused. When $W<p_a$, use $\min(W,[p_c-Z]_+)$. These follow by the same two comparisons. An observable appointment that consumes private capacity before asking can change the first answer to the second, at its price.

## Exact requirements with two rounds

Set $r=s=2$, $n=2$, $\alpha_1=\alpha_2=1$, $\alpha_3=1/2$. Only step 2 has the paid restart just described. Work quantities can vary in the proposal. Require $X=Y=L>0$, thus both original gains are $L$. Fix $e=y_2\le L$, write $\beta=1+\theta$, and give A either an ordinary commitment only on the last lot ($\theta=0$) or genuine terminal concern ($\theta>1$). Include no device price in $L$ yet. Any feasible last input $x_2$ must satisfy $x_2\le e$. After the first producer delivery, the two future values are
$$
          W=2x_2+(\theta-1)e\le\beta e,\qquad
          Z=2e-x_2\ge e .
$$
Both inequalities bind at $x_2=e$. The loss $D$ weakly increases in $W$ and weakly decreases in $Z$. The limiting case $W=p$ uses the self-restoration convention. Hence the maximum supportable $y_1$ is exactly $D(\beta e,e;p)$. A negative $W$ cannot induce A to continue. At the maximizing last input set $x_1=L-e,y_1=L-e$. H's opening gain is $L$, and its last input test binds. A's original gain before device charges is also $L$. A schedule omitting the first exchange altogether is feasible at $e=L$.

The greatest total $Y$ supported at $e$ by this last input is
$$
          e+D(\beta e,e;p)=
          \begin{cases}
          e+p & p\le\beta e ,\\
          \min((1+\beta)e,p) & p>\beta e .
          \end{cases}
$$
It follows that the **least dependable final quantity**, after optimizing the schedule on either side of the switch, is
$$
  \boxed{\displaystyle
      e_*(L,p;\beta)=
       \begin{cases}
         L/(1+\beta) & p\ge L,\\
         \max(p/\beta,L-p) & 0\le p<L .
       \end{cases}}                                                 \tag{3}
$$
In the second region the upper branch $p>\beta e$ cannot cover $L$. In the first region $e=L/(1+\beta)$ attains the universal bound from $D\le W$. If gains rather than the totals are lower bounds of $L$ each, $Y\ge L$ is still necessary, and the same construction suffices. The result is for completing the promised work. A planned omission recovered by paying for a restart consumes the lost service as well as the payment. In the stated class the silent passage with the next part already available can be specified up front when a step is unused. For fixed terms this avoids the restoration cost. A different technology that also compensates the lost dated output belongs in the comparison.

At $L=1.8$ and $\beta=1$, the ordinary minimum as the replacement price **falls** is

| $p$ | 2 | 1.75 | 1.10 | 0.95 | 0.90 | 0.60 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $e_*$ | 0.90 | 1.75 | 1.10 | 0.95 | 0.90 | 1.20 | 1.80 |

At 1.10, a founder with $e=1$ can solicit help on failure, so the first service is worth skipping. At 0.95 it will pay alone anyway, and $e=1$ works. At 0.60 the repair is too cheap to support a first service of 0.8. If instead A genuinely values the named terminal use at $\theta=2$, it can sustain $L=1.8$ at $p=1.10$ using only $e=0.70$. The advantage depends on the price of the new interest, the other opportunities of both owners and the credibility of continuing under it.

Several optima are weak. At $p<L$ and $0<p$ the infimum for strict earlier incentives is approached by increasing $e$ slightly above the bound, choosing $x_2$ slightly below $e$, and setting $x_1=L-x_2$ as long as the chosen last obligation is below $L$. This gives $W>p$ and $L-e<p$ in the self-restoration regime. In the high-price regime with $p>L$, use $e$ just above $L/(1+\beta)$, keeping $W<p$ and $L-e<\min(W,p-Z)$. At $p=L$ the equality $Z=e$ is critical. With strict last H participation, $Z>e$ whenever this last step is used. Then $p-Z<L-e$, so the second case in (2) cannot sustain a positive first service. The strict infimum from that side moves to $e\ge L/\beta$ if obtained through self-restoration. At $\beta=1$ the entire producer obligation must then come at the end. Taking $x_2=e=L$ uses the H tie. If the opening input can activate the later opportunity without an intermediate producer delivery, the same total of human work can be split across the two dates to give H strict incentives. A different value of the user's last output or a small change in the work totals can matter at this boundary.
