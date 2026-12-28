# Which bargaining rights change the age of a priority?

In [1003](1003-choosing-how-many-future-partners-to-find.md)
inspections were chosen before the offer and revealed
rates, with centered directions. Here are implications
for the date of the most influential old contract,
and for persistence of the resulting preference.
Retain that symmetry, the one appointment and
the choice of the highest rate on value ties.

## Market growth and the dates that matter

Suppose the number inspected at date $i$ satisfies
$$
       m_i\sim C i^{P-1}(\log i)^q,\qquad
                  P\ge1,\quad q\ge0,\quad C>0 .                \tag{667}
$$
For $k_i=k(i+1)^{-d}$, $k,d>0$, (639) gives
three possibilities **within the same physical
search technology**, depending on counterproposal
cost $c$.

* With $c\ge g(\rho)$, $P=1+d\alpha/(\alpha+1)$,
  $q=0$.
* With $\operatorname{ess\,inf}g<c<g(\rho)$,
  $P=1$, $q=1$.
* With $c\le\operatorname{ess\,inf}g$, $P=1$,
  $q=0$.

Let $I_t$ be the leader of (619) among the
contracted buyers and define $n=n(t)$ by
$n^{P+\alpha}(\log n)^q=t^\alpha$, taking
the solution above one for large $t$, and
$a=t/n$. Then $I_t$ has order $n$ in
probability with upper and lower bounds
as in 996. In particular,
$$
     \log I_t/\log t\ \to\ \alpha/(\alpha+P)
                                      \quad\text{in probability},\tag{668}
$$
using $\log(1+I_t)$ at zero. With a large price
for counteroffers and rapidly improving inspections
the most influential contract can come from a
**smaller** power of the age of the market.
Its owner's rate is more nearly maximal, to
within order $1/a$. If customers can keep all
extra surplus past a threshold, even increasing
inspection as $\log i$ changes only a slowly
varying factor in the age scale.

To verify this claim put the **inspected** records
at $(i/n,aX)$. On a rectangle with first coordinate
in $[0,K]$ and second in $[0,M]$, the number of
trials is asymptotic to $C n^P(\log n)^q K^P/P$.
This follows by a Riemann sum, bounding the
initial part $i\le\epsilon n$ by a constant
times $\epsilon^P$ after normalization, apart
from finitely many small $i$. Success probability
is asymptotic to $c_0 M^\alpha/a^\alpha$ where
$c_0$ is the constant of (618). The same
binomial and conditional sampling proof as
996 gives a Poisson limit of intensity
$$
             C c_0\alpha x^{P-1} y^{\alpha-1}\,dx\,dy .          \tag{669}
$$
Indeed a uniform record in the rectangle comes
from a date with limiting distribution function
$(x/K)^P$, and for any fixed number sampled
the chance of two from the same date goes to
zero since the largest date fraction is $O(1/n)$.
The best record each date has smallest $X$,
so on the earlier rectangles that supply
leadership it is also the best at every
later test date among records from that date.
No competing lower rate from that date
can affect this comparison. The deterministic
localization in 996, now with $na=t$ and
$n=o(t)$, gives (668), the second-best gap,
and (621) for the actual contracted sum.
There are still only $t+1$ signed contributions.
The directions of the winning records are
independent uniform conditional on the directory
rates, since no orientation is used for selection.

## A persistence formula

Let $Z,Z'$ be independent with density
$z^{\alpha-1}(1-z)^{P-1}/\mathrm B(\alpha,P)$
on $(0,1)$, with $\mathrm B$ the beta integral.
For $h\ge1$ put
$$
  H_h(z)=\frac{
    \int_0^1 v^{\alpha-1}
             (1-v+(h-1)(z-v)_+)^P\,dv}
              {\mathrm B(\alpha,P+1)} .
$$
Then
$$
 \lim_{t\to\infty}\Pr(I_t=I_{\lfloor ht\rfloor})
    =\mathbb E[1/H_h(Z)],\qquad
 -\left.\frac{d}{dh}\mathbb E[1/H_h(Z)]\right|_{1+}
    =\frac{\alpha+P}{2}\,\mathbb E|Z-Z'| .                      \tag{670}
$$
As in 997 this probability limit is the
limiting directional correlation of the
**actual** priorities. With $P=1$ the
persistence is exactly (622), even in the
logarithmic inspection case.

For a putative leading point at loss $a_0=\gamma x+y$
write $z=y/a_0$. In (669) integrating over the
first coordinate to the more demanding of
the two rival cutoffs gives intensity
$$
 \frac{C c_0\alpha a_0^{\alpha+P}}{P\gamma^P}
                     \mathrm B(\alpha,P+1)\, H_h(z).
$$
This follows by putting the other point's height
equal to $a_0 v$, as in (623). The possible
leaders have intensity proportional to
$a_0^{\alpha+P-1} z^{\alpha-1}(1-z)^{P-1}da_0\,dz$.
Integrate against the exponential of minus the
competitor intensity. The integration over $a_0$
is proportional to $1/H_h(z)$, with normalization
fixed by probability one at $h=1$. Differentiation
at unity gives
$H'_1(z)=(\alpha+P)\mathbb E[(z-Z')_+]$
by the ratio of beta integrals. Boundedness
for $h$ near one justifies the differentiation.
This proves (670).

For a positive density at the endpoint,
$\alpha=1$, the derivative magnitude is
$P/(2P+1)$, by integrating
$\mathbb E|Z-Z'|=2\int_0^1[(1-z)^P-(1-z)^{2P}]dz$.
The initial loss of persistence over a small
**relative** extension of a long history is
strictly faster for $P>1$ than with fixed
search. In contrast, in the middle price band
a choice of the **first** satisfactory record
among draws above the threshold would have the
same value. For that selection the chance at
date $i$ of a shortfall $\le x$ sufficiently
near zero is $F(x)(1-q_0^{m_i})/(1-q_0)$ where
$q_0=\Pr(g(r)<c)$. Indeed a successful batch
chooses a conditional draw and a failed batch
cannot reach the small tail. This gives the
fixed-search power and **no** logarithmic
factor. One can couple selected rates on a
fixed rectangle with independent draws conditional
on success by drawing a success flag first.
The expected number of lost rectangle points
is at most $O(1/n)\sum_{i\le K n}q_0^{m_i}=o(1)$
at the fixed-search scale, since $m_i\to\infty$.
Thus the changing rate scale under tied
contract choices should not be read as a
unique equilibrium prediction.
