# What can future business pay for?

After Red has copied Blue's method, Blue might still develop a stream of improvements. How much of the cost of the original lesson can the **prospect** of those improvements cover? Count the service Red would actually lose by walking away. A high rate of innovation and a high rate of learning to do without Blue have opposite effects.

## The two clocks

Take [the last shift](290-what-would-red-still-choose-after-the-last-lesson.md) as a recurring production season. Discount by $\eta\in(0,1)$. A window for further improvements is open at the first shift after disclosure. Conditional on being open, it remains open next season with probability $\rho$, independently of actions and earlier draws. Put $\beta=\eta\rho\in(0,1)$. A replacement technical standard, or Red finally mastering how to improve the process alone, can close the window. Both continue producing the copied product after closure. Separate the **duration of profitable contact** from the life of the plants.

Here are the physical and institutional premises.

* While the window is open Blue chooses how much assistance $e\in[0,1]$ to supply this season, at blue production cost $c(e)$, continuous, increasing and convex with $c(0)=0$. Red gets $ge$ extra red output, $g>0$, even if it refuses all payment. Think of a batch calibration learned from Blue's trials. Its benefit expires with the batch. Blue must do the trials before Red diverts any of the resulting work. Neither can pledge that work in advance. Each can observe quantity, delivery, the window and the standing of the relationship. Effort cost comes out of earlier work and is sunk at routing.
* Without a contest current returns are $a+ge-C(t), b+t$ before the trial cost, with $C$ and $T$ as in the one-shift plant. The same conversion technology operates even at $e=0$. If either contests, expected outputs are $a+ge-d,b+h$ where $0\le h<T$, $d>C(h)$, $a>d$. This can be the one-destination lottery with total $a+b+ge-(d-h)$, probability of Red control $(a+ge-d)$ divided by that total, and work lost to recovery $d-h$. Both physical capacity and relative control can increase with a successful calibration. Each batch has its own recoverable input and neither local victory nor local defeat disposes of the firms' other plants.
* Either can close dealings permanently before assistance or after seeing it. Current routing and contest remain available. With contact severed each still operates its own regular orders and can force a contest at a shared batch. No future help is possible. One implementation is dismantling a testing connection and redeploying the specialist crew elsewhere. Permanent loss of this channel, observability of withdrawal, and the potential for indefinitely many fresh batches matter. Reconnection is a substantive repair to test.
* Red proposes the routing and Blue can assent or contest as before. A final batch after notice of separation is played with no further rewards or sanctions contingent on that batch. For example the regular sites will thereafter be served by separate crews unable to observe that batch. The old firms can always secure their independent continuation by leaving. In the ordinary game each cares exclusively about its own discounted product.

After separation the static settlement is $t=h$, giving the independent baseline $a-C(h),b+h$ plus any already-earned boost. A payment exactly at Blue's floor is accepted. A firm closing contact can thus secure its baseline and Red can also keep the current boost. The same baseline is available after the window closes naturally. Even allowing public relational play with no further services, a stream costing Red strictly more than the baseline in present value cannot be enforced against that exit.

## Reduce all public histories to a first order and a repeating order

Let $x=t-h$, $H=T-h$, $K(x)=C(h+x)-C(h)$ on $[-h,H]$. Compared with the baseline, a settlement costs Red $K(x)$ and adds $x$ to Blue's output. Contest adds zero to Blue and costs Red $d-C(h)>0$. Count a contest as $x=0$ for lower bounds on Red's spending. A history after separation can be padded with zero excess returns. Under perfect public observation, take expectations over all mixing and all independent public signals.

Measure an incremental value $v$ in **window units** by multiplying its actual discounted value by $1-\beta$. Thus an extra unit on each still-open date is worth one. For mixed histories the weights on dates, conditional on the window still being open, are $(1-\beta)\beta^j$. Separation before natural closure is included as subsequent zeros. With no upgrades left, Blue can secure its baseline and Red its own. Average additional blue delivery must be nonnegative and convexity requires Red's average cost at least $K$ of that delivery. Hence there is no excess return to add after natural closure, even with contingent play. This argument uses expected returns, strict convexity and the strictly costly contest.

**Attainable frontier for original preferences.** Every equilibrium return pair is weakly dominated by one obtained with just four numbers, first effort and delivery $e_0,x_0$, followed while open by constant $u,x$. Conversely the following four-number plans are supportable. Use $e_0,u\in[0,1]$, $0\le x_0,x\le H$ and require
\[
\begin{aligned}
 x&\ge c(u), & K(x)&\le\beta g u,\\
 B&=(1-\beta)[x_0-c(e_0)]+\beta[x-c(u)]\ge0,\qquad
 &(1-\beta)K(x_0)&\le\beta[gu-K(x)].                    \tag{1}\\
 R&=(1-\beta)[g e_0-K(x_0)]+\beta[gu-K(x)] .
\end{aligned}
\]
Here $B$ is the amount left to pay for the lesson once all new help is covered, $R$ the student's gain over independent operation. Delivery and effort belong to different parties. A debt to the teacher at disclosure requires $B$ to cover that debt in the same units. A release with strictly positive Red surplus from copying alone can be financed even at $R=0$.

**Sufficiency.** On an observed deviation close the relationship and apply the independent settlement, retaining any boost supplied. After the first date, Blue prefers continuing to exit by $x\ge c(u)$. Red could take today's help and cancel, so needs $K(x)\le\beta gu$, equivalently today's cost is covered by the discounted stream of **net** future benefits. The first-date exit comparisons are the second line of (1). At routing, Blue has already paid for the trials and prefers the assigned extra $x_j\ge0$ and a nonnegative continuation. If Red proposes a different routing, Blue takes its best current action with contact closed. No deviation gives Red more than exit. Public closure makes carrying out the fallback individually rational. The same strategies after all other histories and bounded discounting give sequential incentives. There can also be an equilibrium in which the relationship never begins.

**Necessity up to weak domination.** At any history just before help is chosen, write $v$ for expected window-weighted effort on that tail, $f$ for expected immediate effort and $m$ for expected window-weighted excess delivery. Blue can leave, so $H\ge m\ge c(v)$ by convexity. Red can leave after receiving help, securing at least $(1-\beta)gf$ in window units. Jensen's inequality for conversion, including the contest bound, gives
\[
                   gv-K(c(v))\ge (1-\beta)gf.                    \tag{2}
\]
Let $v_*$ be the supremum of these mean efforts over continuation histories of the equilibrium, including the beginning. Since $v\le(1-\beta)f+\beta v_*$, (2) implies $K(c(v))\le\beta g v_*$. Take a sequence approaching the supremum. By continuity and convexity, with zero feasible, **every** such tail satisfies
\[
                  c(v)\le H,\qquad K(c(v))\le\beta g v.          \tag{3}
\]
The inequalities extend to mixtures of tails by convexity. Applying an incentive constraint just to an average season without this step could incorrectly rule out growing relationships.

Now average the first date and the remaining tail separately to obtain $e_0,u$ and raw averages $y_0,y$ for excess deliveries. Put $m=(1-\beta)y_0+\beta y$. Blue's zero floor on the tail requires $y\ge c(u)$. Its overall zero floor gives $m\ge(1-\beta)c(e_0)+\beta c(u)$. The first exit option for Red gives
\[
                 (1-\beta)K(y_0)+\beta K(y)\le\beta gu.         \tag{4}
\]
Choose $x=\max\{m,c(u)\}$ and $x_0=(m-\beta x)/(1-\beta)$. If $m\ge c(u)$ this is simple pooling. Otherwise $x_0\ge c(e_0)$, and moving $y$ down to $c(u)$ brings the two quantities closer together. In both cases the new pair is nonnegative, within capacity, and has weakly lower weighted conversion cost. Equation (4) proves Red's first constraint. For the repeating constraint use $K(m)\le\beta gu$ by (4) if $x=m$, and (3) otherwise. Convex effort cost similarly makes Blue weakly better off. This proves (1) without assuming constant service, on-path peace, or a fixed number of payments in advance.

## A sharp ceiling on the price of the lesson

Write $X(z)=\max\{x\in[0,H]:K(x)\le z\}$. With original goals the most transferable amount in window units is
\[
 \boxed{ B_{\max}=\max_{\substack{0\le u\le1\\ c(u)\le X(\beta gu)}}
                    [X(\beta gu)-\beta c(u)]. }                 \tag{5}
\]
Indeed (4) caps the mean delivery at $X(\beta gu)$. Drop nonnegative first effort cost. To attain the bound supply **no first improvement**, start paying at once and deliver $x_0=x=X(\beta gu)$ while open. From the second date supply $u$. The student willingly pays for access to the future. The first payment is a genuine order produced with the copied process. It could not have been posted before teaching. The teacher can receive more toward the old debt than under an arrangement requiring the same help at every date. This maximizes Blue's return subject to equilibrium, not necessarily Red's preferred contract. For Red's best offer maximize $R$ in (1) subject to the required $B$.

For linear $c(u)=ku$, $k>0$, assume $C$ has a right derivative at $h$. A strictly positive price is possible exactly when
\[
                          \beta g>k C'(h).                      \tag{6}
\]
Strict convexity makes $K(ku)>ku C'(h)$ for $u>0$. Conversely a sufficiently small positive $u$ works under the strict inequality and yields at least $(1-\beta)ku$. In actual present value divide (5) by $1-\beta$. For each fixed feasible $u$ this gives
\[
              c(u)+\frac{X(\beta gu)-c(u)}{1-\beta}.
\]
A longer expected window increases this expression weakly and enlarges the feasible set. When $\rho$ falls because the student learns how to replace the next service too, this ordinary source of payment shrinks. The physical gain from the **original** copy can rise at the same time.

### How much help does a buyer order?

Suppose $c(u)=ku$, $K(H)\ge\beta g$, $X=X(\beta g)$ and $\beta g\ge kK'(X)$. Then $X>k$ by strict convexity and the maximum in (5) occurs at $u=1$. To see the latter, increasing $u$ by $\Delta$ buys at least $\beta g\Delta/K'(X)\ge k\Delta$ additional delivery and adds only $\beta k\Delta$ to the cost. For a required net payment $z\in[0,X-\beta k]$ put
\[
         Q=\min\{1,(X-z)/k\},\quad e_0=(Q-\beta)/(1-\beta),
         \qquad u=1,\qquad x_0=x=z+kQ .
\]
These choices maximize $R$ at $gQ-K(z+kQ)$. For any plan with mean effort $q$, covering the bill requires mean delivery at least $z+kq\le X$ and gives Red at most $gq-K(z+kq)$, strictly increasing through $Q$. The displayed plan satisfies (1) and attains that bound. The first order of help falls continuously to zero as the unpaid bill rises from $X-k$ to $X-\beta k$. A buyer needing a very large transfer to its teacher can choose a slow start even when useful technical assistance is available immediately.

This result prices an entire public equilibrium frontier. It presumes the founders can coordinate on the indicated equilibrium, with an exit that removes future access and a known duration law. A guaranteed last date with zero subsequent aid instead forces the independent outcome on that date and, by backward induction, on every earlier date with freely renewable contact and the same exit. The induction compares the incremental incentive to pay after each boost. Advance purchase of trials, a pledge of future orders, or a change to preferences modifies the induction step. The comparison with these methods is developed [next](305-will-red-keep-paying-after-the-upgrades-end.md).
