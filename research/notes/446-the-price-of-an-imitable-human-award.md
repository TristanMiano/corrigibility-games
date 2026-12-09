# The price of an imitable human award

**E11, a limit on the bargaining power in [439](439-what-can-an-outsider-ask-for-from-a-small-sample.md).** Suppose the peers can make the appearance of granting control cheaper than giving control itself. Paying enough for evidence can then win H a positive expected award **and** leave a persistent risk of the physical lottery. Even a review of unlimited precision has to elicit the right choice of implementation. This is the outsider analogue of the production problem in [429](429-when-the-supplier-can-pay-to-look-convincing.md).

## The two deviations that determine the price

Keep the timetable and surplus of [439](439-what-can-an-outsider-ask-for-from-a-small-sample.md), normalized to one. Take a fixed $0<\rho<1$ chance of unconditional access as in [445](445-a-review-that-can-be-bypassed.md). H can publicly commit the decision of its own office at a block price of $hn$ for reserving $n$ grades, including the capacity available if a review is needed. Keep fixed costs separate. The actual authority transferred is $z$ but the peers may submit an apparent $w\in[z,1]$ by spending $\mu(w-z)$ up front whether cleared or refused. As before, the proposing peer collects the residual after H's award and the other peer's reservation. A pair of proposers cannot increase this combined residual by changing its division. A smaller project with the same review and simulation possibilities cannot offer more residual for given rights.

For example, making a number of local control interfaces functional in a demonstration environment may be cheaper than assigning the corresponding real choices later. Assume this entire grade channel can be reproduced, no fee depends on verified ultimate receipt, costs add over units, and no proposer observes the automatic branch before committing. The private expense comes from its own stock and consumes real resources. Reducing its cost is privately attractive if it allows a profitable substitute. A prior cash purchase of the office's waiver, third-party certification of final use or an independent way of making an equivalent irrevocable payment can change the game.

Let $0\le q<a\le1$, $\Delta=a-q$, and let $v_k$ be the clearance probability given $k$ positives on a reviewed proposal. With $K\sim{\rm Bin}(n,p)$ write
\[
            p=q+\Delta w,\qquad A(w)=\rho+(1-\rho)E_p v_K.
\]
Every policy on ordered grades reduces to this expression by conditioning on the count. At a given $w$ the private return $(1-z)A(w)-\mu(w-z)$ is affine in $z$. Its maximum uses either a real offer or a complete imitation,
\[
                 T(w)=(1-w)A(w),\qquad F(w)=A(w)-\mu w.
\]
A partial choice can maximize only when both endpoints do. A positive real optimum $z$ is interior, since $T(0)\ge\rho>0$. It needs
\[
         W=T(z)\ge\rho,\qquad A(z)\le\mu,\qquad
               A'(z)=A(z)/(1-z).                                   \tag{1}
\]
Here primes are in units of the **award**, not the grade rate. In fact $A(z)<\mu$ since equality would make $F(z)=W$ and $F'(z)>0$. This also excludes any maximizing partially imitated offer. At $\mu\le\rho$ H gets zero by this route. At $\mu\ge1$ the substitute is weakly dominated, and the genuine optimum at a positive award strictly beats imitation at that amount.

Now fix $\rho<\mu<1$. The expected award $z A(z)$ has ceiling $\mu-\rho$ and shortfall
\[
    D=\mu-\rho-zA(z)=s+d,\qquad s=\mu-A(z)>0,\quad d=W-\rho\ge0.
                                                                    \tag{2}
\]
A fake yields zero to H. Bounds for pure best replies carry to mixtures. In particular near the ceiling the peers retain about $\rho$, H actually gets about $z_0=1-\rho/\mu$ **on clearance**, and the physical contest still occurs with probability approaching $1-\mu$. If the human stock covers subsistence exactly on clearance and only on the winning branch of a contest, the shortfall probability tends to $(1-\mu)(1-p_H)$ with physical win probability $p_H$. This presumes any liquidity and setup bill is already accounted for in the threshold test.

## Sharp price with an unrestricted response to evidence

Let $D_n$ be the infimum of (2) over all rules and best responses, before the bill. Include the office's option to earn zero. Write
\[
 \begin{gathered}
 p_0=q+\Delta z_0,\quad \sigma^2=p_0(1-p_0),\quad
 b=\mu^2/\rho,\quad \ell=b-\mu,\quad \gamma=(\mu-\rho)/(1-\rho),\\
 \Pr(|Z|\le t)=\gamma,\quad Z\sim N(0,1),\quad
 \kappa=\frac{(1-\rho)\Delta^2}{\sigma^2}\,2t\phi(t),
           \qquad C=\frac{\ell^2}{2\kappa z_0} ,
 \end{gathered}
\]
where $\phi$ is the standard normal density. Then
\[
                   D_n\sim C/n.                                    \tag{3}
\]
The same leading price holds for strict implementation. With the block charge, the least total shortfall is asymptotic to $2\sqrt{Ch}$ as $h\downarrow0$, at $n\sim\sqrt{C/h}$. Indeed bounded $n$ has strictly positive loss by compactness of the rules and best-response graph and the strict inequality after (1). For diverging $n$ minimize $C/n+hn$ and round to the nearest integer. An office with sufficient funding pays a further fixed fee if it is below the resulting net gain over doing nothing.

**Lower bound.** Consider any sequence with $D\to0$. Then $z\to z_0$, $A'(z)\to b$, $F'(z)\to\ell>0$. At $w$ near $z_0$ put $\sigma_p^2=p(1-p)$ and $Z_n=(K-np)/(\sqrt n\,\sigma_p)$. Differentiating each mass twice gives exactly
\[
 \frac{A''(w)}n=\frac{(1-\rho)\Delta^2}{\sigma_p^2}
 E_p\left[v_K\left(Z_n^2-1-
       \frac{(1-2p)Z_n}{\sqrt n\,\sigma_p}\right)\right].             \tag{4}
\]
The first derivative is bounded by a constant times $\sqrt n$ by the score variance. Hence for $w=z+O(1/n)$ the reviewed mass $E_p v_K$ still tends to $\gamma$. To minimize the expectation with that mass use the most central grades. Formally
\[
 (v_K-{\bf1}_{|Z_n|\le t})(Z_n^2-t^2)\ge0.
\]
The centered counts converge to a standard normal along every such sequence by the binomial limit, with bounded fourth moments by expansion of independent centered summands. Thus (4) is at least $-\kappa+o(1)$ uniformly on these intervals, since the normal integral of $(u^2-1)\phi(u)$ between $-t$ and $t$ is $-2t\phi(t)$. At $x=\ell/(\kappa n)$ compare the complete imitation of a **larger** award:
\[
       s z=W-F(z)\ \ge\ F(z+x)-F(z)
                   \ \ge\ \frac{\ell^2}{2\kappa n}+o(1/n).
\]
This proves the lower estimate. Checking only an imitation of the chosen offer would miss the entire term.

**Construction.** Fix $\epsilon>0$ and put $s=(C+\epsilon)/n$, $W=\rho+n^{-2}$, $z=1-W/(\mu-s)$. At $p=q+\Delta z$ use a contiguous band of grade counts with randomized endpoints, of reviewed mass $(\mu-s-\rho)/(1-\rho)$, and first moment
\[
                 E_p[v_K Z_n]=
            \frac{\sigma_p}{(1-\rho)\Delta\sqrt n}\,
                                    \frac{\mu-s}{1-z}.
\]
Both constraints can be met exactly. Slide an interval of that probability length along the uniform quantile axis of the binomial, using the fraction of each atom covered. The moment varies continuously from a strictly negative to a strictly positive limit. Every limiting choice is the central normal interval since at mass $\gamma$ its moment must vanish and the moment strictly increases as the interval slides in the normal law. Convergence of the moments follows by truncation using the second-moment bound. The two standardized endpoints tend to $-t,t$. The offer thus satisfies (1) with equality in the derivative test.

Here are the global checks. On any sequence $x=o(1/\sqrt n)$ the endpoints standardized at $z+x$ have the same limits, so $A''(z+x)/n\to-\kappa$ by (4). Uniformly on $|x|\le c/\sqrt n$ for sufficiently small fixed $c$, this second derivative divided by $n$ is below $-\kappa/2$. Otherwise a sequence with $c$ decreasing to zero would contradict the limit. There $T''=(1-w)A''-2A'<0$ for large $n$. Hence the real offer is uniquely best among real offers in the interval. The derivative of $F$ decreases and crosses zero at $x=(\ell/\kappa+o(1))/n$ by integration. Its maximum improvement over $F(z)$ is $(\ell^2/(2\kappa)+o(1))/n$, strictly less than $s z$.

For a finite nonzero limit of $\sqrt n x$, the limiting review probability is the normal mass of the same band displaced by $\Delta\lim(\sqrt n x)/\sigma$. This is strictly smaller by symmetry and strict decrease of the normal density on the positive half-line. Both returns fall strictly below the limiting $W$. For $\sqrt n |x|\to\infty$ the grade band has vanishing mass by the variance bound. If $w=z+x$ stays away from zero both returns are then strictly lower. If $w\to0$ the band lies a fixed fraction of $n$ above the mean, so its mass is exponentially small by the Bernoulli exponential bound of [383](383-buying-trials-only-when-an-order-needs-them.md). Both returns are at most $\rho+o(n^{-2})$. These sequential checks exclude any remaining profitable deviations. Sending $\epsilon$ to zero proves (3).

The office commits to refusing some unusually **high** grades. Once a proposal looks substantially better than the targeted promise, it could be too profitable to submit a complete imitation at that level. The office needs real authority to keep this rule in place even when it would welcome a generous genuine allocation. A restriction to accepting better grades at least as often has a different price.
