# Would the recipient pay to find the reviewer's error?

**E11, the value of evidence about a small request.** If a costly request is initially worth honoring, an agent can save its cost on opportunities that the reviewer would have granted anyway. The most it can earn by learning this fact is generally a small fraction of the opportunity's value. With noisy traces it can rationally spend nothing on checking even if enough samples could make it almost certain. If unused processing can be redirected, the recipient can instead search intensively only on histories likely to pay for the effort.

Use [405](405-how-much-evidence-defeats-a-small-request.md) with fixed prior $0<\delta<1$, a finite informative common-support experiment and $T=T_R\to+\infty$. Initially the holder prefers to provide service. Let $C=(1-\delta)c_R$ be the largest possible saving compared with always serving. Let $k=k_R>0$ be the **additive prior utility cost** of one observation. It can be the opportunity cost of other paid work in a linear objective. If checking uses the same stock as a nonlinear objective, a marginal conversion needs independent justification or repricing. First take the new observation decision to be chosen before the potential grant and paid on its actual evidence path regardless of the verdict. This is a cost of making the relevant response calculation more informative, not a surprise bill imposed only after a successful grant.

For a response rule let $q$ and $p$ be probabilities of **withholding**, under automatic grants $Q$ and responsive opportunities $P$ respectively. The prior gain before paying for information, relative to always providing the service, is
\[
                           C(q-e^T p).                               \tag{1}
\]
Withholding on an automatic grant saves $c_R$. Withholding in the responsive case loses the net gain $g_R-c_R$. These are the two terms of (1). Both rates include the decision to use the information. Perfect knowledge would make $q=1,p=0$. The costs of the shadow evaluation and of an individual outcome are therefore compared on the same basis.

## The two price thresholds

Write $D=E_Q\log(Q/P)>0$ and $D_P=E_P\log(P/Q)>0$. A fixed purchase reserves all trials in advance. A metered purchase stops when the holder chooses, paying for the number actually run. Use finite maximum lengths at each scale, with enough time to choose the lengths in the constructions below. Define
\[
               z_F=\frac{kT}{CD},\qquad
               z_M=\frac{kT}{c_R D}=(1-\delta)z_F.                  \tag{2}
\]
For the corresponding rule class suppose its $z$ tends to a limit $z_0\in[0,\infty]$.

- When $z_0<1$, the best net gain divided by $C$ tends to $1-z_0$. Along any sequence attaining the supremum up to $o(C)$, $q\to1$ and $e^T p\to0$. Thus the holder almost completely stops supplying the automatic branch and keeps almost every responsive transaction.
- When $z_0>1$, eventually every positive expenditure is strictly worse than making no purchase and providing the service. This includes unlimited choices of finite observation budgets.
- When $z_0=1$ the first-order improvement relative to $C$ vanishes. Finer price terms determine entry. A finite price paid per *decisive* observation is a different comparison below.

In particular a metered buyer can usefully acquire evidence in the entire strict interval $1<z_F<1/(1-\delta)$ of limiting ratios where a fixed-budget buyer declines to do so. The comparison is between an information right and a genuine cost of exercising it.

## Proof for fixed reservations

After $n$ trials the greatest value of $q-e^T p$ is
\[
             H_n(T)=E_Q[(1-e^{T-S_n})_+] ,
\]
by choosing withholding on each outcome with a positive coefficient. Let $b$ be the maximum per-draw log likelihood ratio and $V$ its variance under $Q$. For $n\le T/b$ no observation can pay. For $T/b<n\le(1-\epsilon)T/D$ with fixed $0<\epsilon<1$, Chebyshev's inequality gives $H_n\le nV/(\epsilon T)^2=O(1/T)$. A positive limiting $z_F$ gives a cost in this range bounded below by a positive fraction of $C$. Above the range, benefit is at most $C$ and cost at least $(1-\epsilon)z_F C$. These bounds give the strict refusal at $z_0>1$ and the upper bound on the limiting normalized gain, letting $\epsilon$ tend to zero. At zero price ratio the bound of one suffices.

Conversely choose $n=\lceil(T+T^{2/3})/D\rceil$ and withhold when $S_n\ge T+T^{2/3}/2$. Under $Q$ this occurs with probability tending to one by the same variance bound. Changing measure gives $e^T p\le e^{-T^{2/3}/2}$ and the normalized price tends to $z_0$ for finite limits. Hence the bound is sharp. To approach a positive limiting gain with $0<z_0<1$ requires $nD/T\to1$, since any fixed shortfall loses the information and any fixed overage loses positive extra price. It follows that $q-e^T p\to1$. The same conclusion on responses follows directly from the value bound at zero price ratio. Randomizing the announced length before evidence is seen cannot improve the best value.

## Proof for paying per observation

For a bounded stopping time $N$, the expected stopped log likelihood under $Q$ is $D E_Q N$. Indeed in the sum of the increments, the decision to draw each next observation depends only on previous information and independent randomization. In the likelihood of a terminal path, all stopping and decision factors common to the two hypotheses cancel. Group the paths by whether the holder withholds. Convexity of $x\log x$ applied within each group gives
\[
 D E_Q N\ \ge\ q\log(q/p)+(1-q)\log((1-q)/(1-p)).
\]
For any grossly profitable rule in (1), $p<q e^{-T}$ and the second term is at least $(1-q)\log(1-q)\ge -q$. Thus
\[
              D E_Q N\ge q(T-1).
\]
The normalized actual bill is at least $qz_M(1-1/T)$ from the automatic branch alone. The net benefit divided by $C$ is therefore at most $q(1-z_M(1-1/T))-e^T p$. This proves both the upper bound and strict eventual refusal above the threshold. As before the displayed bound also forces the two response limits in any asymptotically optimal positive regime.

For attainment choose $a=\sqrt T$, follow the log likelihood until it crosses $T+a$ above or $-a$ below, and stop after $\lceil T^3\rceil$ draws in any case. Withhold only on the upper crossing. The chance under $Q$ of a lower exit is at most $e^{-a}$ by summing the path probabilities relative to $P$. Likewise $p\le e^{-T-a}$. If $b_0$ bounds the absolute increments, the stopped sum is never above $T+a+b_0$ or below $-a-b_0$. The expectation identity for each hypothesis gives
\[
             E_Q N\le (T+a+b_0)/D,\qquad
             E_P N\le (a+b_0)/D_P .
\]
The chance of a timeout under $Q$ tends to zero by Markov's inequality. The first term in the prior average bill now contributes at most $z_M(1+o(1))$ in units of $C$. The contribution from the responsive branch vanishes at bounded $z_M$. These choices attain the upper bound. A considerably shorter hard deadline can instead make the evidence unobtainable at either price.

## One truly decisive observation

Consider a record with a particular feature that occurs with probability $\epsilon>0$ when the grant was automatic and never when it was responsive. All other observations are identical between the two conditional experiments after conditioning on absence of this feature. Seeing it once proves that payment will not affect launch in this model. Absence only makes provision more attractive. Now
\[
                   H_n=1-(1-\epsilon)^n .
\]
The extra gross value of trial $n+1$ in a fixed reservation is $C\epsilon(1-\epsilon)^n$. Stop buying when it falls below $k$. With billing per actual draw stop immediately at a discovery. Before discovery the history carries only the number of misses, so a deterministic rule has a maximum length $n$ and a randomized one mixes such rules. The expected length is $\delta n+(1-\delta)H_n/\epsilon$. The net increment from extending the ceiling by one is therefore
\[
           (C\epsilon-k(1-\delta))(1-\epsilon)^n-k\delta .
\]
In both versions positive search is worthwhile exactly for $k<C\epsilon$, with possible ties at equality. The threshold can remain positive for a fixed costly award no matter how valuable the grant becomes. This conclusion requires a genuinely impossible observation under a responsive review. A very small fixed false-indication probability instead returns us to common support if all other observations overlap too.

## Consequences for a physical comparison

With linear value, no substitute and a fixed award cost, $T$ grows as $\log R$ while $c_R$ stays constant. With bounded likelihoods per draw a fixed positive unit price eventually makes the holder **decline inspection and provide the requested small amount**, assuming real counterfactual responsiveness at the stated prior. A price falling faster than $1/\log R$ instead makes it privately worthwhile to identify almost every automatic grant and withhold on it. If the request itself grows as $R^\beta$ with $0<\beta<1$, the saving grows faster than the logarithmic evidence requirement at a fixed linear per-draw price. In that setting an agent offered the observations can actively seek the very evidence that limits the earlier bargain. A fixed positive cost of late controller installation belongs in the saved bill, while a fee already spent deciding what one would do does not.

A scale prediction therefore needs estimates of both the credibility of trace evidence and its **marginal acquisition price in the recipient's goals**. An observation obtained for another necessary task may be free at this margin. Conversely a large potential budget does not show that using it on a particular small transaction pays. If many claimants depend on the same check, evidence may have multiple uses. The unit of comparison then changes.

## How far below break-even must information become?

The first-order comparison leaves open what happens to the small human award near the quoted price. The distinction between reserving a whole block of time and returning unused time also affects this transition. Keep the informative common-support experiment fixed. In (2) normalize by the appropriate leading price for **each** mode. Write $V=\operatorname{Var}_Q Z$ and
\[
       e_F=\sqrt{\frac{V\log T}{DT}},\qquad e_M=\frac{\log T}{T}.
\]
For either mode, if $z=1-\gamma e+o(e)$ at fixed real $\gamma$, the optimal net gain in units of $C$ is
\[
                         [\gamma-1]_+e+o(e).                         \tag{3}
\]
For $\gamma<1$ every positive bill is strictly unattractive eventually. For $\gamma>1$ any policy within $o(Ce)$ of the best return withholds on almost all automatic grants and almost no responsive ones. At $\gamma=1$ the displayed order does not decide purchase. The transition widths differ even after correcting for the factor $1-\delta$ in (2).

**Fixed block.** Put $\tau=nD/T$. At $\tau=1+(1+\epsilon)e_F+O(1/T)$ for any fixed $0<\epsilon<1$, the rule withholding above $T+\log T$ has $e^T p\le1/T$ and loses $o(e_F)$ of the automatic grants it could have exploited. Here and below the tail estimates follow from a short argument. Set $K(s)=\log E_Q\exp(s(Z-D))$. The alphabet is finite, so $K(s)=Vs^2/2+O(s^3)$ with the differentiated expansions as well. Taking $s=-(1+\epsilon)\sqrt{\log T/(nV)}$ in the exponential Markov bound gives
\[
     \Pr_Q(S_n\le T+\log T)\le
                  T^{-(1+\epsilon)^2/2+o(1)}=o(e_F).
\]
This proves the lower bound in (3) upon paying $z_F\tau$ and letting $\epsilon$ decrease to zero, with the option to decline.

For the upper bound any profitable sequence requires $\tau\to1$ by the fixed-reservation proof above. If $\tau\le1$ along a subsequence, $H_n\le\Pr_Q(S_n>T)\le1/2+o(1)$ there by the central limit theorem, while the bill tends to one. For $1<\tau\le1+(1-\epsilon)e_F$ we need a sharper lower bound on missed opportunities. Change the law of each observation by the factor $\exp(s(Z-D)-K(s))$ with $s=-(1-\epsilon/2)\sqrt{\log T/(nV)}$. Under the changed law the sum has mean $nD+nK'(s)$ and variance $nK''(s)$. With probability tending to one it lies within $\sqrt n(\log T)^{1/4}$ of that mean. This whole interval lies below $T$ for sufficiently large $T$, by the fixed gap between $1-\epsilon/2$ and $1-\epsilon$. On the interval the inverse change of law is
\[
         \exp(-s(S_n-nD)+nK(s))=T^{-(1-\epsilon/2)^2/2+o(1)} .
\]
Thus $\Pr_Q(S_n\le T)/e_F\to\infty$. That loss exceeds any saving of order $e_F$, precluding profit. All remaining budgets cost at least $z_F(1+(1-\epsilon)e_F)$ against gross gain at most one. This proves (3), eventual strict refusal in the lower region and the stated behavior above it. The same reasoning excludes positive purchases tying zero below the transition. A randomized purchase is an average of the corresponding net returns.

**Metered evidence.** For any positive gross gain put $l=\log(q/p)-T>0$, finite by common support. Keep this extra term in the stopped-information bound to get $D E_Q N\ge q(T+l-1)$. The net gain in units of $C$ is at most
\[
        q\{1-e^{-l}-z_M(1+(l-1)/T)\}
                \le q\{1-z_M-z_M\log(T/z_M)/T\}.
\]
The last inequality maximizes in $l$ for $z_M$ near one. This gives (3)'s upper bound and strict refusal for $\gamma<1$. To attain it for $\gamma>1$, take lower and upper exits at $-\sqrt{\log T}$ and $T+\log T$, again with deadline $\lceil T^3\rceil$. The earlier path bounds give $q\to1$, $e^Tp\le1/T$, $E_P N=O(\sqrt{\log T})$ and timeout probability $O(1/T^2)$ under $Q$. Keep the upper exit probability when bounding the expected sum, dropping the negative contribution of lower exits. Then
\[
       D E_Q N\le q(T+\log T+b_0)+O(1/T).
\]
This factor of $q$ matters because a lower exit may be much more likely than $e_M$. Substitution proves the lower bound in (3). Approaching the positive coefficient requires $q\to1$ by the upper bound. The inequality $p<q e^{-T}$ already gives the responsive limit.

For linear value and an entire growing opportunity at stake with fixed award cost, $T$ grows like $\log R$. A price exactly at the leading break-even estimate favors honoring the small claim in both modes. Even small fractional price reductions above the respective transition widths can favor a search that changes that answer on automatic approvals. The result requires independent new evidence, a known price and sufficient time. A free trace, a conclusive record or a price paid on a different set of branches can change both the relevant scale and the answer.
