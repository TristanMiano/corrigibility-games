# Paying only for evidence used to price a human award

**E11, a common price for productive service and the outsider's claim.** An office that can return unused processing time can do better than with a purchased block of trials. Even so, negotiating for almost the whole product is more demanding than checking a service that leaves the supplier a positive margin. A small chance of getting access without review changes which price matters.

Use [439](439-what-can-an-outsider-ask-for-from-a-small-sample.md) with $V$ normalized to one, $0\le q<a\le1$ fixed, $\Delta=a-q$, $z$ the human award fraction and $p=q+\Delta z$. A grade is an independent assessment of a randomly selected actual use under a committed application. The review can stop after observing each grade. H pays $h>0$ per trial actually run in fractions of the surplus, including on rejection. Keep any fixed authorization charge separate. Take the infimum over bounded stopping rules and independent lotteries, with sufficient time and credit to choose the finite deadlines below. The provider does not pay for the samples and receives no part of the bill.

With probability $\rho$ the actual filing is accepted regardless of the assignment. On those occasions no inspection is billed. The submitting firms choose the assignment without observing this event. For example the office's review authority might apply to just a random subset of the pending registrations. Let $A$ be the approval probability including this automatic part and $T$ the number of grades, zero on the automatic part. The institutions can publicly specify the law and commit to it before the offer. This is actual control of the registration and has to be priced as such. A mere uncertainty about what code somebody else would have wanted is a different premise.

## Result when unconditional access is small

Write $r=1-z$. The peers value $r A$, so even zero human delivery can command at least $\rho$. Let $\mathcal L$ be the least loss $1-z A+h E T$ for the human office at best responses, prior to any fixed fee. For $h\downarrow0$ and any $\rho=\rho_h\to0$, set
\[
\begin{array}{c|c|c}
 & r_0 & b(r)\\ \hline
 a<1 & \sqrt{2\sqrt h\,\sqrt{a(1-a)}/\Delta}
                       &\sqrt h\,\sqrt{a(1-a)}/(\Delta r)\\
 a=1 & (h/\Delta)^{1/3} &\sqrt{h/(\Delta r)}
\end{array}
\]
and $\bar r=\max(r_0,\rho)$. Then
\[
          \mathcal L\sim \bar r+2b(\bar r).                         \tag{1}
\]
The two rows specialize at $\rho=0$ to losses $2r_0$ and $3r_0$ respectively. At $\rho\gg r_0$ this equivalence identifies the leading loss $\rho$ only. A surviving **fixed** automatic share has a separate price in [445](445-a-review-that-can-be-bypassed.md).

When $\rho/r_0$ is bounded and the chosen loss is within $o(r_0)$ of optimal, the peers' retained share of a successful deal is $\bar r+o(r_0)$. Both the probability of contest $1-A$ and the expected cost of monitoring $h E T$ are $b(\bar r)+o(r_0)$. Thus even when the negotiations almost always work, the two prices for the office can be of the same size. An actual intervention should count both.

## A lower bound for every procedure

A nearly full award has $z,A\to1$ and the supplier chooses an interior $p$. Indeed any nonzero rule that clears at full assignment can yield a positive supplier return at some lower assignment by the common support in the interior. The supplier maximizes $(a-p)A(p)$, so $A'/A=1/(a-p)$. For a fixed test calculate its likelihood score at that choice,
\[
      M_T=\sum_{j=1}^T\frac{X_j-p}{p(1-p)},\qquad
           \sigma^2=p(1-p),\qquad w=a-p=\Delta r .
\]
As in [383](383-buying-trials-only-when-an-order-needs-them.md), $E M_T=0$, $E M_T^2=E T/\sigma^2$, and $A'=E[{\bf1}_{\rm pass}M_T]$. The identities follow by differentiating the probability of each path and expanding the stopped sum, since each new draw is made before its grade is known. The automatic branch carries score zero. For $e=1-A$ this gives by Cauchy–Schwarz
\[
    1-z A+h E T\ \ge\
                r+(1-r)e+\frac{h(1-e)\sigma^2}{w^2 e},
                         \qquad r(1-e)\ge\rho.                      \tag{2}
\]
The last inequality compares with a proposal offering H nothing. When the loss tends to zero the last two cost terms sum to at least $(2-o(1))b(r)$ because $\sigma/w$ is asymptotic to $\sqrt{a(1-a)}/(\Delta r)$ in the first case and $1/\sqrt{\Delta r}$ in the second. The function $r+2b(r)$ decreases until $r_0$ and increases thereafter. This proves the lower bound. On a bounded ratio $\rho/r_0$ the scaled strictly convex function has a unique minimizer subject to the lower bound on $r$. The gap in the arithmetic-geometric mean inequality is the squared difference of the two square roots. Thus any loss matching the bound to $o(r_0)$ has the asserted components, as follows by taking convergent subsequences of $\rho/r_0$.

## Obtaining the bound at a genuinely interior response

Choose $r=\bar r(1+\sqrt{\bar r})$, $p=a-\Delta r$ as the design point, and hold the rule fixed when evaluating other offers. Write
\[
                       U=1/w,\qquad L=1/(\sigma\sqrt h).
\]
Then $U\to\infty$, $U/L=(1+o(1))b(r)=O(r)$ and $L/U\to\infty$. At each grade use the reference score increment $1/p$ for success and $-1/(1-p)$ otherwise. The positive increment is bounded by a fixed constant $C$ for sufficiently small $h$. The negative increment has magnitude at most $U$ since $1-p\ge w$.

On the part actually reviewed, stop on reaching an upper score or falling to $-L$, or at a deadline. Pass only on upper exit by the deadline. Choose the upper barrier by a private lottery between $U-2C$ and $U/(1-\rho)+2C+2$. Each is $U+O(1)$ since $\rho U\le1/\Delta$. Use a deadline of $\lceil K_h\sigma^2 L^2\rceil$ trials with $K_h\to\infty$. This needs a maximum bill growing as $K_h$, even though the equilibrium mean payment tends to zero.

Here are the estimates behind the lottery. The stopped score is between $-L-U$ and $U+O(1)$. Its mean is zero, so its second moment is at most $(L+U)(U+O(1))$ by multiplying the two one-sided slack quantities. Thus the timeout probability is $O(U/(K_h L))=o(U/L)$. The lower-exit probability is $O(U/L)$ by the mean identity. For each barrier the reviewed pass fraction is $1-O(U/L)$. Conditional on passing **including the automatic outcomes**, the smaller barrier gives mean score below $U$. The larger gives mean above $U$. In detail the reviewed fraction among passes is $(1-\rho)(1-O(\rho U/L))$ since the silent part always passes, so the possible reduction after multiplying the intended height is $O(\rho U^2/L)=o(1)$. By continuity mix to make the conditional mean exactly $U$. This sets the required slope without imposing any special arithmetic on the grades.

Among failures a lower exit has magnitude $L+O(U)$. The timeouts contribute $o(U)$ to the first moment and $o(UL)$ to the second. The mean and variance identities therefore give
\[
                1-A\sim U/L,\qquad E T\sim \sigma^2 U L .          \tag{3}
\]
Both charges in (2) have their required leading size. In particular $rA>\rho$ with a margin of order at least $\bar r^{3/2}$.

**Checking the entire offer interval.** The equality in the first derivative alone would not suffice. At an alternative probability $p'=p+v w$, $v\le1$, the likelihood of a passing path relative to its probability at $p$ is at most $\exp(v M_T/U)$ by concavity of the log path probability. This includes the automatic branch. Consequently the supplier's return ratio is at most
\[
            (1-v)\,E[\exp(v M_T/U)\mid{\rm pass}] .
\]
Conditional on passing, $M_T/U$ has mean one, is bounded, and has variance tending to zero since every reviewed pass has score $U+O(1)$ and the automatic mass vanishes. For fixed $K>0$ and $-K\le v<1$ the log of the expectation is at most $v+o(1)v^2$, uniformly. Expand the exponential about the conditional mean, using the bounded second derivative on this rectangle. But $\log(1-v)+v\le-c_K v^2$ for some $c_K>0$ by integration. Thus every distinct offer in this range is worse for the proposer.

For $v=-s<-K$, the reviewed paths contribute at most $(1+s)e^{-s/2}$ to the ratio, since their scores exceed $U/2$. Take $K$ sufficiently large that this is below 0.2. Up to $s=1/(2r)$ the automatic part contributes $(1+s)\rho/A<0.6$ eventually. Beyond that point the **unscaled** contribution of reviewed offers is at most $\exp[-1/(4r)]$ since $r(1+s)\le1$. Adding $\rho$ still falls below the reference payoff by the margin after (3). The zero-payment-to-peers endpoint $v=1$ earns zero. This proves strict optimality against every alternative, and (3) proves attainment of (1) as an asymptotic equivalent.

## Availability of credit

The sharp constant used growing worst-case credit. With a fixed positive cap on the bill $hT$, use a deadline $\lfloor K/h\rfloor$ for a fixed $K>0$. Then timeouts have probability $O(U/L)$ and the accepted-path slope can still be matched. This follows from the same second-moment bound and the same estimate of the automatic share among passes. The full comparison against distant offers still works. This gives the **same order** of loss at the imposed cap, with a potentially different coefficient. A cap fixed in *trial count* is instead the finite-sample technology in 439. The distinction matters for weaker parties that can finance expected work but cannot authorize a large contingent draw. A provider willing to supply the needed capacity at a fixed additional price should compare its actual cost with the reduction in losses after H chooses again.
