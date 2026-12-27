# The spread or loss of a willing lineage

In [690](690-when-each-cohort-sets-its-own-prices.md)
the direct parental interest gives
each cohort its own consistent prices.
The low initial charges of one lineage
can grow into a population of **more**
resistant operators as it spreads.
We prove the global result for (219)
and every initial mix.

## A monotone update despite changes in behavior

Let $r'$ be the next cohort share of the
zero raw charge lineage. Use archived
transmission as before. Then (121) gives

$$
        r'=\chi\left(1-\frac{(1-r)O}{X}\right)
               +(1-\chi)\frac{r(1-\omega N)}
                                     {1-r+r(1-\omega N)} .       \tag{224}
$$

The second source contributes a strictly
increasing fraction as $r$ rises because
the low lineage's own $N$ is nonincreasing,
including in the mixed range at $m=d$.
The first contribution also increases
strictly if $X$ is nondecreasing. This
follows already from (222) for $m\le.40$
and from (223) and constant $r\zeta$
at $m=d$.

In the remaining region set $v=r q(m)$,
the population rate of actual changes.
Then

$$
    X=O+vL(m),\quad Y=1-\omega v,\quad
    m=\frac{\tau(1-\chi)\omega}{1-\omega v}
                  \frac{X}{X+\tau\chi}.
$$

The right side after substitution of
$X$ increases with $v$ at fixed $m$
and decreases with $m$ at fixed $v$.
Therefore $v$ increases strictly with
$m$, hence also with $r$ in this region.
This alone would not imply increasing
$X$, since $L$ falls.
If $dX/dv\le0$ at some interior value,
the equation for $m$ gives $dm/dv\le
m\omega/(1-\omega v)$. Differentiability
follows by implicit differentiation since
the price equation has derivative at
least one after bringing the right side
to the left. Use
$L(m)=.14+.86m-a(d)/q(m)$,
$.3285<q(m)\le.60$,
$|q'(m)|\le14.23$,
$a(d)<.02669$ to obtain $|L'(m)|<2.7$.
But then

$$
       \frac{dX}{dv}\ge
        L(m)-2.7m\frac{\omega v}{1-\omega v}
          \ge L(m)\left(1-2.7\,\frac{.24}{.76}\right)>0 .
$$

Thus $X$ increases here as well. By
continuity across the boundaries (224)
is strictly increasing, fixing zero
and one. In particular repeated updates
from an interior share cannot jump over
an interior fixed point.

## The direction of motion

At an interior share, compare

$$
          \frac{P-a(d)}{N}\quad\text{with}\quad
          x=m(1+X/(\tau\chi)),                                 \tag{225}
$$

using $N>0$ for the low lineage. The
first exceeds the second exactly when
$r'>r$. This is (122) with the current
prices and the comparison to the
other lineage.

For $m\le.40$, the low lineage always
grows. To check the margins,
$X\le.5404$ and $\tau\chi\ge15$ when
this region is reached (the $.205$ row
starts above $.40$).
From (222), $P\ge.2904-(.10/.64)(.1504)
=.2669$ and $N\le.64$.
For $m\le.36$ the left side exceeds $.375$
and the right is below $.374$.
For $.36<m\le.40$ we have $T>.30$ by
(221). Thus $P\ge.2904-(.10/.64)
(.2904-B(.30))$ and
$N\le.60+(.10/.64)(.10)$.
The left side now exceeds $.425$ and
the right is below $.415$.
In particular a positive growth rate for
the low lineage here does not require it
to start with the most productive choice.
Its first job may be agreed more readily
than its best continuation would allow.
For $.40<m<d$ the first term of (225)
is $L(m)$, strictly decreasing in the
share. The right side increases strictly.
If they coincide, these two operating
types achieve the best *possible*
score at that price, hence the composition
must agree with 689. For $m=d$ the first
term is $d$ while $x>d$, giving strict
decline. The terms agree with the formulas
on the previous interval at each boundary.

Consequently the following limits hold
from **all** $0<r<1$.

* At $(.205,500)$, $M_0\in(.4179,.4180)$
  even in the limit of zero low share.
  There $L(M_0)<.425$ while $x>.429$.
  The share falls to zero.
* At $(.300,500)$ it tends to the
  unique interior share in 689,
  between $.784$ and $.786$. That
  share has $m>.40$ so its changing
  endpoint is precisely this low raw
  type.
* At $(.320,1000)$ it rises to one.
  It rises initially since $M_0<.40$,
  and there can be no interior fixed
  point by (225) and 689.

These conclusions use continuity of the
update, the direction of its strict
inequalities and the absence of overshooting.
The individual retirement hazard remains
positive. Growth measures the representation
of a **birth** preference in successive
cohorts. The operator actually speaking
for the plant may have voluntarily changed
that preference, and the agent who accepted
that change already placed value on its
own descendants in doing so.
