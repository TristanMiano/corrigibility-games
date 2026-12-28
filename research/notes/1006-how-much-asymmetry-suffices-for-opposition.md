# How much asymmetry suffices for opposition?

The conclusion in (645) could depend on a persistent
mean even among the most patient partners. What if
these partners' priorities are **almost exactly
balanced**? We can give a sharp crossover, including
a limiting law when the forecast and actual
purchases are evenly matched in order of magnitude.

## Almost balanced customers

Take (618), (640) without a descriptive signal,
and a fixed unit direction $e$ in at least three
public dimensions. Write
$$
 u_i=\mu(X_i)e+\sqrt{1-\mu(X_i)^2}\,U_i,
 \qquad X_i=\log(\rho/r_i),\quad 0\le\mu\le1,
                                                                  \tag{647}
$$
where the $U_i$ are independent uniform directions
in $e^\perp$, independent of rates. Thus customers
share a need for one service but disagree on
several others. The service share is a parameter
of actual priorities. Suppose, with $d,b>0$,
$$
         -\log\mu(x)\sim d/x^b\quad(x\downarrow0).              \tag{648}
$$
The particular exponential scarcity is a stress
test, not required for (645). An analogous limiting
case is an issue entirely absent from the interests
of customers near the upper bound. Another is a
concern with only polynomially declining share.
An independent reason to expect (648) specifically
would be needed for prediction. For example the
issue might concern an exceptionally rare immediate
hazard in a class of progressively more durable
habitats. A power dependence of its frequency on
durability would be much less restrictive than
(648). The mean profile is $m_j=m_j^+ e$, with
$m_j^+=\mathbb E[r^j\mu(X)]$. Assume the language
can store this profile and its successive shifts.
The physical comparison and earlier votes are
exactly those of 1004.

## The cost in the exponent of the forecast

Let $B_t=\sum_{i=0}^t m_{t-i}^+$ and
$D_b=(b+1)(d/b^b)^{1/(b+1)}$. Then
$$
     \log(\rho^t/B_t)
             \sim D_b\,t^{b/(b+1)}.                             \tag{649}
$$
For the single term $m_t^+/\rho^t$ integrate
$\exp(-tX)\mu(X)$. Off a fixed small neighborhood
of zero the contribution is exponentially small.
Within it use $d-\epsilon$ in place of $d$
for an upper bound by (648), and minimize
$t x+(d-\epsilon)x^{-b}$ over $x>0$.
With $d$ itself the minimizer is
$x_*=(bd/t)^{1/(b+1)}$, value
$D_b t^{b/(b+1)}$. For a lower bound integrate
over $[x_*,(1+\epsilon)x_*]$ with $d+\epsilon$.
This interval has probability asymptotic to
$c((1+\epsilon)^\alpha-1)x_*^\alpha$,
costing only $O(\log t)$ in the exponent.
The exponent bound divided by $t^{b/(b+1)}$
approaches the desired one as $\epsilon\downarrow0$.
Finally $m_{j+1}^+/m_j^+\to\rho$ by concentration
of the positively tilted law, as in 1005.
Thus $B_t/m_t^+\to1/(1-1/\rho)$ by the
geometric domination there. The forecast
profile divided by $B_t$ converges in (382)
to the public profile $(\rho^k e)_k$ with
zero private coefficient.

## Comparing to the purchased terms

Let $n=t^{\alpha/(\alpha+1)}$, and let $L^*_t$
be the least loss (619). On late doubling
blocks, for any fixed small $\epsilon>0$,
almost surely
$$
     t^{\alpha/(\alpha+1)-\epsilon}
              \le L^*_t\le t^{\alpha/(\alpha+1)+\epsilon}.
                                                                  \tag{650}
$$
For the upper bound use (625) with $R$ the block
index. For the lower bound if at any time in
$[T,2T]$ a loss were below
$z=(2T)^{\alpha/(\alpha+1)-\epsilon}$,
it would require $i\le z/\gamma$ and
$X_i\le2z/T$ eventually. The union bound
is $O(z^{\alpha+1}/T^\alpha)$, summable over
doubling $T$. This proves (650).

The positive $e$ component of the **realized**
purchases is $o(B_t)$ almost surely for this
whole class. To prove this claim, ignore rates outside a
small neighborhood of the endpoint as in (646),
taking $q>1$ close enough to $\rho$.
For the remaining draws partition by
$2^{-j-1}<\mu\le2^{-j}$, $j\ge0$.
Almost surely for all sufficiently large $i$
the occupied band has $j\le i^K$ for a fixed
large $K$, by (648) and the summability of
$O(i^{-K\alpha/b})$ for $K>b/\alpha$.
For any one band the probability of drawing
in it with **unconditional** mass in that band
at or above the drawn rate less than $z$ is
at most $z$, by the conditional quantile bound
multiplied by the band's mass. Use $z=q^{-i/2}$
and sum over these polynomially many bands.
Thus eventually $m_t^+\ge
q^{-i/2}\mu(X_i) r_i^t/2$ simultaneously
at all $t$ for such draws. Dominated summation
as in (646) proves the claim, including all
delays by the geometric bound. For each of the
finitely many initial exceptions its own rate
is strictly smaller than $\rho$ almost surely.

For the comparison of dominant magnitudes
also observe that on the block candidates (625)
the component along $e$ is at most
$\exp[-c'(a/R)^b]$ of the raw magnitude, where
$a=T^{1/(\alpha+1)}$, while unlisted terms
have at least a logarithmic gap of any fixed
multiple. Thus relative to the greatest raw
magnitude $\exp(\gamma t-L^*_t)$ the sum
of the $e$ terms is smaller than any inverse
power of $t$ eventually. The perpendicular
purchases in (647) have norm, at delay zero,
at least a fixed inverse power of $\log t$
times this greatest magnitude, by 998.
Indeed the change to length
$\sqrt{1-\mu^2}$ on the at most two close
candidates is negligible. The common upper-rate
shape estimate of (626) still holds for this
perpendicular sum, with all signs supplied by
the $U_i$.

It follows that the normalized post-sale
priorities have three regimes.

* For $b<\alpha$ they converge almost surely to
  $G(-e)$, since (649)–(650) make all realized
  terms negligible even after summing the
  $t+1$ possible leading magnitudes.
* For $b>\alpha$ the forecast is negligible
  relative to the perpendicular sum. The whole
  cluster set is the image under $G$ of the
  unit sphere of $e^\perp$, by the same
  near-leader estimates applied to the uniform
  directions in this subspace and 907. Their
  single-date limiting law is uniform there.
* At $b=\alpha$, put
  $p=\exp[-c D_b^{\alpha+1}/(\gamma(\alpha+1))]$.
  The one-date limiting law is
  $$
        p\,\delta_{G(-e)}+(1-p)\,\mathcal L(G(U)).              \tag{651}
  $$
  Indeed the chance the least scaled loss
  exceeds $D_b$ tends to $p$ by (620).
  Outside an arbitrarily small margin around
  that threshold one side dominates exponentially
  in $n$, and the leading perpendicular mark
  is independent of the comparison. Use the
  gap estimate of 996 on the winning-purchase
  side. Both components' supports are visited
  in arbitrarily small neighborhoods infinitely
  often almost surely, by the tail argument
  of 907. The needed invariance under deleting
  finite purchases holds because either the
  perpendicular norm or the negative forecast
  grows at rate $\rho$ and finite realized
  prefixes have smaller rates. Keep the
  deterministic forecasts on deleting a
  random prefix. This does not classify
  possible exceptional transition shapes.

A polynomial lower bound $\mu(x)\ge c_0x^a$
near zero, $a>0$, already gives the first
conclusion, since $m_t^+/\rho^t$ is bounded
below by a multiple of $t^{-\alpha-a}$ by
integrating from $1/t$ to $2/t$. If instead
$\mu$ vanishes throughout a neighborhood of
zero, (650) and 998 give the second conclusion.
Thus the relation between the most patient
agents and the **forecast** of their interests
matters even when they are arbitrarily close
to directional neutrality.
