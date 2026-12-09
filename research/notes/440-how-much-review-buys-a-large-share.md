# How much review buys a large share?

**E11, resolving many small entitlements.** Under [439](439-what-can-an-outsider-ask-for-from-a-small-sample.md)'s early authority, a sufficiently informative sample can secure almost all the surplus for H. The required number of observations depends on how often **a real entitlement looks unusable**. We derive a sharp transition between rare and common such mistakes. [The next comparison](441-a-growing-human-award-on-vanishingly-few-projects.md) gives the limiting price when useful discrimination grows only as fast as the noise. This concerns an operating surplus at stake in the earlier decision. A fraction of that surplus can be a very different fraction of all goods.

## Quantities and main conclusions

Allow the grade probabilities $q<a$ to vary with the number $n$ of trials. Assume $a$ stays bounded away from zero, and set
\[
       B=n(1-a),\qquad N=n(a-q),\qquad
       D=\frac{N}{\sqrt{B+N}}.
\]
$B$ is the expected number of bad grades even at full delivery. $N$ is the expected reduction in bad grades when going from no award to the full award. $B$ is a count, distinct from the value of a service in the earlier game. Write $F_n$ for the greatest $zA$ achievable in 439 over **all** randomized rules, before paying for the review. Its associated probabilities concern the effective registered offer and the old physical lottery. Include the zero award. In the statements about optimal behavior it is the chosen release that counts, including the chances of a mistaken refusal.

* $F_n\to1$ **iff** $D\to\infty$. If $D\to0$, then $F_n\to0$. Many observations can have almost no value when precision per observation falls.
* In the first regime put $U=N^{2/3}/(\log N)^{1/3}$. If $B/U\to b\in[0,\infty)$ then
\[
             1-F_n\sim (N\log N)^{-1/3}
             \min_{r>0}\left(r+\sqrt{\frac32}\frac{\sqrt{b+r}}{r}\right).
                                                                    \tag{1}
\]
In particular with accurate positives the constant is $3(3/8)^{1/3}$. At the optimum about one third of that leading deficit is the share kept by the peers conditional on success, two thirds the probability of refusal.
* Still with $D\to\infty$, if $B/U\to\infty$, put $M=N/\sqrt{aB}$. Then
\[
                      1-F_n\sim\frac{2}{\sqrt M\,(\log M)^{1/4}} .  \tag{2}
\]
The two contributions to this deficit are now asymptotically equal. At fixed $0<q<a<1$ the loss falls as $(n\log n)^{-1/4}$, in place of the faster $(n\log n)^{-1/3}$ at $a=1$ with fixed $q<1$. These are rates with the optimal response by both sides.

For many real applications the cost of achieving the opportunity to check an actual allocation will matter more than a small improvement in these rates. A participant can also buy an ordinary verifiable entitlement, if one exists. The results identify which competing prices need to be compared.

## Reduce all scores to one local variable

At a positive inducible award define
\[
 \mu=n(1-p)=B+u,\quad u=n(a-p)=N(1-z),\quad
       \sigma^2=np(1-p)=p(B+u),\quad x=u/\sigma .
\]
Let $K$ count good grades and $I$ be the event of approval. The derivative in (1) of 439 gives
\[
   \frac{A}{x}=\operatorname{Cov}\left({\bf1}_I,
                       \frac{K-np}{\sigma}\right),\qquad
                  \frac{1-A}{A}\ge \frac1{x^2}.                    \tag{3}
\]
The inequality follows by squaring and using the two variances. Any sequence approaching the full surplus needs $u/N\to0$ and $A\to1$. Thus $p$ stays bounded away from zero, $x\to\infty$ and $D\to\infty$ since $u/\sqrt{B+u}$ increases in $u\le N$. If $D\to0$ with $N$ bounded below away from zero along a subsequence, then $B\to\infty$, $N=o(\sqrt B)$, and $p\ge q=a-N/n$ stays bounded away from zero. Equation (3) forces all positive awards to have vanishing approval. Along a subsequence with $N\to0$, eventually $N\le q$ and 439 already gives zero. This proves the small-$D$ assertion by subsequences.

The following tail estimate is the key to both of the more precise rates. Suppose $p$ stays bounded below, $x\to\infty$ and $0<u<N$. Then the award is attainable eventually and its maximum approval probability satisfies
\[
                1-A_*(p)\sim\frac1{x\sqrt{2\log x}} .               \tag{4}
\]
Indeed $u\le \mu$, so $x\le \sigma/p$ and $\sigma\to\infty$. In particular $u>p$ eventually, the feasibility test $p\le an/(n+1)$. First check $A_*\to1$. A pure threshold near $np$ has probability derivative of order $n/\sigma$ by the binomial mass formula below. Mix that test in proportion
\[
        \gamma=\frac{1}{(a-p)A_{\rm test}'(p)+1-A_{\rm test}(p)}
\]
with accepting unconditionally. This satisfies the local equality in 439 and $\gamma=O(1/x)$. Whether or not this particular mixture gives the global incentive, (2) of 439 maximizes acceptance at the local equality **and** is globally incentive compatible. This proves the preliminary limit. It also proves sufficiency of $D\to\infty$ by taking $u=N/\sqrt D$, for which $x\ge\sqrt D$ and $u/N\to0$.

## Proof of the tail estimate

Let $k$ be the boundary grade for the optimal rule, $v$ the probability of accepting this grade. The derivative identity in 439 now gives
\[
  v\Pr_{n-1,p}(K=k-1)+(1-v)\Pr_{n-1,p}(K=k)
                             =A_*(p)/u .                            \tag{5}
\]
Here the two probabilities use $n-1$ trials. The threshold is below the mean by a diverging number of standard deviations, since $A_*\to1$. In detail, on any interval of bounded standardized distances the binomial masses are bounded below by a positive constant times $1/\sigma$ by Stirling's formula. Summing over one such interval below a purported bounded threshold contradicts vanishing refusal. A still higher threshold would only strengthen that contradiction.

We need a relative estimate near the tail, including when almost every grade is positive. Since $u\le\mu$, some mass on the left of (5) is at least a constant times $1/\mu$. In **bad** grades this is an upper-tail point. If $Z$ is a binomial variable of mean $m$, the exponential Markov bound applied to $E e^{s Z}\le\exp(m(e^s-1))$ gives
\[
       \Pr(Z\ge m+y)\le\exp[-y^2/(2(m+y))]\quad(y\ge0).
\]
Use $s=\log(1+y/m)$ and integrate $\log(1+t/m)\ge t/(m+y)$ up to $y$. Applied to the indicated mass with $m=\mu+O(1)$ this gives a distance $O(\sqrt{\mu\log\mu})$. Therefore $t=(np-k)/\sigma=O(\sqrt{\log\sigma})$ since $p$ is bounded below.

For $|j-np|=O(\sigma\sqrt{\log\sigma})$ the factorial formula gives
\[
           \Pr_{n,p}(K=j)=\frac{1+o(1)}{\sqrt{2\pi}\,\sigma}
                         \exp\!\left(-\frac{(j-np)^2}{2\sigma^2}\right).
\]
Indeed both expected grade counts are at least $\sigma^2$. Expanding the log factorial expression about their means gives the displayed quadratic with cubic remainder $O((\log\sigma)^{3/2}/\sigma)$ and relative prefactor error $O(\sqrt{\log\sigma}/\sigma)$. Reducing either count by one has vanishing relative effect in this range. Substitution in (5) yields $\exp(-t^2/2)/\sqrt{2\pi}\sim1/x$ and $t\sim\sqrt{2\log x}$.

Finally, at $j=k-i$ the ratio of the next mass down to the current mass is $j(1-p)/[(n-j+1)p]$. Its deficit from one is asymptotic to $t/\sigma$ uniformly for $0\le i\le C\sigma/t$ at any fixed $C$. It decreases as a ratio further down the tail. Hence the sum of the masses at and below $k$ is asymptotic to the mass at $k$ times $\sigma/t$. For the upper bound sum the infinite geometric series at the first ratio. For the lower bound sum the first $\lfloor C\sigma/t\rfloor$ terms at the smallest ratio there and then let $C$ grow. Including only a fraction of the mass at $k$ has vanishing relative effect. This proves (4) without imposing a normal approximation at an unbounded distance without an error check.

## Optimizing the amount left for the peers

For any nearly complete sequence the loss at an optimal rule for its award is
\[
          1-zA_*=\frac uN+
                 (1-u/N)(1-A_*)\sim
              \frac uN+\frac{\sqrt{p(B+u)}}{u\sqrt{2\log x}}.        \tag{6}
\]
It is legitimate to use (4) here by (3). When $B/U\to b<\infty$, put $u=rU$ at a fixed $r>0$. Then $a,p\to1$ since $B+u=o(n)$, and $\log x\sim(\log N)/3$. Dividing (6) by $(N\log N)^{-1/3}$ gives the function in (1). Every optimizing sequence has $u/U$ bounded above by the first term. It is bounded away from zero by the second, since $x\le C\sqrt u$ and thus that term is bounded below by a positive constant times $1/\sqrt{u\log U}$. Taking subsequences proves (1). The unique minimizer solves
\[
            r^2\sqrt{b+r}=\sqrt{3/2}\,(b+r/2).
\]
The left side divided by $b+r/2$ increases strictly from zero to infinity. At $b=0$ this gives $r=(3/8)^{1/3}$ and the second contribution is twice the first.

When $B/U\to\infty$, $M\to\infty$. Put $u_0=N/[\sqrt M(\log M)^{1/4}]$. Then $u_0=o(B)$, since $(u_0/B)^4=a N^2/(B^3\log M)$ tends to zero. For $B\le N$ use $\log M\ge(\log N)/2$ and $B/U\to\infty$, and for $B>N$ use $N^2/B^3\le1/N$. At $u=r u_0$, $p/a\to1$ and $x\sim r\sqrt M/(\log M)^{1/4}$. On dividing (6) by $u_0/N$ the limiting function is $r+1/r$. The first term again bounds $r$ above on optimizing sequences and the second excludes $r\to0$ since $x\le (1+o(1))u/\sqrt{aB}$. The unique optimum is one. This proves (2).
