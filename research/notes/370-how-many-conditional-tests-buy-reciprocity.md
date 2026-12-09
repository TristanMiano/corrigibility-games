# How many conditional tests buy reciprocity?

**E11, C1.** A better ability to check a partner matters twice. It can make a complete change worth choosing over apparent compliance. It can also make a small **reduction** in what the supplier values unprofitable. These are different comparisons. We derive sharp prices for full service and an upper bound on partial service, allowing an arbitrary randomized release rule on the available tests.

## Benchmark and measure

Keep $g,d,B,c$ of [the order](369-a-release-that-depends-on-the-action-it-buys.md) and the outside opportunities fixed. Compare the probability $A(z)z$ that an offered order is released and served, the minimum work to sustain full service, and

\[
 \eta=\frac{\max\{J_0,\ \text{best attainable net order surplus}\}-J_0}
                {S(1)-J_0},\qquad J_0=\max(0,g-d).                    \tag{1}
\]

Here sale without a follow-up is available at par without a variable fee. A fee for ordinary sale can be included in the baseline, with the same opportunities in both comparisons. The denominator is positive for the conditions in 369. All costs are nonnegative so $0\le\eta\le1$. We will say explicitly when the maximum includes an ordinary delegate, collateral or a publicly enforceable sale. A private submission of a new preference and its actual service are separate events. This measure prices the conversion of the same feasible gain. A group whose technology merely produces more has yet to show a coordination advantage on this test.

Assume first that a faithful execution always passes ($a=1$), and set $\Delta=1-q>0$. A withheld delivery can look good with probability $q$. Let $r=g-C(1)>0$. There is a common characterization even with different internal code and no source-level proof. The only behavioral input to the gate is a sample of $n$ independent grades, each favorable with probability $p(z)=q+\Delta z$. The program can choose any cutoff and pay the same $k$ for a positive one.

## The two full-service tests

A release rule with positive probability of launch can induce $z=1$ as a best reply, allowing an indifferent supplier to implement, **if and only if**

\[
       n\Delta r\ \ge\ c(1),\qquad r-k\ \ge\ gq^n.                    \tag{2}
\]

When possible, releasing on exactly $n$ successes attains certainty of release for the honest program. For this all-success rule the first weak inequality still gives a unique maximizer over positive service probabilities. The second must be strict to rule out costless withholding. At $q=0$ interpret the right-hand side as zero for $n\ge1$. At $q=1$ the trials are uninformative and withholding wins.

*Proof.* Let $\pi=A(1)>0$ under any rule. All $n$ favorable grades then release with probability $\pi$. Thus $A(z)\ge\pi p(z)^n$ for every other submission. Full service requires

\[
   r\ge p(z)^n[g-C(z)]\quad (0<z<1),\qquad
                       \pi(r-gq^n)\ge k.
\]

The first expression compared to $r$ has logarithmic derivative
\[
           n\Delta/p(z)-c(z)/[g-C(z)].                               \tag{3}
\]
This decreases strictly on $(0,1]$ and is nonnegative at one exactly under the first condition. If negative at one, a slightly cheaper partial service strictly improves on full delivery. The second comparison is easiest with $\pi=1$. Releasing only when all grades are favorable gives equality in the lower bound for **every** alternative at once. This proves (2), including arbitrary randomization and asymmetric treatment of the positions in the sample.

For $0<q<1$ and $k<r$, the least permissive integer budget in the sense of supporting a full best reply is
\[
   n_*=\max\left\{1,\left\lceil\frac{c(1)}{(1-q)r}\right\rceil,
                            \left\lceil\frac{\log((r-k)/g)}{\log q}\right\rceil\right\}.       \tag{4}
\]
Increase past an equality in the comparison with pure withholding when strict choice is required. For $k\ge r$ and $q>0$ no finite budget suffices. A disclosed and verifiable fixed reimbursement conditional on **actual** installation changes $k$. A transfer paid to everyone filing the same request leaves both comparisons unchanged. Raising $B$ while retaining $B>c(1)$ raises the gains from service and lowers the necessary coefficient in (1) of 369. It leaves the private test requirement (2) unchanged.

## How much partial service could a different rule buy?

For any rule and $0<p(z)<1$, the logarithmic derivative of a particular grade string with $s$ successes is
\[
 \Delta\left(\frac{s}{p(z)}-\frac{n-s}{1-p(z)}\right)
                                      \le \frac{n\Delta}{p(z)}.
\]
Where $A>0$, its logarithmic derivative is an average of these scores weighted by the released probabilities. This bound still applies with early stopping by writing the rule as a function of a full unused sample and independent coins. The budget here is the maximum number of trials, with the reservation price for that capacity. Expected payment for early stopping is a different cost comparison.

Consequently a positive optimizing $z$ cannot exceed $z_n$, the maximizer of $p(z)^n[g-C(z)]$ on $[0,1]$. It is one under the first part of (2), zero when (3) at zero is nonpositive, and otherwise the unique zero of (3). To see necessity, at any higher point the log derivative of the gross supplier return is strictly negative and the cost $k$ is constant in a left neighborhood. Zero release can give at most a tie for an unused costless controller, which we omit from service counts. For a target probability $z$ a separate necessary test is
\[
    k\le \sum_{s=0}^n {n\choose s}
     \left[(g-C(z))p(z)^s(1-p(z))^{n-s}-gq^s(1-q)^{n-s}\right]_+ .     \tag{5}
\]
Indeed each string may only be released with probability between zero and one. Taking just the positive differences gives the most favorable comparison against the zero submission. This test by itself ignores imitation with other positive cutoffs.

For $n<n_*$, whenever $S(z_n)>0$, the gain of any positive-service plan is bounded by $S(z_n)-k-f-nh$. In general replace $S(z_n)$ by its positive part. Thus if $N\ge n_*$ and
\[
   S(1)-k-f-n_*h>J_0,\qquad
   S(1)-[S(z_n)]_+>(n_*-n)h\quad(1\le n<n_*),                         \tag{6}
\]
full service at $n_*$ maximizes the net gain on this interface. At budgets with $z_n=1$ but insufficient incentives against pure withholding, the second test may be uninformative. It is a sufficient comparison. It prices every smaller reservation and any partial submission under those rules. Larger reservations cannot improve gross surplus. If $h>0$ they cost more. With zero inspections, a positive service is costly without any effect on the release probability.

## What produces the capability gap?

Give the gate $K_i$ elementary operations before the input expires and let $\ell_{ij}$ be the number needed for a useful independent run of this supplier in this task. Then $N_{ij}=\lfloor K_i/\ell_{ij}\rfloor$ when setup has already been deducted. With sequential tests one must also fit the deadline, and with correlated replications the grade law requires rederivation. Under (6) crossing (4) gives an exact gain and an actual supplier choice. A larger budget on one side of the comparison can create a strict gap. Raising the other budget to its own threshold can close the reliability gap while retaining a cost gap. If a new implementation improves both, compare their two optimized gains, including the ordinary routes. An operator can sell the use of a fast gate to many parties when the input owners can confer narrow release authority.

A common acquisition rule for $q$ illustrates a distinct resource. Suppose a nonperformance can be recognized by examining any one of $D$ discrepant features among $F$ exchangeable features of a representative operation. A test samples $m$ without replacement. If actual delivery passes and no other channel is informative, then
\[
       q=\binom{F-D}{m}/\binom Fm
\]
with zero numerator when the sample cannot miss. The numerator counts exactly the samples disjoint from all discrepancies. Different pilots draw independently. A longer calculation can allow larger $m$, but it may lengthen $\ell_{ij}$ and raise $h$. A more versatile supplier can reduce $D$ by making apparent and actual service similar on accessible features. Nothing in the counting argument orders those responses by general intelligence. The test presupposes a known consequential discrepancy and representative operations. An unknown meaning of the human benefit or a strategically recognizable pilot can destroy the connection. A cheap representative authorized to check a short delivery condition can sometimes supply it.

This result concerns one conditional program and a causal gate. In the noiseless $q=0$ case the first inequality is already consequential. Simulating one favorable response can be fully persuasive about that sampled realization while rewarding partial compliance on fresh draws. The threshold reflects **incentives to choose the probability**, in addition to the precision of observation.
