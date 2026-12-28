# When an actual ranking reverses

A switch of the leading buyer in
[999](999-counting-which-of-the-old-interests-leads.md)
might leave a given ranking unchanged. Conversely a near
cancellation, well before or after a switch, might cause
repeated flips. Here we count **actual** sign reversals.
We also distinguish a reversal across operating dates
from a reversal at the instant of negotiated amendment.

Keep (618) and all the assumptions of 996. Compare two
common streams with bounded public differences $d_k$
at delays $k\ge0$, not all zero, and fixed discounted
private difference $b$. Use streams in the common domain,
for example small reallocations of contested production
at any fixed finite list of delays. Put
$$
              H(r)=\sum_{k\ge0}(\delta r)^k d_k .
$$
This is analytic on a neighborhood of $[0,\rho]$ by
boundedness. The comparison **after** date $s$'s sale
has sign given by
$$
    D_s=b+w\cdot H(1)
         +\sum_{i=0}^s r_i^{s-i} u_i\cdot H(r_i).
                                                                  \tag{635}
$$
The comparison **just before** that sale omits $i=s$.
For any one fixed contrast, almost surely,

* The two signs agree for every sufficiently late $s$.
* The number $J(t)$ of changes between successive
  post-sale signs through date $t$ satisfies
  $$
          \frac{J(t)}{\log t}\ \longrightarrow\
                   \frac{\alpha}{2(2\alpha+1)}.                 \tag{636}
  $$

Both conclusions hold even when $H(\rho)=0$, so that
the limiting profiles in (626) tie these alternatives.
The claims hold jointly for a countable prior list.
They concern the **same relative delays** on each
operating date. Earlier restriction within a single
criterion leaves preferences over the same absolutely
dated future goods intact. A different pair of dates'
outputs is compared when the delay window rolls.

## The instant of change

Some component of $H$ is not identically zero by
uniqueness of power series. Near $\rho$ we can factor
$H(r)=(\rho-r)^m \bar H(r)$ for a finite integer
$m\ge0$ and a vector function with nonzero value at
$\rho$. Thus $\|H(r)\|\ge c X^m$ for $X=\log(\rho/r)$
small. Almost surely no customer through $2t$, for
large dyadic $t$, has $X_i<t^{-B}$, by summing
$(2t+1)F(t^{-B})$ over dyadic $t$ for $B>1/\alpha$.
Together with (625) this gives a power lower bound
on $\|H(r_i)\|$ for all candidate leaders.

Conditional on rates, the largest current coefficient
among earlier customers is at least $\exp(\gamma s/2)$
eventually, with rate tending to $\rho$ by (386)
or (625). Its projection on the contrast has the
distribution of that coefficient times $\|H(r_i)\|$
times a uniform spherical coordinate, independently
of all other directions. The probability of a
coordinate lying in any interval of length $\epsilon$
is $O_d(\sqrt\epsilon)$ for $d\ge2$. Indeed the density
is proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$
by slicing the sphere, with at worst an integrable
inverse square root at either endpoint. Hence conditional
on almost every rate path the probability the pre-sale
difference has absolute value at most $\sup\|H\|$ on
$[0,\rho]$ is exponentially small, accounting also
for the polynomial lower bound. Summability proves
the first conclusion. Each amendment is still genuine,
as there is a reversal over some pair of common
alternatives chosen **for that amendment**. The proof
also shows ties in (635) are eventually absent.

## Controlling the transition periods

Use real time temporarily for the competing powers.
On dyadic blocks $[t,2t]$, for any fixed large $A$,
almost surely eventually all of the following hold.

1. At each instant at most two available log coefficients
   are within $A\log t$ of the greatest. The proof of
   998 works with any fixed multiple in place of five.
   All such points belong to (625) with $R=\log_2 t$.
2. The log maxima at the two endpoints have gaps larger
   than $A\log t$ from all rivals. No two distinct
   indices in the candidate rectangle differ by
   $\le(\log t)^2$. For the endpoints use the index
   anti-concentration estimate in 998 for pairs.
   For the separation use uniform sampling without
   replacement from an interval of length of order
   $R n$. Both failure bounds after a polynomial
   in $\log t$ number of tests are summable over
   doubling blocks.
3. Every listed projection $a_i=u_i\cdot H(r_i)$
   satisfies $t^{-D}\le |a_i|\le C$ for a fixed
   $D>0$ independent of $A$. Combine the preceding
   bound on $X_i$ with the spherical coordinate
   estimate for $|a_i|/\|H(r_i)\|<t^{-1}$ and the
   polynomial bound on list length. We may use
   $D>Bm+1$.

Take $A>2D+12$. Except where the second log coefficient
is within $A\log t$ of the largest, the projected sign
is that of the leader because all other terms together
are at most $C(2t+1)t^{-A}$ times the leading
unprojected magnitude, plus the bounded fixed term.
Each exceptional connected interval has a single
unordered pair of close leaders by continuity and
the no-triples result. Late arrivals of coefficient
one cannot enter this pair at entry. Endpoint gaps
put each such interval strictly inside the block.
Within it the log ratio of the pair is affine and
the absolute difference goes from $A\log t$ back
to $A\log t$, passing through zero once. Indeed
their slopes differ by at least $c(\log t)^2/t$.
At closeness, use the representation
$L_i(s)=sX_i+i(\gamma-X_i)$ in (619) and
$$
 |(s-i)(X_i-X_l)+(i-l)(\gamma-X_l)|\le A\log t .
$$
The separated indices and $\gamma-X_l\ge\gamma/2$
give the bound. The slopes also differ by at most
$O(R/a)$ by (625), tending to zero. Thus every
such interval contains a raw leadership switch,
including at the resolution of integer dates.

If the pair's projections have like signs, the
sum retains that sign throughout. For opposite
signs the two projected magnitudes cross once,
at log ratio of raw magnitudes of absolute value
at most $(D+1)\log t$. This point is far more
than two time units from the ends by the slope
upper bound. Outside distance $1/3$ of this
point the two projected magnitudes differ by
at least $c t^{-1}$ times the larger projected
one, by the slope lower bound and
$1-e^{-x}\ge\min(x,1)/2$ for $x\ge0$.
That larger one is at least $t^{-D}$ times
the largest raw magnitude. All third and lower
terms are negligible by the same bound with $A$
as above. There is at most one integer within
distance $1/3$ of the projected crossing. Whatever
its sign, there is exactly one flip. This reasoning
also gives the endpoint signs on both sides
inside each transition interval even if the gap
between consecutive intervals is very short.

Finally, after a finite initial history successive
distinct upper-envelope leaders are never repeated,
as in 997. Conditional on all rates their projected
signs are independent fair signs by symmetry,
since the late candidates have nonzero $\|H\|$.
The fraction of adjacent changes tends to one
half by the strong law applied to even and odd
pairs separately. The eventual exact count on
each doubling block, or the same argument up to
a possible single unfinished switch in a prefix,
combined with (627), proves (636).

This is a case where successive new claims over the
same goods are all bought, every fixed test of
immediate ranking change eventually misses them,
and successive dated versions of the same test
reverse direction indefinitely. Dropping the distinction
between a new preference and dating of an old one
would misattribute those observed flips.
