# Partial overlap in the partners who profit

The authorities of [941](941-will-two-changing-agents-agree.md) can
end up with virtually the same priorities.
Does this require exactly the same buyers?
A small fraction of customers with local
interests gives a different answer even if
the customers are relatively weak and the
founders both choose strong safeguards.

## Linked interests

Keep the common customer with separate
offices. Let its two unit vectors $u,v$,
one per division system, have uniform
marginals and cross moment
$\mathbb E[u v^{\mathsf T}]=\rho I/d$.
Draw the pair independently across dates.
For instance with probability $\rho\ge0$
the same buyers cover both districts
with identical ends, otherwise independent
local buyers come. Negative $\rho$ can arise
with opposing buyers or a customer that
wants complementary specialization across
the districts. The new customer's joint
objective in the single-buyer version
adds its two separate service evaluations,
with the issue coefficients now allowed
to differ. Each office faces exactly (161)
or the corresponding protected terms (164)
in its own value. There is no new incentive
to alter the proposals on either line.
Both marginal arrival laws and all the
one-line equilibrium conclusions are
unchanged. Only the pairing differs.

Use the founders' optimal limits. Then for
$-1<\rho<1$, writing $C_t=p_t\cdot q_t$,
almost surely for every continuous test $f$,

$$
  \frac1{\log n}\sum_{t=1}^n \frac{f(C_t)}t
       \longrightarrow
       \mathbb E f\left(\frac{Z+\rho}{1+\rho Z}\right),
       \qquad Z\text{ with density (123)}.                      \tag{444}
$$

In particular both near agreement and near
opposition recur indefinitely, each with
positive logarithmic frequency. This holds
even if both began with the same preferences.
At $\rho=1$ the demands coincide almost
surely and 942 gives agreement instead.
At $\rho=-1$ apply 942 to $p_t,-q_t$ using
$u,-v$ to get limiting opposition. For a
fixed threshold $c\in(-1,1)$ the frequency
above it is the probability that
$Z>(c-\rho)/(1-\rho c)$. Thus changing the
degree of overlap continuously pushes
the logarithmic distribution toward
agreement or opposition. For every interior
degree the two paths still fail to settle
their differences.

## Pair motion under the negotiated steps

Write $c=p\cdot q$, $P=I-pp^{\mathsf T}$,
$Q=I-qq^{\mathsf T}$. At small step $r=1/F_t$
the increments of $p,q$ are
$rPu+O(r^2)$ and $rQv+O(r^2)$.
Their mean vectors are
$-(d-1)r^2/(2d)$ times their respective
directions, up to $O(r^3)$ by (169).
Thus for $\Delta C$ at that step,

$$
  \begin{aligned}
   \mathbb E[\Delta C\mid p,q]
     &=r^2 b(c)/d+O(r^3),\\
   \mathbb E[(\Delta C)^2\mid p,q]
     &=2r^2 a(c)/d+O(r^3),\\
   b(c)&=\rho(d-2+c^2)-(d-1)c,\\
   a(c)&=(1-c^2)(1-\rho c).
  \end{aligned}                                                 \tag{445}
$$

The product term in the mean uses
$\mathbb E[(Pu)\cdot(Qv)]=
\rho\,\mathrm{tr}(PQ)/d$
and $\mathrm{tr}(PQ)=d-2+c^2$.
The linear part for the variance is
$r[(q-cp)\cdot u+(p-cq)\cdot v]$,
and the two coefficient vectors have
squared norm $1-c^2$ and inner product
$-c(1-c^2)$. This gives (445) uniformly,
even near the endpoints.

For any fixed $C^3$ function $g$ on the
closed interval, (169) and Taylor expansion
now give conditional mean increment of
$g(C_t)$ equal to

$$
      \frac{1}{(d-1)t}\mathcal L g(C_t)+O_g(t^{-3/2}),
              \qquad \mathcal L g=a g''+b g'.                  \tag{446}
$$

The actual increment is bounded by
$O_g(t^{-1/2})$. Telescope, subtracting
the conditional means. As in 838 the
centered sum divided by $\log n$ tends
to zero almost surely. For instance divide
the centered increments at $t\ge2$ by
$\log(t+1)$ and use square summability
of their variances and summation by parts.
The left side of (444) with $f=\mathcal L g$
therefore tends to zero.

## Identification including possible boundary mass

The probability density $\pi$ of
$(Z+\rho)/(1+\rho Z)$ on $(-1,1)$ is
proportional to

$$
          \pi(c)\ \propto\
           (1-c^2)^{(d-3)/2}(1-\rho c)^{-(d-1)}.               \tag{447}
$$

Indeed $z=(c-\rho)/(1-\rho c)$ has
$dz/dc=(1-\rho^2)/(1-\rho c)^2$ and
$1-z^2=(1-\rho^2)(1-c^2)/(1-\rho c)^2$.
Its logarithmic density derivative satisfies
$(a\pi)'=b\pi$, by substitution using
$\pi'/\pi=-(d-3)c/(1-c^2)+
(d-1)\rho/(1-\rho c)$.

Take any polynomial $f$ and put
$h=f-\int f\pi$. A solution of $\mathcal L g=h$
is obtained by integrating

$$
                g'(c)=\frac{\int_{-1}^c h(x)\pi(x)\,dx}
                                  {a(c)\pi(c)} .                \tag{448}
$$

In fact $(a\pi g')'=h\pi$. At the lower
endpoint, write $s=1+c$ and
$\lambda=(d-3)/2>-1$. The numerator has
the form $s^{\lambda+1}\int_0^1
 y^\lambda H(sy)\,dy$ for a smooth $H$
there. The denominator is $s^{\lambda+1}$
times a strictly positive smooth function.
The quotient extends smoothly, by
differentiation under the finite weighted
integral. At the upper endpoint use
$-\int_c^1 h\pi$ in the numerator and
repeat. Thus $g$ is admissible on the
closed interval and the differential
identity extends to both endpoints.
In particular the indicator of a possible
limiting atom at exact agreement need not
be tested separately. Applying (446) to
these $g$ proves (444) for polynomials,
first simultaneously for the countable
monomials, then for all continuous tests
by uniform approximation. The threshold
formulas follow by continuity of the
limiting distribution.

A further consequence is that **ordinary**
fractions cannot have a limiting empirical
probability measure almost surely in the
interior case. We prove this separately
because sampling equal numbers of trades
and sampling equal multiples of age have
different interpretations.

## Repeated stretches of disagreement

In fact the ordinary average of $C_t$
alone has no limit almost surely.
Choose $-1<c_1<c_2<c_3<c_4<1$.
By (444) there are arbitrarily late
openings with $C_t>c_4$ and also with
$C_t<c_1$. At a large opening $n$ consider
the next $\lfloor\epsilon n\rfloor$ steps
for a fixed small $\epsilon>0$. Conditional
on the history, the total absolute predictable
drift throughout is at most $K\epsilon$,
and the martingale differences have total
conditional second moment at most
$K\epsilon$ by (445), with $K$ independent
of the opening. Let $l$ be half the smaller
of $c_2-c_1,c_4-c_3$. Choose $\epsilon$
so small the drift bound is below $l$ and
the probability of a martingale excursion
above $l$ in absolute value is below $1/2$
by the maximal second moment inequality.

Use the first high opening beyond a fixed
large date, and thereafter the first high
opening beyond each previous window.
All are finite almost surely. The bound
applies by conditioning on the actual
opening time. The probability of failing
to stay above $c_3$ on each of $k$ successive
such windows is at most $2^{-k}$ by
successive conditioning. Hence infinitely
many windows have mean above $c_3$.
The corresponding low openings give
infinitely many means below $c_2$.
An ordinary convergent average would
force every such window mean to have the
same limit by subtraction of the two
endpoint sums. This proves the assertion.
The logarithmic proportions in (444)
thus describe a continuing path with
large persistent differences in experience
between intervals, even for high $\rho$.

## Checks and two endpoints of the comparison

In (446) the additional error replacing $r_t^2/d$
by $1/((d-1)t)$ is $O(\log(t+2)/t^2)$ by (169),
so it fits the stated bound. Expanding $a'$ and
$a\pi'/\pi$ separately gives
$-2c+3\rho c^2-\rho$ and
$-(d-3)c(1-\rho c)+(d-1)\rho(1-c^2)$,
which sum to $b$. For $d=2$ the boundary exponent
in (448) is $-1/2$ and the integral after dividing
out $s^{1/2}$ still has bounded derivatives of every
fixed order. Thus the proof covers the circle,
including starting at coincident or antipodal points.
For $\rho=1$ this boundary regularity argument
at $c=1$ is no longer valid. In particular inserting
$\rho=1$ in (447) as though the density could be
normalized would miss concentration on exact
agreement in the limit.
