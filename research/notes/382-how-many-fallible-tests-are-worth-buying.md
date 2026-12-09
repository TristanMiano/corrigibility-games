# How many fallible tests are worth buying?

**E11, price of reliable coordination.** Under independent measurement errors on genuine service, even a very accurate gate must sometimes refuse an honest offer to discourage small reductions in service. That lost output has a price. Here we optimize the number of reserved trials, the entire release rule and the privately chosen degree of concern. This gives a quantitative way to compare two pairs that can already induce nearly complete service.

Use the [one-order game](369-a-release-that-depends-on-the-action-it-buys.md) and [fallible trials](380-when-even-a-good-order-can-fail-its-pilot.md). Hold $0\le q<a<1$, $\Delta=a-q$, the cheapest price $0<k<r=g-C(1)$, commissioning charge $f$ and production fixed. The average return to full release and service is $S_1=S(1)>0$. Write $\sigma(p)=\sqrt{p(1-p)}$ and set
\[
  u(z)=\frac{c(z)}{\Delta D(z)},\qquad D(z)=g-C(z),\qquad
  A_* = S_1 \sigma(a) u(1),\qquad w_n=(n\log n)^{-1/2}\quad(n>1).
\]
The physical capacity is ample in this comparison. Let $h$ be the opportunity cost of reserving each test in project units, with the same units throughout the limit. Treat every funded alternative to this channel as earning less than $S_1-k-f$ by a fixed positive margin, including unconditioned sale or the best independently enforced exchange. At a higher alternative return the comparison goes the other way.

As $h\downarrow0$, **every** jointly optimal purchase on the channel satisfies
\[
 \begin{split}
  \frac{n_h}{N_h}&\longrightarrow 1,\qquad
  N_h=\left(\frac{3A_*^2}{8h^2\log(1/h)}\right)^{1/3},\\
  S_1-k-f-J_h&\sim 3hN_h,\qquad
  1-\pi_h\sim 2hN_h/S_1,\qquad 1-z_h=o(hN_h).
 \end{split}                                                         \tag{1}
\]
Here $\pi_h$ is the chance of releasing the order and $z_h$ is conditional performance. If $c$ is Lipschitz near the hardest job, then $z_h=1$ exactly for every sufficiently small $h$. A steep continuous increase right at the end can favor a small, genuine limitation of the scope of service. The final section gives a sharp example. The price $k$ determines which controller is used, subject to feasibility. An ordinary operator with identical signals and a lower fee obtains the same asymptotic benefit.

## The least rejection that buys a specified cutoff

For a target $z$ close to one put $p=q+\Delta z$, $u=u(z)$. For a rule with release probability $A(p)$ as a function of the grade probability, the incentive against a small reduction in service requires $A'(p)\ge u A(p)$. Equality is necessary at an interior target. Define
\[
     \Pi_n(p,u)=\max \{A(p): 0\le f_s\le1,\quad A'(p)\ge u A(p)\}.
\]
The success count has binomial law $b_s^n(p)$. Its score $s_m(p)=(m-np)/\sigma(p)^2$ increases with $m$. To maximize release, remove the lowest counts first until the derivative constraint just binds. This follows by exchanging equal masses from lower to higher scores at fixed release. For large $n$ there is enough positive weight because the top score exceeds $u$. Setting the constraint slack cannot maximize mass, since the rule releasing everything violates it. Thus use full release above an integer $m$, release with fraction $\xi$ at $m$ and none below. Except for two representations of a whole threshold, this determines the mass uniquely.

Uniformly on compact rectangles with $p$ interior and $u$ positive and finite,
\[
  np-m\sim \sigma(p)\sqrt{n\log n},\qquad
  1-\Pi_n(p,u)\sim u\sigma(p) w_n .                                  \tag{2}
\]
To locate the threshold, test integer cutoffs nearest $np-(1\pm\epsilon)\sigma(p)\sqrt{n\log n}$ for any small fixed $\epsilon>0$. Each of their release masses tends to one by the variance bound. At the lower cutoff the derivative of release tends to zero, and at the higher cutoff it diverges. Indeed for a threshold accepting from $l$ the derivative is $n b^{n-1}_{l-1}(p)$, of order $\sqrt n\exp(-(1\pm\epsilon)^2\log(n)/2)$ by [(3) of 381](381-when-checking-and-imitation-improve-together.md). The mean score of the accepted mass is increasing in its threshold. This proves the first equivalence and $\Pi_n\to1$.

At the binding fractional threshold the derivative is a convex combination of the derivatives for $l=m,m+1$. They equal $m b_m^n(p)/p$ and $(n-m)b_m^n(p)/(1-p)$, respectively. Thus $b_m^n(p)\sim u/n$. For the lower tail below or through $m$, set $\varepsilon_n=(np-m)/(n\sigma(p)^2)$. The successive ratios going down from $m$ start at
\[
  \frac{b_{m-1}^n}{b_m^n}=\frac{m(1-p)}{(n-m+1)p}
             =1-(1+o(1))\varepsilon_n
\]
and decrease. The same approximation holds uniformly down to $m-\lfloor L/\varepsilon_n\rfloor$ for any fixed $L>0$, since $1/(n\varepsilon_n^2)\to0$. Geometric summation gives an upper bound asymptotic to $b_m^n/\varepsilon_n$ and a lower bound asymptotic to $(1-e^{-L})b_m^n/\varepsilon_n$. Send $L$ to infinity. Including a fraction of the last atom changes the total by a negligible amount. This proves (2).

For $z$ uniformly near one the probability of that threshold under withholding tends to zero by separation of means. Hence $D(z)\Pi_n-g A(q)>k$ for all large $n$. The derivative equality and the log-concavity proof in 380 then give a **unique maximizing service probability** under this gate. It follows that $\Pi_n$ is the actual highest implementable release at every such target, including one. The need to reject some honest orders comes from small private reductions, even when pure imitation is very easy to distinguish.

## Investment and output

Let $G_n$ be the maximum gross $\pi S(z)$ attainable on a working order at capacity $n$, with all $n$ charged. Large $n$ gives $G_n\ge \Pi_n(a,u(1)) S_1\to S_1$. Therefore every maximizing sequence has $\pi,z\to1$, since $S$ is strictly increasing. Existence for large $n$ follows by restricting to a closed neighborhood of one and using the preceding continuous fractional-threshold formula. Bounded $n$ cannot approach this return. A subsequence would give a limiting rule releasing with certainty at one, hence at every count by full support, with zero derivative in violation of the incentive test. Applying (2) along the maximizing sequence and comparing with the full-service rule yields
\[
  S_1-G_n\sim A_*w_n,\qquad 1-\pi_n\sim \sigma(a)u(1)w_n,\qquad
                        1-z_n=o(w_n).                               \tag{3}
\]
In detail $S_1-\pi S(z)=S_1(1-\pi)+\pi(S_1-S(z))$. The first term alone asymptotically uses the entire loss allowed by full service. The second is at least $\pi(B-c(1))(1-z)$.

A purchase near $N_h$ approaches the limiting net surplus, so an optimum buys a diverging number of tests. Its shortfall is $hn+S_1-G_n$. At $n$ near $N_h$, $\log N_h\sim(2/3)\log(1/h)$ and $A_*w_{N_h}\sim 2hN_h$. At $n/N_h\to x\in(0,\infty)$ the scaled shortfall tends to $x+2/\sqrt{x}$ in units of $hN_h$. The expression has its unique minimum of three at one. Ratios going to infinity have divergent scaled price, and ratios going to zero have divergent scaled rejection loss by (3) and monotonicity of the logarithm. Integer rounding has vanishing relative effect. This proves (1). In particular most of the leading cost of using this interface is **lost production** on otherwise honest orders. A hard work budget much smaller than $N_h$ cuts attainable earnings even when the monetary charge is low.

## Full or nearly full?

A first-order loss estimate alone cannot decide this question. Differentiate the fractional formula **within** a region where the boundary count $m$ stays fixed, using $A'(p)=uA(p)$ to eliminate the derivative of the mixing fraction. Primes on $A$ keep that fraction fixed. Then
\[
     \partial_u\Pi_n=\frac{\Pi_n}{s_m-u},\qquad
     \partial_p\Pi_n=\frac{A'(p)s_m-A''(p)}{s_m-u}.                  \tag{4}
\]
For the two whole thresholds the ratios $A''/A'$ are respectively $s_m-1/p$ and $s_m+1/(1-p)$ by logarithmic differentiation of the derivative above. The mixture's ratio lies between them. Hence uniformly as in (2)
\[
 \partial_u\Pi_n\sim-\sigma(p)w_n,\qquad |\partial_p\Pi_n|=O(w_n).
\]
These bounds integrate along either coordinate. The formula is continuous at changes of threshold and has finitely many pieces on each line, as the relevant inequalities are polynomial in $p$ or affine in $u$ for fixed $n$. Consequently, if $c$ is Lipschitz near one, the possible gain in release by stepping back to $z$ is at most a constant times $w_n(1-z)$. The lost conditional output is at least $(B-c(1))(1-z)$. Full service wins strictly for large $n$.

For a different setting take strictly increasing costs with
\[
             c(1)-c(1-x)= H_0 x^\alpha+o(x^\alpha),
                   \qquad H_0>0,\quad 0<\alpha<1 .
\]
This can arise from a thin upper tail of difficult tasks when the density of physical costs tends to zero at its finite upper endpoint. A smooth positive density there instead gives a locally Lipschitz quantile. Now $u(1)-u(1-x)\sim H_0 x^\alpha/(\Delta r)$. Integrating (4) first in $u$ then in $p$ shows that relative to full service the optimal gross gain at $z=1-x$ changes by
\[
   (1+o(1))D_* w_n x^\alpha-(1+o(1))(B-c(1))x,\qquad
           D_*=\frac{S_1\sigma(a)H_0}{\Delta r},
\]
as $x\downarrow0,n\to\infty$. The effect of moving $p$ is $O(w_n x)$, negligible. At scale $x=w_n^{1/(1-\alpha)}y$ the limiting objective after dividing by that scale is $D_*y^\alpha-(B-c(1))y$. Its unique maximizer is positive. Larger orders of $x$ give negative change, smaller orders give negligible gain. Therefore
\[
  1-z_n\sim
  \left(\frac{\alpha D_* w_n}{B-c(1)}\right)^{1/(1-\alpha)} .
\]
The decision trades off service on the rarest expensive requests against how often the deal proceeds at all.

In applying (1) to a pair, the decisive inputs are the cost of **independent** tests, the separation $\Delta$, the genuine error variance, and the private cost of the hardest obligations relative to the supplier's return. A buyer pays for evidence if it captures enough of the increased joint output. With transferable advances the formation game can make that happen. When a supplier can choose its own measurement errors, or a constituency cannot fund the advance, these returns need to be recomputed. This calculation grants neither a market for independent trials nor an unlimited ability to bind the submitted choice.
