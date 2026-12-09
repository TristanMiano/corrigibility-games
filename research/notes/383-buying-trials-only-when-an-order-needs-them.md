# Buying trials only when an order needs them

**E11, repair by conditional expenditure.** Suppose the same test bank bills **actual** checking time and releases unused time to other orders. The best expected loss from testing plus rejected output falls to order $\sqrt h$ per order, with a sharp constant. With [capacity paid in advance](382-how-many-fallible-tests-are-worth-buying.md) it was of order $(h/\log(1/h))^{1/3}$. A bank that can reschedule free slots can therefore change the relative appeal of a difficult partner. It will also sometimes have a much larger bill on one particular order.

Use the primitives and price comparisons of 382. Pay $h$ per trial actually run. Allow sequential sampling up to a finite deadline, private randomization and a public commitment to the procedure. The **sender** bears this bill. In particular the supplier cannot profit from reducing it after a fixed transfer. Let $T$ be the number actually run. We first allow the maximum available and fundable $T$ to grow so that $h\max T$ can be arbitrarily large, while all expected bills are paid from earnings in the same units. A bounded bill variant follows. The setup and protection price is fixed at $f$, a consequential premise if sequential scheduling needs an additional contract. Keep $u=u(1)=c(1)/(\Delta r)>0$ and $\sigma^2=a(1-a)$.

Relative to $S_1-k-f$, the infimum loss over all such gates and all their induced positive service probabilities is
\[
                      2u\sigma\sqrt{S_1h}\ (1+o(1)).                \tag{1}
\]
The construction induces a strict choice of full service. It is enough to consider bounded stopping rules at each price. Allowing ever larger finite deadlines does not require an infinite execution on any order.

## Lower bound including all the partial programs

At grade probability $p=p(z)$ let $Z$ indicate release, $\pi=E Z$, and
\[
         M_t=\sum_{l=1}^t \frac{X_l-p}{p(1-p)}
\]
for the independent grades $X_l$. Differentiating the finite tree of stopped paths gives $A'(p)=E[Z M_T]$. The decision to sample grade $l$ is independent of that new grade conditional on the past. Thus the stopped sum has mean zero and second moment $E T/[p(1-p)]$ by expanding the square. Random decisions can be conditioned on first. The slope incentive and Cauchy–Schwarz imply
\[
 \pi u(z)\le E[(Z-\pi)M_T]\le
        \sqrt{\frac{\pi(1-\pi)E T}{p(1-p)}} .
\]
Either the attainable loss stays bounded away from zero or $z,\pi\to1$ along a sequence approaching zero loss. On the latter sequences
\[
  S_1-\pi S(z)+h E T
       \ \ge\ S_1(1-\pi)+\frac{h\pi u(z)^2 p(1-p)}{1-\pi}
       \ \ge\ 2u\sigma\sqrt{S_1h}\ (1+o(1)).
\]
The first inequality uses only the incentive to avoid a small reduction. To attain this bound the procedure must make the average score on released orders close to $u$ and concentrate most of its score variance in rare rejections. The unrestricted fake could still dominate if the rule never tests for it.

## Construction for the slope

In the following procedure the score is computed with the **fixed reference** $a$ even when the supplier deviates. Write
\[
        L=\sqrt{S_1/(h\sigma^2)},\qquad \delta=L^{-1/4}.
\]
Start at zero and stop at the first crossing of $U=u+2$ above or $-L$ below. Call this time $T_0$. The step sizes are $1/a$ and $-1/(1-a)$. An upper exit has score in $[U,U+1/a]$ and the lower exit has score in $[-L-1/(1-a),-L]$. Under $a$, a sufficiently long block of all positive grades forces an exit from any interior location. This gives finite moments of the stopping time at fixed $L$. Truncate and use bounded convergence on the scores and monotone convergence on the times to apply the preceding two stopped identities. The upper score is bounded and the magnitude of a lower score is at least $L$, so the probability of a lower exit is $O(1/L)$. Consequently $E_a T_0=O(L)$ from the second moment identity.

For physical execution reject any path still running after $\lceil L^3\rceil$ steps. By Markov's inequality its probability under $a$ is $O(1/L^2)$. Accept on upper exit by the deadline only. Use a private lottery between running this procedure and immediate passage with score zero. Choose the weight of running so that the average score among passes is **exactly $u+\delta$** under $a$. Such a mixture exists for large $L$ since the two conditional means are zero and at least $U$, with positive pass probabilities. Call this first rule's pass rate $\pi_0$. Its stopped score still has mean zero. Only a lower exit or timeout fails. Timeouts contribute $O(1/L)$ to the mean and $O(1)$ to the second moment. Thus
\[
        1-\pi_0=(u+o(1))/L,\qquad E_a T_{\rm first}
                    =(u+o(1))\sigma^2 L .                            \tag{2}
\]
Indeed the accepted paths contribute $\pi_0(u+\delta)$ to the mean, and a lower exit of magnitude $L+O(1)$ cancels that contribution up to $o(1)$. Squaring yields the trial count. The lottery avoids integer restrictions on the desired average even if the steps lie on a lattice.

## Protecting against every cheaper submission

On every path passing the first rule, the score $m$ lies in $[0,U+1/a]$. For a lower grade probability $p=a-x$ the likelihood ratio of that path to its probability at $a$ is at most $\exp(-xm)$ by concavity of the log probability in $p$. This includes immediate passage. The ratio of pass probabilities is bounded by the conditional average of this expression, so for a fixed constant $C_0>0$,
\[
  \log\frac{A_0(a-x)}{A_0(a)}
             \le -(u+\delta)x+C_0 x^2 .
\]
For instance use $e^{-y}\le1-y+y^2/2$ at $y\ge0$ and $\log v\le v-1$. Also $\log(D(z)/r)\le u x$ by concavity, where $x=\Delta(1-z)$. Thus the gross supplier return strictly falls for $0<x\le\delta/(2C_0)$. A further independent, increasing test preserves this comparison.

Require passage of just such a test. On a fresh block of $l$ grades accept a mean at least $a-\delta/(4C_0)$. Use $l=\lceil C_1\delta^{-2}\log L\rceil$ for a sufficiently large constant $C_1$. The chance of failure at $a$, and of passage whenever $x\ge\delta/(2C_0)$, are each at most $L^{-3}$. One direct bound for a sample mean $b$ above its mean by $e>0$ is $\exp(-2le^2)$, with the same lower-tail bound. For a Bernoulli draw the log moment generating function of the centered variable has value and derivative zero at zero and second derivative at most $1/4$ since the tilted law is still Bernoulli. Apply exponential Markov with exponent $4e$ per trial and use independence. This proves the stated bound and covers rounding.

So distant alternatives earn at most $g L^{-3}$ gross, including the free fake for large $L$. Full service earns $\pi r-k\to r-k>0$ net. Close alternatives pay the same installation fee and the first rule strictly ranks full service highest. The second block costs $o(L)$ trials and has $o(1/L)$ effect on true passage. Equation (2) now gives (1). This construction needs no ability to read the installed utility. The sender must be able to recognize independent fresh evidence of the actual decision and enforce the release rule.

## A real bill ceiling

When the sender can spend at most a **fixed positive** amount on the test bank on each order, use a deadline $\lfloor H L^2\rfloor$ for the first procedure with $H>0$ small enough to leave room for the second. Here $hHL^2=HS_1/\sigma^2$. Under $a$ the timeout probability is $O(1/(HL))$ and the upper-exit probability still tends to one. The same mixing and deviation proof works. Expected time is at most $O(L)$ and rejection $O((1+1/H)/L)$, so the optimal loss remains of order $\sqrt h$ with a possibly higher constant. A fixed **number** of allowed trials is different. With a tight deadline in trial units, (2) of 382 gives a further lower bound on rejection, since one can extend any bounded tree by ignoring the unused grades. These arguments separate the grant of processing time from payment for what is used.

Metered work is plausible for services with many queued requests and transferable processing time. Dedicated equipment, confidential local copies or a short delivery window can instead require advance reservation. A purchaser of scheduling at an additional upfront cost $F$ gains when the net saving after both choices of rule exceeds $F$ and the required worst-case credit is available. For two otherwise identical options at fixed positive $F$, sufficiently cheap computation eventually favors the simpler contract since the entire saving tends to zero. For a price $o((h/\log(1/h))^{1/3})$ and enough funding, metering wins at small $h$ even under a fixed positive bill ceiling. The gain can pay a supplier of scheduling who can actually do the work at a lower cost. How much the sender captures depends on the [formation prices](368-who-gets-to-name-a-coalition.md). Rare costly cases matter separately to a human controller with little cash.
