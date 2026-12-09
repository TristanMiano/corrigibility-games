# How much can a trace of the review change?

**E11, a sharp range without assuming a distribution of intelligence.** A reviewer might really be able to base approval on this program's behavior on some occasions. A sufficiently capable recipient can also sometimes tell when the reviewer was going to approve anyway. What fraction of opportunities then earn service? We can give exact bounds knowing just the frequency of effective conditioning and the stakes. Seeing more of the review can **increase** cooperation when the alternatives looked hopeless, and reduce it when the original answer was already favorable.

Start with (1) of [400](400-what-if-this-very-computation-answered-differently.md). On mass $\delta$ of otherwise identical opportunities the grant follows the result of the actual computation at the actual potential live input. Call these responsive. In the remaining $1-\delta$ the grant occurs regardless of the answer. There are no other sources of release in this note. A trace seen by the decision holder, at both the corresponding call and delivery, changes the assessed probability $P$ that this is a responsive opportunity. It can summarize evidence about time spent reviewing, the relevant part of the program being consulted or the resources available to test it. The trace distribution is specified before choosing the output. A trace that distinguishes the live call from the reviewed call changes the input matching as in (2) of 400 and has a different analysis.

Suppose release is worth $g$ above the recipient's alternative. Fulfilling the useful request costs it $0<c<g$. Write $\rho=c/g$. These are amounts in the recipient's prior evaluation. The sender receives $B>d>0$ for fulfillment at release cost $d$, plus fixed price $f\ge0$ before knowing which opportunities would be served. This is one released batch. For a genuinely changed controller the cost includes the price of actually installing the new preference. For an operation fully under the earlier decision's control substitute the cost of the best ordinary equivalent.

## Exact ranges

At a trace with responsiveness posterior $P$ the holder gains $gP-c$ by delivering, so it delivers exactly above $\rho$, with either action admissible at equality. Let $I$ indicate this choice. The **unconditional** mass earning actual delivery is $D=E I$. Put $X=E[PI]$. The launch probability is $A=1-\delta+X$, since only responsive opportunities with a withholding answer decline. The recipient and sender earn $gA-cD$ and $BD-dA-f$ respectively.

For every possible experiment generating traces, and with endpoint ties allowed, the joint range is exactly
\[
 \begin{split}
    \max(0,(\delta-\rho)/(1-\rho)) &\le D\le\min(1,\delta/\rho),\\
    \max(\rho D,\delta-\rho(1-D)) &\le X\le\min(D,\delta).             \tag{1}
 \end{split}
\]
To prove necessity, conditional on service the posterior is between $\rho$ and one. Conditional on withholding it is between zero and $\rho$. The two groups have responsive mass $X$ and $\delta-X$. Asking for these two intervals to have a common solution gives the range for $D$. Conversely, construct a trace with one value on the service group of mass $D$, containing $X$ responsive and $D-X$ automatic launches. A second value has masses $\delta-X$ and $1-\delta-D+X$. These are nonnegative and have the requisite posteriors. Omit zero-mass cells. At identical posterior values exactly equal to the cutoff the computation can distinguish the two trace values and choose either tie action. With strict responses the endpoint statements requiring indifference are bounds or limits.

The sender's **least and greatest** net returns across those experiments are
\[
 \begin{split}
 V_{\min}&=(B-d)[(\delta-\rho)/(1-\rho)]_+-d(1-\delta)-f,\\
 V_{\max}&=B\min(1,\delta/\rho)-d-f .                                 \tag{2}
 \end{split}
\]
For the minimum take the largest $X$ at each $D$. The return increases with $D$ on either piece since $B>d$. At the lowest feasible $D$ one has $D\le\delta$, so $X=D$. For the maximum take the smallest $X$, whose slope is $\rho$ on the relevant interval, then the largest feasible $D$. This gives $X=\delta$. Both extremes follow from two trace values. In particular if $B-d>f$, strict profitability under **every** such trace technology and tie choice holds iff
\[
        \delta>1-\frac{(B-d-f)(1-\rho)}{B-\rho d}.                   \tag{3}
\]
The worst experiment for the sender can pool just enough responsive calls with the automatic ones to make that group refuse. It need not be perfect information for the recipient.

## What the holder learns

At no information $\delta>\rho$ gives service everywhere and $\delta<\rho$ gives none. With complete disclosure of which reviewer is effective, the recipient serves exactly the responsive fraction. Thus disclosure decreases $D$ by $1-\delta$ in the first case and increases it by $\delta$ in the second. For any refinement in which the old signal can be recovered by discarding information, the recipient can always keep its previous mapping. Its optimized value rises weakly. More explicitly its gain above simply taking all automatic releases is $E[(gP-c)_+]$. Conditioning on the old observation and applying the maximum to the conditional mean proves the comparison. The two examples show why the sign for actual delivery can differ even with no change in preferences.

Take $g=5,c=3.5$, consistent with a definite three-unit task and a half-unit installation bill, $B=12,d=5,f=0.2$. The cutoff is 0.7. At $\delta=0.8$ the absence of any trace gives full service and a sender return of 6.8. Complete disclosure gives service on 0.8 and a return of 4.4. The lower bound on service is only one third and the sender can receive as little as $7/3-1-0.2$. At $\delta=0.5$ the holder refuses when it cannot tell the cases apart. Complete disclosure makes half the offers work, giving the sender $6-5-0.2=0.8$ and a positive reason to try the channel. Thus a more informative trace can restore an order that both parties would otherwise abandon. The recipient's improved modeling ability can narrow a coordination gap with the people who issued the grant.

## What the numbers would have to mean

This is a prior over possible **dependences of one specified computation** on a particular review. The marginal approval rate over all programs is not an estimator of $\delta$. In practice, one needs to know how much of the grant is at stake, how often the relevant call really governs it, and which evidence about the actual review remains accessible. If the zero answer would trigger a delayed release by someone else with almost the same benefit, the relevant $g$ can be small. If a very small amount of product would meet the request, $c/g$ can be small too. The assumptions about signal design here describe a mathematical range. No agent has yet been shown able or willing to choose its favorable end.
