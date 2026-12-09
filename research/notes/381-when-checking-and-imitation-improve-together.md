# When checking and imitation improve together

**E11, capability comparisons.** More trials and better imitation can change the credibility of a new preference in opposite directions. We can separate three regimes even when each individual measurement becomes less informative. When genuinely delivered service sometimes gets a bad grade, the critical size of a per-trial distinction is of order $1/\sqrt n$. When genuine delivery passes with certainty it can be as small as order $1/n$. Both are statements about a particular kind of evidence, with responsive opponents.

In [380](380-when-even-a-good-order-can-fail-its-pilot.md), fix $g$, $C$, $r=g-C(1)>0$, the positive price $0<k<r$, the return requirement $\gamma=c(1)/r$ and a true positive probability $0<a<1$. Put $\sigma^2=a(1-a)$, $q_n=a-\Delta_n\ge0$, $\Delta_n>0$ and
\[
                      d_n=\frac{\sqrt n\Delta_n}{\sigma}.
\]
For each experiment the grade technology applies to every subset of its $n$ observations. All grades remain independent conditional on a submitted probability. The alternative that withholds everything can imitate without an additional price in this comparison. First grant the full observation budget. We price its use below.

## Too little information to induce even a small positive change

For service probability $z$, under withholding the likelihood ratio for one draw has second moment $1+z^2\Delta_n^2/[q_n(1-q_n)]$ when $0<q_n<1$. Multiplication over independent draws and Cauchy–Schwarz bound the total variation distance by
\[
       \frac12\sqrt{\left(1+\frac{z^2\Delta_n^2}{q_n(1-q_n)}\right)^n-1}.
\]
To see why the factor one half appears, sum the positive differences of the two probability masses, whose total difference is zero. No randomized gate can increase its probability of release over the fake by more than that amount. A supplier gains at most $g$ times this difference before the fixed fee, since productive response costs are nonnegative. If $d_n\to0$, the displayed bound tends uniformly to zero for $0\le z\le1$. Eventually **no positive costly submission can beat withholding**, for any rule using up to $n$ samples. This covers ordinary and genuinely changed controllers at the same positive price on this channel. Direct ordinary control, other collateral and different evidence remain distinct opportunities.

## Enough information for nearly certain full service

If $d_n\to\infty$, set a first threshold halfway between $nq_n$ and $na$. Under true service it releases with probability tending to one and under withholding with probability tending to zero. Both follow from variance at most $n/4$ and the growing separation in standard deviations. Its derivative at one is nonnegative. The subtlety is that it may barely punish a **slight** reduction in service. To repair this, reserve a vanishing fraction of the decisions for a second test.

At the second threshold $m=\lceil na\rceil$, the derivative of the probability of at least $m$ favorable grades at $z=1$ is
\[
             \Delta_n n\, b^{n-1}_{m-1}(a)
                  \sim d_n/\sqrt{2\pi}.                             \tag{1}
\]
The derivative follows by differentiating the binomial tail and canceling consecutive terms. The asymptotic follows from Stirling's formula at the mean. Mix in this threshold with probability $1/\sqrt{d_n}$ for $d_n>1$. Release still tends to one for full service, to zero for withholding, and the local derivative diverges. Rearrange the accepted mass at one into a single upper threshold. By (2) of 380 this weakly improves both incentive tests, and ensures that the derivative test is globally sufficient against all the partial submissions. Thus a genuine change can be a strict best reply giving a release probability approaching one. If an ordinary alternative supplies identical incentives more cheaply, the same proof gives a reason to use that alternative.

## The transition at a fixed amount of information

Write $\phi$ for the standard normal density and $Q$ in this section for its upper tail. If $d_n\to d\in(0,\infty)$, define
\[
 \begin{split}
 R_d(y)&=rQ(y)-gQ(y+d),\\
 z_D(d)&:\quad d\,\phi(z_D)/Q(z_D)=\gamma,\\
 z_F(d)&=\log(g/r)/d-d/2,\\
 K(d)&=R_d(\max\{z_D(d),z_F(d)\}).
 \end{split}                                                        \tag{2}
\]
Then for $k<K(d)$ full service is inducible with strict comparison to the fake for all sufficiently large $n$. For $k>K(d)$ full service is eventually impossible on this interface. At equality, finite-sample terms decide. There is a **unique** critical $d$ for each $0<k<r$. This boundary concerns the full conditional choice, even when an honest order can be rejected. It need not be the smallest information level at which any order earns money.

*Proof.* A threshold at $m=na+y\sigma\sqrt n+o(\sqrt n)$ gives respective release probabilities tending to $Q(y),Q(y+d)$. Under the alternative the standard deviation is asymptotic to $\sigma\sqrt n$. The normal limits follow by the bounded independent central limit theorem, since both success probabilities stay in a compact subinterval of $(0,1)$. Formula (1) at this threshold tends to $d\phi(y)$ by the local binomial estimate. Randomizing at one boundary count changes neither limit. In detail Stirling's formula, for $p$ in that compact interval and integer $j=np+O(\sqrt{n\log n})$, gives
\[
 b^n_j(p)=\frac{1+o(1)}{\sqrt{2\pi np(1-p)}}
             \exp\left(-\frac{(j-np)^2}{2np(1-p)}\right).             \tag{3}
\]
Inserting the factorial approximations leaves the exponent $-n$ times binary relative entropy at $j/n$ relative to $p$. Taylor expansion about $p$ has a remainder $O(|j-np|^3/n^2)=o(1)$ uniformly in the stated window, proving the estimate. The local limit here only needs bounded $y$.

The two tests become $d\phi(y)\ge\gamma Q(y)$ and $R_d(y)\ge k$. The hazard $\phi(y)/Q(y)$ increases strictly from zero to infinity. Differentiating gives the hazard times its excess over $y$, positive since $\phi(y)=\int_y^\infty x\phi(x)\,dx>yQ(y)$. The first inequality is therefore $y\ge z_D(d)$. The derivative of $R_d$ has the sign of $g\exp(-dy-d^2/2)-r$, giving the second boundary in (2). A fee strictly below the constrained maximum allows a nearby $y$ where both tests are strict. Implement by rounding the threshold at each $n$.

For necessity, replace an arbitrary purported solution by the corresponding upper threshold as in 380. Normalized thresholds tending to positive infinity have vanishing true release, incompatible with $k>0$. Those tending to negative infinity release both populations with probability tending to one, giving limiting gross difference $r-g<0$. Along any remaining subsequence take a further subsequence with a finite limiting threshold. Both limiting inequalities must hold. This proves the failure result as well. For a strict interior fee the limiting greatest true release equals $Q(y_*)$, with $y_*$ the smallest $y\ge z_D(d)$ for which $R_d(y)\ge k$. Approach the boundary from inside the feasible set for attainability.

The constraint on the hazard relaxes as $d$ increases and the objective $R_d(y)$ strictly rises at every finite $y$. Its maximum is positive, since at large positive $y$ the shifted tail becomes arbitrarily small relative to the first. For instance $Q(y+d)/Q(y)\le e^{-dy-d^2/2}$. The explicit expression is continuous. As $d$ falls to zero, $z_D(d)$ grows without bound and $K(d)\to0$. As $d$ increases without bound, choose $y=-\sqrt{\log d}$ to see $K(d)\to r$. These give the unique crossing.

## A different rate when genuine delivery always passes

With $a=1$, write $q_n=1-\Delta_n$ and suppose $n\Delta_n\to D$. By [370](370-how-many-conditional-tests-buy-reciprocity.md) the strict sufficient limiting condition for certain full delivery is
\[
             D>\max\{\gamma,\log(g/(r-k))\}.                         \tag{4}
\]
Below the maximum it is eventually infeasible. At an infinite limit the result follows from $(1-\Delta_n)^n\le\exp(-n\Delta_n)$. At zero, even partial participation is eventually impossible at a fixed positive fee, since the probability of ever seeing a distinction is at most $n\Delta_n$. As a sharp contrast, if $\Delta_n=n^{-3/4}$, the always-passing technology eventually buys full service and the fixed interior $a$ technology eventually buys none at this fee. The calculation holds the true-false difference per draw and the number of trials fixed across the comparison. It changes where the two distributions sit. When true service always passes, one adverse grade is decisive. With ordinary measurement errors that event becomes common on **both** sides.

## Who would use the larger budget?

These are technological and incentive limits before paying for the test bank. When a reserve of $n$ trials costs $f+nh_n$, full implementation with release $\pi$ contributes $\pi S(1)-k-f-nh_n$. If $d_n\to\infty$, $nh_n\to0$ and the limiting return $S(1)-k-f$ strictly exceeds the best alternative by a fixed margin, the founders prefer some order on this channel for large $n$. When $S$ is strictly increasing and all positive implementations pay at least $k+f$, every net maximizing choice on that channel must then have service probability and release tending to one. To see the last assertion, the constructed surplus approaches the common gross upper bound less fixed costs. Staying away from one in either coordinate loses a positive amount of achievable surplus. A positive price per trial bounded away from zero instead caps the number worth reserving at any fixed project value. No amount of physical processing capacity overrides that comparison.

A plausible source of the two regimes is the difference between a task with one exactly checkable output property and a task whose interpretation generates persistent independent mistakes. The scaling of the distinguishable part $\Delta_n$ relative to investment is a further premise. To treat it as an intervention one needs to price the supplier's choice of disguise and the customer's choice of how to test. To apply either conclusion to humans or to peers one needs evidence on **both** distributions at deployment and on the independence of repeated observations. A gap in generic problem-solving ability supplies none of these numbers by itself.
