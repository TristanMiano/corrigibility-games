# Reopening the size of the retention system

At a two-unit upgrade and with remote financing unavailable, [351](351-can-the-replacement-supplier-pay-for-its-own-change.md) found that the replacement supplier P would need **more** concern for the old district I to support adequate revenue. Let the parties choose the size of the upgrade as well. They want about **1.086 units**, and in that revised bargain they buy **slightly less** concern for I at P than in the original no-meter contract. They can afford to keep some of the customer’s incentive to stay in its goals instead. This change in direction persists over the whole set of nearly optimal deterministic agreements specified below.

## The feasible opportunity

Take the meter price $J(b)=256 b^2/961$ and uniform productivity from 350. Keep the three-agent price rules of 349–351, including $i=0.8$, the ceiling $4\sigma$, and the freedom to lower that ceiling for a new order. Retain $0\le u,\sigma$, $q=u+\sigma\le1$ and $0\le b\le1$, with $B=4b$ actually transferable when the service continues. We require the preemption inequalities for adoption, but relax them in an upper bound. Let $t=1-b$. The parties maximize combined gain $V$ with supplier receipt $S$ after its own installation but before the common half-unit route expense. Equations (1) of 350 and 351 give
\[
\begin{aligned}
 V&=0.4-L,\qquad
 L=t^2(1-q)^2+0.4(q-\sigma)^2+0.8\sigma^2+(256/961)b^2,\\
 S&=2\sigma[1+t(1-q)]-(0.8+2b^2)\sigma^2,\qquad
 S\ge A=210/361 .
\end{aligned}                                                      \tag{1}
\]
Meeting $A$ makes P at least as willing as it was in the original plan. The two districts can compensate one another in advance. This explicit reservation level matters. Their old contract is still available. The question is whether they would unanimously agree to replace it. With a binding random draw over such plans, P could instead need the same inequality on average.

**A simple strict improvement.** At $b=0.27,\sigma=0.262,u=0.410$ the parties meet the preemption test and the switch rate is $0.61972$. The combined gain is about $0.20109$, above the original $0.18947$. Give I $2.656$ of advance work from C and let P pay all its own charges. Using (1) of 351 the net gains for C, I and P are about $0.06334,0.05321,0.08454$ respectively, each above its old gain. The modest upgrade gives a larger joint improvement than even the constrained optimum with the meter fixed at two units. The result offers room to bargain over the distribution while leaving all three better off.

## A global bound including randomization

We can bound the optimum to within $0.0000000003$ and locate the entire nearly optimal deterministic region using rational arithmetic. A local search was used to find **candidates** for the following numbers. The certificate is a separate inequality on the whole price range.

Take $\mu=0.0442806621$ and let $z=(q,\sigma)^T$. Subtract $\mu(S-A)$ from $L$. For any feasible contract this is a lower bound on cost, also in expectation for a feasible draw. By expansion it equals
\[
     z^T H z-2 e^Tz+f,\quad
 H=\begin{pmatrix}
 t^2+0.4&-0.4+\mu t\\
 -0.4+\mu t&1.2+\mu(0.8+2b^2)
 \end{pmatrix},\quad
 e=\binom{t^2}{\mu(1+t)},\quad
 f=t^2+(256/961)b^2+\mu A .
\]
Write $D=\det H$. The determinant is between $0.36$ and $1.604$ on $[0,1]$, as certified below. With its positive leading diagonal entry, $H$ is positive definite. Complete the square around $z_0=H^{-1}e$. At $V_+=0.201225183$ define the polynomial
\[
          P(b)=(f-0.4+V_+)D-e^T\operatorname{adj}(H)e .
\]
It has degree at most six. Thus every feasible deterministic agreement satisfies
\[
        V_+-V\ \ge\ P(b)/D+(z-z_0)^T H(z-z_0).                  \tag{2}
\]
The same inequality holds in expectation for lotteries, since the multiplier is constant across realizations.

### Arithmetic certificate

Use $b_0=0.2714353683$ and divide $P$ by $(b-b_0)^2$, giving quotient $Q$ and remainder $r_0+r_1(b-b_0)$. For a polynomial $\sum_{j=0}^n a_j b^j$, the coefficients in the basis $\binom nk b^k(1-b)^{n-k}$ are $\sum_{j\le k}a_j\binom kj/\binom nj$. This follows by expanding each monomial after multiplication by $(b+(1-b))^{n-j}$. The basis functions are nonnegative and sum to one. Substitution gives the following bounds, with approximations shown for readability.

| Polynomial | Five coefficients, degree four |
| --- | --- |
| $D$ | 1.603058, 0.977470, 0.578124, 0.360738, 0.369594 |
| $Q$ | 0.221135, 0.094104, 0.027291, 0.012103, 0.063537 |

In particular $Q>0.012$ throughout. Also $r_0>2.71\cdot10^{-10}$ and $\lvert r_1\rvert<4.77\cdot10^{-10}$. Completing a scalar square on $0.0001(b-b_0)^2+r_1(b-b_0)$ gives
\[
                       P(b)>0.0119(b-b_0)^2 .
\]
This proves the upper bound. Substitution at $b=b_0,\sigma=0.2610191114,q=0.6733873227$ gives $S>A$ and $V>0.2012251827$. The incumbent's required weight is below $0.8$. Since the supplier gains strictly by less than the overall improvement, the two local founders can split the remainder. These many digits locate the mathematical optimum under the chosen coefficients. The rounded strict offer above gives the more useful operating comparison.

### What can vary near the bound?

At any deterministic plan with $V\ge0.2012251827$, (2) gives $0.2712<b<0.2717$. The smallest eigenvalue of $H$ exceeds $0.13$ since $D>0.36$ and the trace is below $2.73$. Thus each coordinate of $z$ differs from the corresponding coordinate of $z_0$ by less than $0.00005$. Substitution of the interval endpoints in the factors of $H$ and $e$, with outward bounds in the two-by-two inverse, gives
\[
       0.6726<(z_0)_1<0.6742,\qquad
       0.2607<(z_0)_2<0.2614 .
\]
In particular $\sigma<0.26145<5/19$ throughout that near-optimal set. The old customer's weight was $10/19$ and the old switch probability $23/38$. The new customer weight is below $0.414$ and the switch probability exceeds $0.618$. The sign reversal for the supplier relative to the forced two-unit comparison survives the error bounds. For randomized proposals the expected bound in (2) controls mean squared departures from the selected region. It does not force every rare branch of a draw to use the same terms.

The transfer restriction is consequential and the goal choices move only slightly on the supplier's side here. The alternative of an advance connection contribution in 351 makes a much larger difference. A technology comparison at a fixed project size can identify a feasible bargain yet still point in the opposite direction from the bargain selected by all three parties.

The [exact checks](../../tests/test_r0009_exit.py) reconstruct the degree-six polynomial from seven evaluations, recover the quartic coefficients by rational interpolation and check the inequalities and both candidate offers. Run `python -m unittest discover -s tests -p test_r0009_exit.py -q` from the repository root.
