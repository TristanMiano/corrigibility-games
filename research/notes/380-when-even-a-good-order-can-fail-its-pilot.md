# When even a good order can fail its pilot

**E11, C1 with errors on both sides.** A reliable partner can get a bad reading, and an unreliable partner can pass. Insisting on a perfect record can throw away most of the return from agreement. There is an exact alternative. For the [one-order technology](369-a-release-that-depends-on-the-action-it-buys.md), one cutoff on the number of favorable grades, with a lottery at one count, suffices to maximize the total return under increasing gains. A second result below handles contracts deliberately buying only part of the service.

Let $0\le q<a<1$, $\Delta=a-q$, $p(z)=q+\Delta z$ and $D(z)=g-C(z)>0$. There are $n\ge1$ independent grades. Write $b_s(p)=\binom ns p^s(1-p)^{n-s}$ and denote the release probability given $s$ successes by $f_s\in[0,1]$. Averaging over permutations loses nothing because the conditional distribution over grade strings at fixed count is uniform for every $z$ at which the count is possible. Thus
\[
      A_f(z)=\sum_s f_s b_s(p(z)),\qquad
      W_f(z)=A_f(z)D(z)-k{\bf1}_{z>0}.                              \tag{1}
\]
The bidder will choose the best alternative including withholding at zero cost. The actual ranking delivering a chosen probability and the ordinary cutoff that can match it are as in 369. Charge the same reserved work, gate complexity and installation price across these decisions for now.

## Why an upper threshold suffices for the joint optimum

Fix a positive best reply $z$ with release probability $\pi>0$. Fill the capacity of the largest success counts first under $b_s(p(z))$, down to mass $\pi$. Call the resulting rule $f^+$. For any $y<z$ the ratio $b_s(p(y))/b_s(p(z))$ decreases with $s$. Thus moving accepted mass to the right can only reduce release for $y$. For $y>z$ the same operation can only increase it. This is the likelihood-ratio ordering, proved here by taking ratios of successive binomial probabilities. At $p(y)=0$ use the limiting point mass.

The supplier at $z$ has its old payoff under the new rule. No smaller cutoff, including the costless fake, can improve over that payoff. There is a best reply $z^+\ge z$. Full support at the reference point gives strict improvement against shorter cutoffs if positive mass was moved and the alternative distribution has interior parameter. A possible tie with withholding must still be checked. Because $f^+$ is increasing, $A_{f^+}(z^+)\ge\pi$. If the old joint gross gain $A_f(z)S(z)$ was positive and $S$ is increasing, the new one is at least as large. The new original supplier payoff also weakly rises. The sender may need a compensating transfer after a change of agreement. The conclusion is about a funded **total** with the stated tie convention. It also holds for strict incentives against the fake when they were originally strict.

In particular, even a rule that checks an arbitrary feature of the **order** in which the grades arrived cannot increase total earnings on these independent samples. A strategically different order of *purchases*, with payment for each additional test conditional on earlier results, has a different cost law. Correlated samples with dependence on the content of a particular test need a different likelihood ordering.

## A local incentive test that is also sufficient

For any nonzero log-concave sequence $f_s$ on a consecutive support, the function $A_f$ is log-concave in $z$ on the interior. Here log-concavity means $f_s^2\ge f_{s-1}f_{s+1}$ with no internal zero. In particular every upper threshold with one fractional boundary satisfies it.

*Proof.* Reweight independent Bernoulli trials with success parameter $p$ by $f_s$, where $s$ is their sum, and normalize by $\sum f_s b_s(p)$. Write $\mu$ and $\sigma_f^2$ for the resulting mean and variance of the sum. Conditional on a success on the first trial, the remaining count has weights proportional to $b^{n-1}_j(p)f_{j+1}$, against $b^{n-1}_j(p)f_j$ after a failure. The ratio $f_{j+1}/f_j$ decreases on the overlap. Extra support with the first trial successful is at the low end, and with it unsuccessful at the high end. Thus the former conditional mean is weakly lower. One direct proof pairs $h<j$ in the cross-product of the two means, using $f_{j+1}f_h\le f_{h+1}f_j$. By exchangeability any two distinct indicators have nonpositive covariance. If the first indicator is certain the variance bound is immediate. Consequently $\sigma_f^2\le\mu(1-\mu/n)$, also for $n=1$. Differentiating the log of the normalization twice gives
\[
  \frac{\sigma_f^2-\mu(1-p)^2-(n-\mu)p^2}{p^2(1-p)^2}
       \le-\frac{(\mu-np)^2}{n p^2(1-p)^2}\le0 .
\]
Composition with $p(z)$ proves the assertion. Since $D$ is positive concave and strictly decreasing, $\log D$ is strictly concave. Thus the positive-service problem for a threshold has at most one maximizing cutoff. The price of installing still requires a separate comparison at zero.

For full service put $r=D(1)$. A proposed release probability $\pi$ at $z=1$ is attainable iff the upper threshold of mass $\pi$ under $b_s(a)$ passes the two tests
\[
  \begin{split}
   &\sum_s f_s b_s(a)
          \left[r\Delta\frac{s-na}{a(1-a)}-c(1)\right]\ge0,\\
   &\sum_s f_s \left[r b_s(a)-g b_s(q)\right]\ge k .                 \tag{2}
  \end{split}
\]
Take $\pi>0$. The first is the one-sided derivative of the gross return at one. By the preceding argument it suffices against all positive reductions. The second compares with the fake. Strictness in the second excludes indifference with withholding. Necessity for some threshold follows by the rearrangement at one, or by observing that both coefficients per unit of accepted mass increase with $s$. Along the sorted list the two left sides are continuous, piecewise linear and concave in $\pi$. Scan the $n+1$ segments, intersect the two linear tests on each, and take the greatest feasible mass to maximize full-service gain. In particular the largest $s=n$ must have nonnegative first coefficient, so
\[
                       n\Delta r\ge a c(1) .                          \tag{3}
\]
Even when (3) holds, the scarcer truthful releases may be too few to pay for installation. The high-trust technology of [370](370-how-many-conditional-tests-buy-reciprocity.md) is the limiting case with all true mass at $n$.

## Buying precisely a partial service

A buyer with diminishing value for the last services may want the attainable frontier at $0<z<1$. Here the supplier can secretly choose both smaller and larger cutoffs, so the target is interior in its actual choice set. A binding physical limit on that choice would require only the corresponding one-sided derivative. A simple linear optimization suffices for a target, even with a continuum of deviations. Hold $p=p(z)$ fixed. Find $0\le f_s\le1$ satisfying
\[
 \begin{split}
     \pi&=\sum_s f_s b_s(p)>0,\\
     0&=\sum_s f_s b_s(p)\left[D(z)\Delta
                    \frac{s-np}{p(1-p)}-c(z)\right],\\
     k&\le D(z)\pi-g\sum_s f_s b_s(q).                              \tag{4}
 \end{split}
\]
Every implementing rule must satisfy (4), by optimality at the target and comparison with zero. Conversely **existence** of such weights suffices. One need not assume every optimizer of an arbitrary linear solver already has the required global property.

*Proof.* Preserve the mass and first moment of $w_s=f_s b_s(p)$, which preserves both $\pi$ and the derivative equation. Among all submeasures $0\le w_s\le b_s(p)$ with these two moments choose one minimizing the second moment. A minimizer exists by compactness. If two positive endpoints enclose an unsaturated count, remove small amounts at the two endpoints in a proportion that puts their mean at that count. Adding the removed mass there lowers the second moment strictly. Thus the minimizer fills a consecutive interval, with possibly fractional ends. Denote its support by $[l,h]$ on the integers.

For any convex function on counts, subtract the line through its values at $l,h$. The remainder is nonpositive inside and nonnegative outside. The minimizing measure has the largest possible weights in the strict interior and zero outside. Since the two measures agree on the line's integral, the new measure weakly reduces the integral of **every** convex function. At a singleton use a supporting line. In particular the likelihood ratio for any other delivery probability is an exponential of an affine function of the count, hence convex, also by a limit for zero success probability. The fake comparison is preserved. The new acceptance fractions are log-concave, with at most two fractional endpoints. The derivative equation and strict concavity of the log gross return make the proposed $z$ globally optimal among positive cutoffs. This proves sufficiency and preserves strict advantage over withholding where required.

This is a way to enforce an intermediate service probability without assuming that every cheaper or more favorable alternative was forgotten. When more performance is valuable to both parties in aggregate, the earlier upper-tail result avoids a spurious need to punish unexpectedly good readings. The interval result is useful when the target itself has to be preserved. It requires an implementable randomized rule on verified grades. Neither result establishes that the requisite samples can be obtained cheaply in an arbitrary human–AI interaction.
