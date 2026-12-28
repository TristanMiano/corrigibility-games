# Early production after voluntary dilution

A sequence of suppliers can choose to invest
so little that old concerns retain a permanent
place in the goal. Can their investments be
large enough to drive the **share** of every
old concern to zero and still sustain growth
of its actual material production?

Use the strategies, scaling and independent
public draws of [826](826-the-trajectory-when-suppliers-choose-the-size.md). For a fixed early
color $i$ with positive share write $m_{it}$
for actual material, $x_{it}=m_{it}^{1/r}$
for its effective service. From any date $j$
after entry, with initial material fraction $p>0$
just before that date,

$$
     m_{it}=(u^{\gamma r}+y_t^r)\ p
                    \prod_{k=j}^t(1-s_k),\qquad u=t+t_0.        \tag{437}
$$

Withholding has $y=s=0$ in these equilibria.
Take any fixed deterministic proportional
forecast. This formula uses actual allocations
on the line. It carries no claim that service
can be stored for a future buyer. If weights
converge with positive old shares, material
clearly grows proportionally to $u^{\gamma r}$.
We resolve the remaining cases.

## Supplier outside use strictly below the threshold

Write $0<H<\Lambda=T^{(r-1)/r}$ and put

$$
 c_C=(H\bar y/T)^r,\quad c_S=(\Lambda\bar y/T)^r,\qquad
 c=(1-\sigma)c_C+\sigma c_S
$$

using (115). For $\gamma r<1$,
$\log m_{it}\sim-c u^{1-\gamma r}/(1-\gamma r)$
almost surely. Thus even absolute production
vanishes. For $\gamma r=1$ there is a
positive finite random variable $D$ with

$$
                     m_{it}\sim D u^{1-c}\quad\text{a.s.}        \tag{438}
$$

In particular absolute production tends
to zero, a finite positive limit or infinity
according as $c>1$, $c=1$ or $c<1$.
For fixed initial $p$ convergence after
division by $u^{1-c}$ holds in every finite
positive moment as well.

**Proof.** Let $a=\gamma r$. The discounted
independent and full production bounds in
826 differ by $O(u^{-a})$ after division by
$k_t$, by the mean value bound on
$(1+(Y/k_t)^r)^{1/r}$ and the geometrically
weighted growth bound. Thus $Z_t-T$ is
$O(u^{-\min(1,a)})$. The smooth expansion
before (119) gives this same order for
$S_t'(y)-\Lambda$, uniformly in $0\le y\le Y$.
Inverting (101) at positive $\bar y$, using
the cap if it binds, gives the same order
for $y_t-\bar y$. Hence at either proposal
role $J_t$,

$$
      s_t=c_{J_t} u^{-a} + O(u^{-a-\min(1,a)}).
$$

The average of $c_{J_t}$ tends almost
surely to $c$ by the strong law. For $a<1$
the weighted sum with weights $u^{-a}$ is
asymptotic to $c$ times their sum. Indeed
apply summation by parts to centered partial
sums $o(t)$, bounding the tail by arbitrary
$\epsilon$ times the corresponding expression
for partial sums $t$. The quadratic errors in
summing logs are lower order. This proves
the first assertion by (437).

At $a=1$ the log errors are absolutely
summable, uniformly bounded by a constant
times $\sum u^{-2}$ on the tail. And
$\sum (c_{J_t}-c)/u$ converges almost
surely by the square summable variances of
the independent terms. For each fixed real
$q$ the exponential moment of parameter $q$
of this centered partial sum is bounded
uniformly in horizon, by multiplying factors
$1+O_q(u^{-2})$ using independence and
boundedness. The harmonic sum differs from
$\log u$ by a term tending to a finite
constant. This proves (438) and gives uniform
bounds on all powers of the scaled output,
hence convergence of moments by uniform
integrability. The finitely many early choices
give only bounded factors with positive minima.
Each regime in (438) is possible by choosing
$Y=\bar y$ and making $\kappa$ sufficiently
small that the cap binds in (115). The
coefficient $c$ then scales as $Y^r$.

## At the critical outside use

Take $H=\Lambda$ and the harmonic case
$\beta_*=1$ of (117). Thus $a=\gamma r<1$,
$\alpha=1/r-\gamma>0$ and
$b=\alpha(\nu-1)\ge1$. Write $m$ for the
positive effort coefficient from (119).
Then with $c=m^r/T$,

$$
    0<c\le \frac{2r}{r+1}\gamma<\gamma r,\qquad
            m_{it}\sim D u^{\gamma r-c}.                        \tag{439}
$$

This time the result holds on **every**
role path. The share tends to zero but
actual production grows without bound,
even with the largest possible cumulative
concession at that threshold. Both assertions
hold for every early interest once acquired.

For the proof, (118)'s estimate and the
expansion for $I_t$ give
$E_t=\gamma\delta T^2/u+O(u^{-1-a})$.
Put $z_t=y_t u^\alpha$. These numbers are
bounded away from zero and infinity by
(119). Using its preceding expansion with
the error retained, and $d_t=z_t^r/u$,
gives

$$
 \frac{\kappa\nu}{\sigma}z_t^{\nu-1}u^{1-b}
  +\frac{\Lambda(r^2-1)\delta}{2r^2}z_t^r
   =\frac{\Lambda(r-1)\gamma\delta T}{r}+O(u^{-a}).
$$

Drop the first term when $b>1$, absorbing
it into an error $O(u^{-\epsilon})$ for
$\epsilon=\min(a,b-1)$. Otherwise keep
both terms and take $\epsilon=a$. The
remaining left side has derivative bounded
away from zero on the relevant interval,
so $z_t=m+O(u^{-\epsilon})$. Dropping
the nonnegative development term in the
limiting equation bounds $m^r$ above by
$2r\gamma T/(r+1)$, with equality when
$b>1$. By (97) and the expansion for
$S_t/y_t$, at either role
$s_t=c/u+O(u^{-1-\epsilon})$. The log
errors are uniformly summable. Apply (437)
as for (438).

For example, $r=2,\gamma=1/4,\nu=6$
gives $b=5/4$, $c=1/3$ at the critical
private productivity, for every positive
investment cost coefficient and every
interior proposal probability. Material
grows like $D u^{1/6}$. At **any** fixed
strictly lower positive outside productivity,
the supplier undertakes much larger late
projects and earlier output ultimately
vanishes. Greater progress toward the current
holder's goals can reduce the realized
service of earlier ones. This is about late
flow. For original welfare one must discount
all dates and include the changed receipts
on the way, as in (82).

The pointwise gain comparison here can
also be made at the level of equilibria.
At fixed $L$ lowering $H$ weakly raises
the chosen $y$ by (101). At the former
positive optimum this strictly raises $C$
through cost alone, and any further increase
in $y$ improves $C$ by (102) under the lower
cost. Thus (103) strictly increases there.
Starting from a critical forecast, iterate
the lower-cost service operator upward,
bounded by the full production forecast.
This constructs a lower-cost equilibrium
strictly preferred in expected service at
each date **given the priority entering
that date**. The comparison of (439) with
the vanishing flow still holds.
