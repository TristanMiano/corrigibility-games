# New designs and inherited changes together

Suppose an owner can originate from archived
instructions, from the standard a parent actually
chose, or from **outside** the inheritance system.
Combine [654](654-when-new-owners-inherit-what-was-chosen.md)
and [656](656-what-rare-innovation-can-sustain.md).
With probability $m\in(0,1)$ use a fresh pair from
$\rho$. Otherwise use (133), keeping a fixed
$0<\tau\le1$ for transfer of acquired goals.
No assumption is made that the decision to
change is independent of the contributions to
either of the two supplies. Keep the lower
density assumption on $\rho$.

Here we construct stationary populations and
bound their transient careers. A separate
argument below the stationarity level will be
needed. A source of new owners can be shut
out of a stationary population and still
produce important episodes on changing paths.

## A one-dimensional consistency test

For a trial price $x>0$ combine realized records
by

$$
 r(v)=X_v+xY_v/\omega,\qquad
 k(v)=\tau(X_v^++xY_v^+/\omega),\qquad
 R=\sup_v r(v).
$$

The dependence on $x$ is implicit. Thus $0\le k\le r$.
The two terms of the linear transmission operation
$L_x$ on point masses are

$$
        L_x\delta_v=(r(v)-k(v))\delta_v+k(v)\delta_{T(v)} .
$$

Integrate over types to act on a distribution.
This uses the map $T(v)=C_l$ of 654. On its
image it is the identity. For $0<u<1/R$
the measure

$$
      \mu=m\sum_{n\ge0}u^n L_x^n\rho                             \tag{148}
$$

is finite and solves $\mu=uL_x\mu+m\rho$.
It is the unique finite solution, by contraction
on signed measures since $uR<1$.

Its mass is

$$
       m\int\frac{1}{1-u(r(v)-k(v))}
            \left(1+\frac{u k(v)}{1-u r(T(v))}\right)d\rho(v).
                                                                    \tag{149}
$$

Sum separately over the time to transmission
and all later copying of the target. When
$v=T(v)$ this expression correctly sums to
the mass factor $m/(1-u r(v))$.
The mass is continuous strictly increasing
from $m$ by (148). It tends to infinity at
the upper end. Indeed $R$ is achieved among
the targets by 650. On the strip $0\le w\le.10$
the transfer term $k$ is bounded below by a
positive constant for the given $x$ by 654.
The image under $T$ of this entrant supply
dominates a multiple of length in $l$ along
the chosen targets. Either a maximizing
target supply occurs throughout an interval,
or its shortfall is at most a constant times
the distance in $l$ from an interior maximizer,
as proved for (135). In either case integrating
$1/(1-r(T(v))/R)$ diverges. Apply monotone
convergence in (149).

There is consequently a unique $u(x)$ for
which (148) has mass one. It depends continuously
on $x>0$. The bound $R$ is continuous in $x$
as a supremum with uniformly bounded slopes.
On the interior $uR<1$ the series is locally
uniformly convergent in total variation and
each finite sum is continuous. Now bracket
the normalizing root by two nearby arguments
with values on opposite sides of one. This
also gives continuity of the normalized
measure $\mu_x$.

Compute $x'=(1-\chi)\omega\bar X/(\chi\bar Y)$
at $\mu_x$. This is continuous and lies in a
common compact subinterval of $(0,\infty)$ by
the supply bounds. At some $x$ we have $x=x'$
by the intermediate value theorem. Summing
the equation for $\mu_x$ gives
$u(\bar X+x\bar Y/\omega)=1-m$, hence
$u=(1-m)\chi/\bar X$. The equation is now
exactly the required stationarity condition.

Conversely any stationary law has these
coefficients for its own price. Iterating
from the inflow $m\rho$ gives a lower bound
by each partial sum in (148). Divergence at
$u=1/R$ precludes that value or any larger
one. Thus (149) and the price test describe
**all** stationary laws. They need not provide
a strict ordering of the normalized measures
as the trial price changes. We do not assume
uniqueness.

## Consequences for the kinds of owner that enter

At each such population $(1-m)\sup g_\mu<1$
by $uR<1$. The proof of (146)–(147) therefore
carries over unchanged. At small $m$ the
limiting mean behavior is exactly as in 652–653,
and the fraction of owners choosing early
preparation is again of order $m$.

There is an additional restriction. Let
$B=\{v:T(v)\ne v\}$. By (149) the stationary
law restricted to $B$ has density
$m/[1-u(r-k)]$ relative to $\rho$ there.
Since $u k=(1-m)\tau h_\mu$ and $1-u r>0$,
(134) gives

$$
              \int_B A_v\,d\mu(v)
                 \le \frac{m}{(1-m)\tau c_0}.                  \tag{150}
$$

Here $A_v$ is the probability of ever changing.
In particular in the mixed regime $d=.42$
the fraction of owners born outside the
target set who will ever adopt is small when
entry is rare compared with transmission.
Thus as $m\downarrow0$ at fixed $\tau>0$,
the limiting fraction of careers with a change
is $(Q/.60)(15/16)$ as in 654. This statement
applies to every selection of stationary laws.
It would fail as an inference from the mean rate
$Q$ alone, as (132) shows.

The restriction concerns the probability of
**altering the inherited pair** while alive.
Holders repeatedly willing to assume new clients
can survive this test. They change genuine
rankings while leaving their future decision
standard numerically intact.
