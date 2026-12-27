# Continual entry of new preferences

How dependent is the population result on initial
availability? Consider a continuing source of
new goal designs. At each vacancy, with probability
$m\in(0,1)$ the new owner draws a fresh birth pair
from a fixed distribution $\rho$ independently of
all the parental records. Otherwise use the archived
birth rule of [650](650-selection-with-the-same-editing-equipment.md).
This could represent outside fabrication from a library.
It is an assumption about where the next operator
comes from. Nobody is paid to favor modifications,
and individual willingness is still chosen within
the career.

## A condition on nearly optimal types

Use finitely many positive, bounded supplies
$z_i(v)$, bounded away from zero, and fixed vacancy
shares $s_i>0$ summing to one. With
$Z_i(\nu)=\int z_i\,d\nu$ the process is

$$
   \nu'=(1-m)g_\nu\nu+m\rho,\qquad
   g_\nu(v)=\sum_i s_i z_i(v)/Z_i(\nu).                         \tag{139}
$$

Let $K$ be the closed convex hull of **all**
possible supply vectors, including entrants and
the initial alternatives. For positive $a_i$
with $\max_{z\in K} a\cdot z=1$ assume

$$
                       \int\frac{d\rho(v)}{1-a\cdot z(v)}
                              =+\infty .                       \tag{140}
$$

This concerns proximity in performance. An atom
on the maximizing face suffices. So does a
lower bound $c r$ on the entrant probability
of shortfall below $r$, for all small $r$.
Indeed integrate the tail probability of the
reciprocal from a large constant to infinity.
We verify this condition on the **two-dimensional
continuum of preferences** separately. It could
fail for a thin supply of near optimizers.

**Claim.** Under (140), from every starting
population the entire distribution of types
converges in total variation to the same
probability measure. Its density relative to
$\rho$ is strictly positive and bounded for
each fixed $m$. Concentration on a set of
zero entrant probability is then impossible
in the limit at fixed $m$.

## Derivation of the stationary law

Minimize over $a_i\ge0$ with
$a\cdot z\le1$ on $K$ the function

$$
      -(1-m)\sum_i s_i\log a_i
                   -m\int\log(1-a\cdot z)\,d\rho .              \tag{141}
$$

Use the infinite penalty at zero log argument.
The domain is compact by the supply bounds.
Small positive $a$ has finite value. The integral
term is lower semicontinuous by Fatou since
the negative log integrand is nonnegative.
The first term ensures strict convexity and
positive coordinates of the unique minimizer.

If the upper constraint binds, put $D=1-a\cdot z$
and scale down to $(1-t)a$. A finite value requires
$D>0$ almost surely for entrants. The change in
the integral penalty divided by $t$ is
$-m\int \log(1+t(1-D)/D)\,d\rho/t$.
By monotone convergence as $t\downarrow0$
it goes to $-\infty$ by (140). The first term
has finite derivative, contradicting a minimum.
Thus at the minimizer $D$ is bounded away
from zero on the entire hull.

Set $d\nu_m=m\,d\rho/D$. Differentiation at
this interior point gives
$a_i\int z_i\,d\nu_m=(1-m)s_i$.
Summing and adding $\int D\,d\nu_m=m$
gives total mass one. Consequently

$$
          a_i=(1-m)s_i/Z_i(\nu_m),\qquad
          D=1-(1-m)g_{\nu_m},\qquad
          \nu_m=(1-m)g_{\nu_m}\nu_m+m\rho.                     \tag{142}
$$

This construction says nothing yet about arrival
at the stationary distribution.

## A global bound on the discrepancy

Write $Z^m_i=Z_i(\nu_m)$ and $f_m=m/D$.
After one generation $\nu=f\rho+\nu^\perp$
with $f\ge m$ and $\nu^\perp$ singular relative
to $\rho$. Use the relative entropy
$L(\nu)=\int f_m\log(f_m/f)\,d\rho$.
It is finite, since $f_m$ is bounded above and
below, $f\ge m$ and $\int f\,d\rho\le1$.

On the entrant part of the distribution the
ratio $f'/f$ is

$$
 \sum_i a_i z_i\,Z^m_i/Z_i(\nu)+D f_m/f .
$$

The weights $a_i z_i$ and $D$ sum to one.
Apply log concavity and integrate against $\nu_m$.
This gives

$$
 L(\nu)-L(\nu')
 \ \ge\
 (1-m)\sum_i s_i\log\!\frac{Z^m_i}{Z_i(\nu)}
                  +m\int\log(f_m/f)\,d\rho.                    \tag{143}
$$

To see the sign, put $\ell(u)=u-1-\log u$.
The right hand side is exactly

$$
 (1-m)\sum_i s_i\ell(Z_i(\nu)/Z^m_i)
       +m\int\ell(f/f_m)\,d\rho +\int D\,d\nu^\perp .           \tag{144}
$$

Indeed the linear terms discarded in expanding
the first two expressions sum to
$\int a\cdot z\,d(\nu-\nu_m)+
\int D(f-f_m)\,d\rho=-\int D\,d\nu^\perp$.
In particular a singular initial lineage cannot
escape the test by growing off the entrant support.

There is a useful stronger conclusion. With
$\delta=\min_K(1-a\cdot z)>0$,
$m=D f_m\ge\delta f_m$. Also

$$
       L(\nu)=\int f_m\ell(f/f_m)\,d\rho+\nu^\perp(\text{all}).
$$

Thus (144) is at least $\delta L(\nu)$ and

$$
            L(\nu_n)\le(1-\delta)^{n-1}L(\nu_1),\quad n\ge1.   \tag{145}
$$

This proves uniqueness and convergence in total
variation. For the latter conclusion one can
use $\ell(u)\ge(u-1)^2/[2(u+1)]$ by differentiation,
followed by Cauchy–Schwarz with weight $f+f_m$.
The integral of $|f-f_m|$ is at most $2\sqrt{L}$
and the singular mass is at most $L$.
Both vanish. The result includes every bounded
observable of careers, even where the owner's
opening choice changes discontinuously.

The rate need not be uniform as innovation
becomes rare. If $m$ is very small the
stationary density can be very large at
just a few standards, making $\delta$ small.
The order of limits matters when the initial
support is narrow.
