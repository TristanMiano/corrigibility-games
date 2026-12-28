# Funding the last sustaining opportunity

At the highest input cost admitting a productive active equilibrium, [795](795-one-initial-loss-can-control-an-infinite-path.md) finds that even a near-optimal plan can require endless revision with positive probability. But under [796](796-what-a-last-negotiation-does-to-the-first.md) a known finite deadline ordinarily selects inactivity there. Can an initial controller actually buy the faraway opportunity that reconciles these conclusions? The separated-root investment test in [797](797-why-buy-capacity-for-a-distant-successor.md) leaves precisely this boundary open.

Set $\delta\Delta>1$, $h=h_m$, $K=K_c>T$, $b=K-T$, $B=\delta^2 h^2/(2K^3)>0$, and
$$
               u=c'(b)=2\kappa(1+b).
$$
Take the same physical deposit, attack, control and verification conditions of 797 with $L>b$. Its unprotected use adds radius $e$ at the first site after the $N$ meetings. Use (22) for $W_N$. The following are eventual choices as $N$ grows.

* If $c(b)>b$, make no deposit. The equilibrium pre-change goals are retained on ordinary independent production.
* If $c(b)\le b$, choose a unique positive $e_N$ supporting **every** trade. The choice and net gain satisfy
$$
 \begin{aligned}
         N(e_N-b)&\longrightarrow (u^{-1/2}-1)/B,\\
   \max_e W_N(e)&=b-c(b)+\frac{(\sqrt u-1)^2}{B N}
                                      +o(1/N).                  \tag{424}
 \end{aligned}
$$
If $u=1$ the optimal deposit is exactly $b$. At $c(b)=b$ the marginal cost is $2(1+b)/(2+b)>1$. Thus the deposit is slightly **below** the critical level, giving a strictly positive gain of order $1/N$ at every sufficiently large finite horizon. A fixed charge independent of the chosen positive amount would remove that equality case. The activation claim is for an optimal finite campaign. Fixing any one subcritical deposit while letting the campaign grow would select inactivity at the early meetings.

## Proof

From $T$ up to $K$ the iterates are nonincreasing, and from $K$ up they decrease to $K$. On every fixed interval of deposits below $b$ bounded away from $b$, convergence to $T$ is uniform by monotonicity. Near zero, strict withdrawal gives gain $\delta^N e-c(e)$, negative for any small positive deposit eventually. For large $N$ every positive optimizer that can compete with zero and $e=b$ must approach $b$, and its final iterate must tend to $K$. Indeed the gross benefit is bounded by $F^N(T+L)-T\to b$, so no higher limiting expense can help, and a positive deposit separated on the lower side has vanishing gross benefit. These arguments also exclude any positive choice when $c(b)>b$.

For the remaining comparison, every iterate of a competing sequence near $b$ remains close to $K$, squeezed between the starting and final values. In a neighborhood of $K$ trade is strictly selected. The update on displacements $x$ is
$$
              \Phi(x)=F(K+x)-K=x-Bx^2+O(x^3).
$$
It is increasing and strictly concave there. The whole interval of starting values staying in this neighborhood through step $N$ is an interval by monotonicity. The objective there is strictly concave by composition and strict convexity of cost.

Uniformly for $s$ in a compact subinterval of $(-1/B,\infty)$ we have
$$
   N\Phi^N(s/N)\to\frac{s}{1+Bs},\qquad
       (\Phi^N)'(s/N)\to(1+Bs)^{-2}.                            \tag{425}
$$
To verify the first estimate, write $y_j=N\Phi^j(s/N)$. On bounded ranges $y_{j+1}=y_j-B y_j^2/N+O(1/N^2)$. The function $Y(v)=s/(1+Bsv)$ satisfies this step up to $O(1/N^2)$ at mesh $1/N$ uniformly on $[0,1]$. Until the approximation error exceeds one, each error is bounded by the preceding one times $1+C/N$ plus $C/N^2$, for a common constant $C$. Summation gives $O(1/N)$, so the exit never occurs for sufficiently large $N$. For the derivative sum $\log\Phi'(y_j/N)=-2B y_j/N+O(1/N^2)$ over $j$. Its limit is $-2B\int_0^1Y(v)\,dv=-2\log(1+Bs)$.

The limiting derivative of $W_N(b+s/N)$ with respect to **deposit** is $(1+Bs)^{-2}-u$, positive and negative on the two sides of the claimed limiting displacement. Bracket that point inside the convergence interval. Strict concavity and the exclusion of all distant competing deposits now give the optimum, including the exact value at $u=1$ using $\Phi'(0)=1$. Expanding the cost at this choice gives the second line of (424). At equality the positive first-order correction beats zero. This also supplies the positive candidate used in the comparison with any distant optimizer.

With the parameters of 795, $b=4/3$, $B=9/80$ and $c(b)=b$ at $\kappa=3/10$. Thus $u=7/5$. The funded campaign sustains the same sequence of negotiated objectives on every fixed prefix in the limit even though any fixed smaller terminal stock would lose that power. More precisely the implementation (6) approaches the same coefficients at every meeting uniformly over this campaign since the iterates stay within $O(1/N)$ of $K$. The count of substantial revisions can go to infinity while the net private gain tends to zero.
