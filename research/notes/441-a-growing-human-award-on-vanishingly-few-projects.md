# A growing human award on vanishingly few projects

**E11, the other end of the review comparison.** At a fixed number of effective standard deviations, better approval rules can buy a positive fraction of a peer project. At very low discrimination the optimum can be a large award on very few realizations. We compute how infrequent these are and when even an office that normally receives enough would choose the lottery. The calculation is over **possible projects facing the same represented group**. Distribution among people within that group would require additional structure.

## A finite separation in standard deviations

Use [440](440-how-much-review-buys-a-large-share.md)'s symbols. Suppose $B=n(1-a)\to\infty$, $a$ stays bounded away from zero and
\[
                    M=N/\sqrt{aB}\to m,\qquad 0<m<\infty .
\]
At every fraction $z\in[0,1]$ the standard deviation of the grade count is $\sigma=\sqrt{p(B+u)}\sim\sqrt{aB}$ since $N=O(\sqrt B)$. At a positive optimum the standardized price variable $x=u/\sigma$ obeys $x=M(1-z)(1+o(1))$. Let $\phi,\Phi$ be the standard normal density and distribution function and $R(t)=\Phi(t)/\phi(t)$. The limiting optimum of 439 is
\[
 \begin{split}
       m&=R(t)(1+R'(t)),\\
       z_*&=\frac{R'(t)}{1+R'(t)},\qquad
            A_*=\Phi(t),\qquad F_n\to z_* A_* .                     \tag{1}
 \end{split}
\]
The equation has a unique real solution. The optimizing award fraction and the associated approval probability converge separately.

To verify, along any subsequence with $z$ tending to an interior limit, the optimal acceptance threshold $k$ has $(np-k)/\sigma$ bounded. A threshold arbitrarily far below the mean would give acceptance tending to one by the variance bound, impossible by (3) of 440. A threshold arbitrarily far above violates the required conditional mean $1/x$ in standardized units. At a limiting standardized threshold $-t$, the local mass estimate of 440 summed over bounded intervals gives the normal integral. The contribution of large standardized distances to the first moment is uniformly small by the unit second moment. Ties have vanishing mass. Thus $A\to\Phi(t)$ and the conditional standardized mean is $\phi(t)/\Phi(t)$, using the integral of $v\phi(v)$ above $-t$. This requires $x\to R(t)$. The argument applies to any such chosen limit because $N\to\infty$ makes each fixed interior fraction inducible. At $z\to0$ the award vanishes, and at $z\to1$ equation (3) in 440 makes the probability vanish. An interior choice does better.

Maximize $(1-R(t)/m)\Phi(t)$ over $0<R(t)<m$. The derivative has sign $m-R(t)(1+R'(t))$. Because
\[
                 R(t)=\int_0^\infty e^{t v-v^2/2}\,dv ,
\]
the function and both its first two derivatives are positive and increasing. $R$ and $R'$ tend to zero at minus infinity, by domination for $t\le0$, and diverge at plus infinity. This proves (1). The result uses ordinary uncertainty about the proposed assignment in a binding early decision. It does not assign a numerical $m$ to people or to any intelligence level.

## Weak comparisons with many trials

There is a sharp small-$M$ result even when the tests and the stakes change together. Let $M\to0$ and
\[
                         M^3\sqrt B\ \to\infty .
\]
The second condition keeps the relevant tail in a range where the elementary quadratic expansion of log mass has vanishing error. In particular $B,N\to\infty$. For optimal offers and rules,
\[
 \boxed{\qquad
       z_*\sim M^2,\qquad A_*\sim M\phi(1/M),\qquad
                         F_n\sim M^3\phi(1/M).
       \qquad}                                                       \tag{2}
\]
Approval becomes much rarer than the share becomes small.

**Proof.** For $0<z\le1/2$ let $t=(k-np)/\sigma$ now be the positive distance of the threshold **above** the mean. All these targets are inducible eventually because $u\ge N/2$. Equation (3) of 440 forces $A_*\to0$, so $t\to\infty$ by the central mass bound. The conditional mean imposes $t\le1/x=O(1/M)$. We have $t^3/\sigma\to0$. Thus Stirling's expansion in 440 still gives relative error tending to zero at this threshold, with mass asymptotic to $\phi(t)/\sigma$.

For clarity, write $f_j$ for the grade mass. The ratio $f_{j+1}/f_j=(n-j)p/((j+1)(1-p))$ decreases in $j$. At $j=k+i$, $0\le i\le C\sigma/t$, its deficit from one is $(1+o(1))t/\sigma$ for every fixed $C$. Consequently
\[
  \sum_{i\ge0}f_{k+i}\sim f_k\frac{\sigma}{t},\qquad
  \sum_{i\ge0}i f_{k+i}\sim f_k\left(\frac{\sigma}{t}\right)^2.
\]
For both bounds sum a geometric progression, or its index-weighted version, first up to $C\sigma/t$ at the last ratio for a lower bound and then to infinity at the first ratio for an upper bound. The missing lower-bound fractions tend to $e^{-C}$ and $(1+C)e^{-C}$, which can be made arbitrarily small. A fractional decision on the boundary term does not change either equivalent.

The conditional excess beyond $t$ is therefore $(1+o(1))/t$ in standardized units. By the required mean,
\[
        x^{-1}=t+(1+o(1))/t,\qquad
                       A_*\sim\frac{\phi(t)}t\sim e x\phi(1/x).
\]
The factor $e$ here is Euler's number. Dropping the overshoot would give an incorrect leading constant. Since $x=M(1-z)(1+O(N/B))$, replacing $x$ in this last expression by $M(1-z)$ changes the exponent by $O(N/(BM^2))=O(1/N)$, uniformly on this range. These sequential estimates apply also to every moving choice of $z$ in the range.

When $z/M^2\to r\in(0,\infty)$ the ratio of the resulting human return to $M^3\phi(1/M)$ tends to $r e^{1-r}$. This is maximized uniquely at one. If $z/M^2$ tends to zero or infinity the ratio tends to zero, using $(1-z)^{-2}\ge1+2z$ for the latter. Finally, on any feasible $z>1/2$ the conditional mean is at least $(2-o(1))/M$. For $W=(K-np)/\sigma$, Jensen's inequality gives
\[
      A e^{1/(Mx)}\le E e^{W/M}
                   =\exp(1/(2M^2)+o(1)).
\]
The last estimate follows by expanding the binomial log moment function at $1/(M\sigma)$. Its third derivative in a neighborhood of zero is bounded by a constant times $np(1-p)$, giving remainder $O(1/(M^3\sigma))$. This makes $A$ exponentially smaller than the exhibited return at $z=M^2$. Subsequences give (2) and uniqueness of the leading optimal scale.

## A human office willing to accept a high risk

Scale the closed project to surplus $V\to\infty$, using an indivisible order with proportionally larger production and operating bills as in [391](391-when-the-savings-from-peace-grow-with-the-prize.md). The deadlines, signals and genuine peer preference needed **on operation** stay as specified there. For example leave $L=4,\tau=3$ fixed and scale the peer net service to $V-1$. Scale its competing mixed opportunities with the order using the same small initial pilot capacity. They are less productive at any common allocation. Keep the site operating independently of the new capacity, $Q=16$, $p_H=1/8$ and $d_H=2$. Each peer can hold $10V$ of outside stock. The office holds 0.5, enough to afford one earlier review package priced at 0.25. The package gives the indicated number of trials for a fixed commissioning price. A license with spare processing time over a given work window can approximate that price. Neither increasing capacity nor changing the interpretation of a grade is assumed free to a party building the infrastructure. The example takes the quoted capacity as available. Fewer trials at the same price cannot raise the best return, since the buyer can ignore any subset.

Take $\beta>0$, fixed $0<a<1$ and
\[
                M=(2\beta\log V)^{-1/2},\qquad
                             B/(\log V)^3\to\infty .
\]
One can choose $n$ accordingly and $q=a-M\sqrt{aB}/n$. This is an explicitly **worsening per-use distinction**, not a claim that an extra unit of computation reduces ability. A growing system could have many apparently operative uses and only a small fraction on which the local test can identify who controls the actual outcome. The example asks how fast the quality of the signal would have to erode relative to the work being purchased.

By (2), on approval H receives about $V/(2\beta\log V)$ additional usable goods. The expected award before the bill is asymptotic to
\[
                   \frac{V^{1-\beta}}{\sqrt{2\pi}(2\beta\log V)^{3/2}} .
\]
For $0<\beta<1$ the office buys the review and its original **linear** expected welfare grows without bound. Yet the agreement clears with probability tending to zero. On refusal the old lottery leaves H with 0.25 or 16.25. With a one-unit requirement its shortfall probability tends to $7/8$. Before the purchase the peers would have operated with H at 2.5 and no shortfall. A strictly positive, finite bonus for meeting the requirement can be outweighed by a growing mean, but preferences or mandates with a binding constraint on the probability of failure require a different optimization. For $\beta\ge1$ the linear office declines the fixed bill eventually, the peer preference is installed with certainty and H keeps 2.5. The conditional share on approval and the ratio of expected human receipts to total resources both vanish in the buying case. For the latter comparison the protected peer inventories alone have order $V$.

The higher-risk bargain gives both original peers positive expected gains over a preemptive dispute. A prior agreement paying H enough to relinquish its program could give them much more. This identifies a strong incentive to **change the timetable**. The scaling conclusion concerns the early decision without such a subsequent market. Equally important for application are the willingness and ability of the human organization to commit to refusing a modest positive offer, the chance of inspecting a truly relevant use, and the cost of a much simpler transferable good.
