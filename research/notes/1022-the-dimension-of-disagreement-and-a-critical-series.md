# The dimension of disagreement and a critical series

How special is the three-issue law (685)? Consider
the same equilibrium of [1021](1021-how-close-to-shared-must-the-buyers-be.md)
with $d\ge2$ enduring issues and **nonincreasing**
deterministic $q_t=1-\rho_t\to0$. Write
$p=(d-1)/2$. The sharp threshold is
$$
      \|p_t-p'_t\|\to0\ \text{a.s.}\quad\Longleftrightarrow\quad
                      \sum_{t\ge1}q_t^p/t<\infty.               \tag{689}
$$
On divergence the path of inner products has
the whole interval $[-1,1]$ as cluster set almost
surely. For either series outcome its logarithmic
occupation converges to point mass at agreement.
Only the increase of shared interest is varied.
The smaller the dimension, the more demanding
the condition on that increase. For example if
$q_t=1/\log^\beta(t+2)$ with $\beta>0$, the
critical power is $2/(d-1)$ with actual alignment
on the strictly larger side. On each line the
controller and visitors still negotiate for
the same reasons. The resulting shared orientation
continues to wander.

The key issue for a proof from (687) is that
an expectation of increasing agreement leaves
room for large rare departures. We first
construct a test which assigns the right weight
to a small local disagreement, then use the
test on the discrete process. No diffusion
approximation at an infinite horizon is assumed.

## Solving the test equation

Fix $z<2$ and $0<q\le1/2$. Write
$D=x+q(1-x)$, $a=x(2-x)D$, and use the
unnormalized density in (447),
$$
         \pi_q(x)=[x(2-x)]^{p-1}D^{-2p}.
$$
By the identity in 943 in the new variable,
$\mathcal A_q f=(a\pi_q f')'/\pi_q$.
On $0\le x\le z$, let $h_q(0)=0$ and
$$
  h'_q(x)= q^p\frac{\int_0^x\pi_q(y)\,dy}{a(x)\pi_q(x)},
          \qquad \mathcal A_q h_q=q^p.                         \tag{690}
$$
Use the continuous extension at zero. To see
smoothness insert $y=xu$, obtaining
$$
 h'_q(x)=\frac{q^p D^{2p-1}}{(2-x)^p}
    \int_0^1 u^{p-1}(2-xu)^{p-1}
       (q+(1-q)xu)^{-2p}\,du .                                 \tag{691}
$$
The integral is differentiable to any finite
order under the integral for $q>0$ and the
equation extends. For $p=1$ this gives (688)
with right side $q$. For every fixed $z<2$
we need three estimates, with constants
depending on $p,z$:
$$
 \begin{aligned}
   c(x+q)^{p-1}&\le h'_q(x)\le C(x+q)^{p-1},
       &|h''_q(x)|&\le C(x+q)^{p-2},\\
   \|h_q\|_{C^3}&\le C q^{-3},&
   \int_0^{1/2}\|\partial_q h_q\|_\infty\,dq&<\infty .
 \end{aligned}                                                  \tag{692}
$$
For $x\le q$ the factors in (691) give the
first comparison directly. For $x\ge q$
substitute $v=y/(2-y)$ in the numerator
of (690), then $u=(2-q)v/q$. The identity is
$$
 q^p\int_0^x\pi_q(y)\,dy
    =\frac{2^{2p-1}}{(2-q)^p}
        \int_0^{(2-q)x/[q(2-x)]}
                       \frac{u^{p-1}}{(1+u)^{2p}}\,du.          \tag{693}
$$
It is now bounded above and below by positive
constants. Combine with
$a\pi_q=[x(2-x)]^p D^{1-2p}$
to get the first comparison. Each of up to two
$x$-derivatives of the positive factors in (691)
costs at most a constant times $(x+q)^{-1}$
per derivative relative to those factors, since
$u/(q+(1-q)xu)\le2/(q+x)$.
This proves the remaining spatial estimates
as $p\ge1/2$.

For the $q$ derivative on $x\le q$, (691)
bounds $|\partial_q h'_q|$ by $C q^{p-2}$.
For $x\ge q$ use (693). The upper endpoint
of the integral has relative derivative bounded
by $C/q$ and is at least $c x/q$. Its derivative
contribution to that integral is bounded by
$C(q/x)^p/q$. Other relative derivatives are
at most $C/x$ there. Hence
$$
  |\partial_q h'_q(x)|\le
      C(x^{p-2}+q^{p-1}/x)\qquad(x\ge q).
$$
The integral of these bounds in $x$ from
zero to $z$ is integrable in $q$ at zero
since $p>0$. This proves (692). It also
gives uniform convergence to a continuous
limit $h_0$ on each such interval. The
positive lower bound on derivatives away
from zero makes the limit strictly increasing.
On any closed subinterval of $(0,2)$ the
same integrability in $q$ holds directly
for the sup norm of $\partial_q h'_q$.

## Two versions of the test on the full interval

For the divergence direction extend $h_q$
smoothly to $[0,2]$ without changing it on
$[0,z]$, by multiplying by a smooth cutoff
supported below some $z'<2$, equal to one
through $z$. The $C^3$ and parameter variation
bounds still hold and the tests are uniformly
bounded. This extension is used only through
the step of first passing $z$.

For convergence construct instead $f_q$ with
$f_q(0)=0$, using constants $1<z_0<z_1<2$
and smooth nonincreasing $\chi$ equal to one
through $z_0$ and zero from $z_1$ on. Take
$$
 f'_q(x)=\chi(x)e^{-x}h'_q(x)+(1-\chi(x))b_0                    \tag{694}
$$
with $b_0>0$ smaller than the uniform lower
bound on $e^{-x}h'_q(x)$ on $[z_0,z_1]$.
It is enough to define the first term where
$\chi$ has support. The same uniform, $C^3$
and variation bounds follow from (692)
and its proof, integrating in $x$. The
uniform limit $f_0$ is strictly increasing.
With $q$ sufficiently small there is a
continuous $w\ge0$ vanishing only at zero
for which
$$
                   \mathcal A_q f_q(x)\le q^p-w(x).             \tag{695}
$$
Indeed on the first derivative component
the expression before the cutoff is
$e^{-x}(q^p-a h'_q)$. On the second component
the drift of $b_0 x$ is uniformly strictly
negative on $[z_0,2]$ for small $q$, by
$d\ge2$ and $z_0>1$. The additional term
$a\chi'(e^{-x}h'_q-b_0)$ is nonpositive.
Up to $z_1$, $a h'_q\ge c x(x+q)^p\ge c x^{1+p}$
by (692). These estimates permit $w$ to
be a sufficiently small positive multiple
of $x^{1+p}$ on the whole interval.
For either test $g_q=h_q$ extended or $f_q$,
$$
     |(\mathcal A_{q'}-\mathcal A_q)g_q|
       \le C q^{\min(p,1)}\quad(0\le q'\le q)
                                                                  \tag{696}
$$
by bounding $C q(|g'_q|+x|g''_q|)$ with
(692)–(694).

## Passing back to the actual appointments

Use the tests with $Q_t=\max(q_t,t^{-1/12})$
from some fixed late date. This sequence
decreases to zero. The sums with $Q_t^p$
and $q_t^p$ differ by at most
$\sum t^{-1-p/12}$ when weighted by $1/t$.
The difference between testing the true
transition at $q_t$ and using the drift
$\mathcal A_{Q_t}g_{Q_t}/[(d-1)t]$ is
summable. Indeed in (687) the remainder
can be bounded by a constant times
$t^{-3/2}\|g_{Q_t}\|_{C^3}$ from Taylor's
inequality and the moment bounds (445).
This is $O(t^{-5/4})$. The extra error
from using $Q_t$ in the operator is zero
unless $Q_t=t^{-1/12}$ and is summable
by (696). Changing the test itself after
each step costs at most
$\|g_{Q_{t+1}}-g_{Q_t}\|_\infty$ in value,
a summable sequence by monotonicity of
$Q_t$ and (692).

If the series diverges, stop the first test
at any fixed $z<2$ as in 1021. Its bounded
values and (690) give finite expectation
for the stopped series, since the three
errors just bounded remain summable after
stopping. Thus $\limsup X_t=2$ almost surely.
If the series converges, use (695) with
the same error bounds. Adding a deterministic
tail of the positive terms gives a nonnegative
supermartingale, so $f_{Q_t}(X_t)$ converges
almost surely. Also $\sum_t w(X_t)/t$ has
finite expectation. Uniform convergence to
the strictly increasing $f_0$ gives convergence
of $X_t$, and the only possible limit is
zero. This proves (689).

Finally, increments of (694) evaluated at
successive disagreements with the **same**
$Q_t$ are uniformly $O(t^{-1/2})$ even
for $d=2$. As a function of $\sqrt x$
its derivative is bounded by (692) and
$p\ge1/2$. And $\sqrt{X_t}$ is chord
distance divided by $\sqrt2$, with uniform
step bound by (169). Thus the centered
sum divided by $\log n$ tends to zero as
in (446). In (695) the positive term totals
$o(\log n)$ with weights $1/t$ because
$Q_t\to0$. Therefore
$\sum_{t\le n}w(X_t)/t=o(\log n)$ almost
surely. This proves logarithmic occupation
and $\liminf X_t=0$ also on divergence.
Together with vanishing steps these establish
the remaining claims.

The threshold requires the common schedule
of negotiated rotation sizes. It does not
follow from a declining probability of
conflict alone. Its proof uses the rate of
the steps and the geometry of real public
disagreements, with the independent decisions
and specific allocation incentives of 941.

## Neighboring mathematics

[Cranston, Gess and Scheutzow (L202)](https://arxiv.org/pdf/1510.09096#page=8)
use the distance of two trajectories, scale and
speed measure in §2.2, Lemma 2.8. For their
[isotropic Brownian sphere flows, §3.1](https://arxiv.org/pdf/1510.09096#page=10)
Theorem 3.1 gives weak synchronization for
nonpositive top Lyapunov exponent. See their
Corollary 2.6 and Remark 2.7 for the role
of convergence in probability, and the
dimension restriction at the start of §3.1.
The comparison motivates keeping a distinction
between convergence in probability and the
pathwise requirement here. Our two trajectories
can have different customers, have varying
step sizes, and are obtained from the same
discrete preference negotiations as 836.
Their distance is not assumed to be a scalar
diffusion. In particular (690)'s integration
is conventional. We use a changing sequence
of tests on the actual steps, including the
circle and disagreement from increasingly
rare private customers. No attraction property
for an entire random dynamical system or
transfer of the Brownian-flow theorem is
claimed.
