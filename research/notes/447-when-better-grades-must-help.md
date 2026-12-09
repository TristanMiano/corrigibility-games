# When better grades must help

**E11, the cost of restricting an outsider's review.** An office may have to promise that obtaining extra positive grades can only improve the chances of approval. This is a simple way for constituents to check how their representatives exercise authority. It can be built into a limited interface. Under the imitation technology of [446](446-the-price-of-an-imitable-human-award.md) the price of the restriction has a different order of magnitude from the cost of unrestricted review. It leaves the same limiting chance of conflict.

Retain all that note's assumptions, in particular $\rho<\mu<1$ fixed, and impose $v_0\le\cdots\le v_n$. This includes every procedure on ordered samples that is nondecreasing in each bit, by coupling uniform subsets of successive sizes. A better count can also be rewarded with **the same** chance of success as before. We price reserved length here.

Write
\[
 H_n=\frac{\Delta}{\sigma}\sqrt{n\log n},\qquad
       C_m=\frac{b-\mu-\mu\log(b/\mu)}{z_0}>0,
              \qquad c=\frac{C_m\sigma}{\Delta},
\]
with $z_0,\sigma,b$ from 446. The least loss from $\mu-\rho$ before paying for trials is
\[
                   D_n^{\uparrow}\sim C_m/H_n.                     \tag{1}
\]
Even the best increasing rule therefore needs many more observations for a small given loss than the band in 446. If $h$ is the cost per reserved trial, let $N>1$ solve $N^3\log N=c^2/(4h^2)$. Then the best number is asymptotic to $N$ and the loss including fees is asymptotic to $3hN$ as $h\to0$. To see this, at $n/N\to u\in(0,\infty)$ the loss divided by $hN$ tends to $2/\sqrt u+u$, uniquely minimized at one. Ratios diverging in either direction away from that range are excluded by the fee or the first term of (1), with bounded samples excluded as in 446.

## The price of a nearby fake for any increasing rule

At a positive optimal offer $z$ approaching the ceiling, $A'(z)\to b>\mu$. At $p=q+\Delta w$ the derivative can be written
\[
  A'(w)=(1-\rho)\Delta n\sum_{j=0}^{n-1}
              (v_{j+1}-v_j)\Pr_{n-1,p}(K=j).
\]
The coefficients inside the sum are nonnegative and add to at most one. Put $p_z=q+\Delta z$. For any fixed $\epsilon>0$ discard all indices below
\[
      (n-1)p_z-(1+\epsilon)\sigma\sqrt{n\log n}.
\]
Their combined contribution to the derivative at $z$ is $o(1)$. Indeed the largest mass there is at the closest integer to the cut from below. By the factorial estimate in [440](440-how-much-review-buys-a-large-share.md), $n$ times this mass is bounded by $n^{1/2-(1+\epsilon)^2/2+o(1)}$. Here $p_z\to p_0$ is interior.

At $w=z+u/H_n$ for bounded $u\ge0$, the mass ratio relative to $p_z$ increases with $j$. At the smallest retained integer its logarithm is
\[
         \frac{j-(n-1)p_z}{p_z(1-p_z)}\frac{\Delta u}{H_n}
                    +O(n/H_n^2)=-(1+\epsilon)u+o(1)
\]
uniformly on bounded intervals. Consequently, integrating the derivative bound and then letting $\epsilon$ decrease to zero gives
\[
   \liminf H_n\{F(z+u/H_n)-F(z)\}
                      \ge b(1-e^{-u})-\mu u .
\]
The right side is largest at $u_*=\log(b/\mu)>0$. Since the gain from any full imitation over $F(z)$ is bounded by $s z$ from 446, this proves (1)'s lower bound. The discarded derivatives cannot cancel the retained terms. That sign is the critical difference from a two-sided test.

## An increasing rule achieving the price

Set $s=(C_m+\epsilon)/H_n$, $W=\rho+n^{-2}$ and $z=1-W/(\mu-s)$. On a review require a high enough count, allowing a fractional grade at the boundary. Even then approve only with a common probability $\alpha$ to be determined. For the unscaled upper-tail probability $B(w)$ choose the cutoff so that
\[
             \frac{B'(z)}{B(z)}
                    =\frac{\mu-s}{(1-z)(\mu-s-\rho)}.               \tag{2}
\]
This is feasible for large $n$. Removing the lowest counts first raises the conditional score continuously from zero to $n\Delta/p_z$. The right side tends to a positive finite number. We need two more facts about this choice.

1. $B(z)\to1$. At a cutoff a bounded number of standard deviations below the mean the log derivative has order $\sqrt n$ by the local mass estimate. This holds for every such fixed distance. The chosen cutoff therefore lies below the mean by a diverging number of standard deviations.
2. The boundary is $(n-1)p_z-(1+o(1))\sigma\sqrt{n\log n}$. Indeed $B'(z)$ has a finite positive limit by (2). Its derivative formula uses $n\Delta$ times a mixture of two adjacent binomial masses. Both would give diverging derivatives at a relative distance $1-\delta$ and vanishing derivatives at $1+\delta$ for any fixed $0<\delta<1$ by the calculation above. On the lower side the individual masses increase toward the mean. This pins down the relative distance.

Use $\alpha=(\mu-s-\rho)/[(1-\rho)B(z)]\to\gamma<1$. Then $A=\rho+(1-\rho)\alpha B$ has the required height and slope. The same ratio calculation, now for both adjacent masses, gives $A'(z+u/H_n)\to b e^{-u}$ uniformly on bounded intervals in $u$. From the higher of the two mass modes in the **probability parameter** onward, $A'$ decreases strictly. More explicitly these modes are $j/(n-1)$ for the contributing indices $j$. On this upper range $T$ is strictly concave and has its maximum at $z$. The derivative $F'$ vanishes just once, at $z+(u_*+o(1))/H_n$. Integrating, the maximum gain from $F(z)$ is $(C_m z_0+o(1))/H_n$. This is strictly below $s z$.

Below that higher mode, if $w\to z_0$ the reviewed tail probability is at most $1/2+o(1)$ by comparison to its value at the mode and the binomial limit. This makes both returns strictly inferior. For $w$ bounded away below $z_0$ the tail probability is exponentially small, so even the zero offer earns less than $W$. The other amounts were covered by the upper range. This proves strict implementation and (1).

The political or technical constraint on the office requires a separate justification. It can be inexpensive to compare a count to one threshold and draw a public lottery. A second comparison is arithmetically cheap too. What the unrestricted rule buys is the authority to reject very high counts while accepting intermediate ones. Unless that difference in authority or implementation really exists, charging the higher price to H would be unwarranted. Both rules still rely on the earlier right to commit and the inability of applicants to buy an exception. An easier binding direct payment can make the exercise of either rule unnecessary.
