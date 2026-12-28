# Do many bargainers still want to join?

A difficulty with many participants in
[984](984-many-owners-preparing-for-the-same-negotiation.md) is that the mean adjustment
each can extract from the others is small. Formation
must be judged **before** the strategic preparations
as well as after the owners have weakened their
operative weights. Assume attainment as in 984.
We show that even before the option to buy protection,
every nonzero opening profile strictly supports
forming the common route against complete separation,
given compensating payments and sufficiently small
setup expense. This is a claim about joint value
with a particular feasible separation fallback.

## A uniform matrix comparison

Relative to fleeing the joint opportunity before
the personal preparations, the owners' combined
gain at prices excluding the initial setup is

$$
               \tfrac12 T_n\{Q(p)-m\|P-w\|^2\}.                \tag{588}
$$

On separate routes their desired weights at the
opening are retained until the first buyer as in
944. Apply (585) with those weights and subtract
(587). Put $\bar\gamma=\sum_i\gamma_i/m$.
The greatest possible ratio of the subtracted term
to $Q$ is exactly

$$
      \Lambda=
       \frac{m^2(1-\bar\gamma)^2}{(m-1)^2}
                        +m\sum_i(\gamma_i-\bar\gamma)^2.       \tag{589}
$$

Indeed in each scalar coordinate $Q$ has matrix
$I+(m-2){\bf1}{\bf1}^{\mathsf T}$ with eigenvalues
$(m-1)^2$ on constants and one on the orthogonal
space. Apply Cauchy–Schwarz in this matrix to
$P-w=\sum_i(1-\gamma_i)p_i$ and sum across
coordinates. Equality is possible by taking one
coordinate in the direction of the inverse matrix
times $({1}-\gamma_i)_i$, scaled to fit the
opening bounds. This proves (589).

**For all proposal probabilities, $\Lambda<1$.**
For $m=2$ this is exactly the estimate in (476).
Take $m\ge3$ and write $U=\sum_i1/h_i$,
$c=(m-1)(U-1)/D$. We have

$$
 \begin{aligned}
  \frac1{m^2-1}&\le U-1
      =\sum_i\frac{\theta_i}{m(m-\theta_i)}
      \le\frac1{m(m-1)},\\
  D&=mU-(m-1)^2(U-1)>m-1,\qquad \bar\gamma=U/D,\\
  \frac1{(m+1)D}&\le c\le\frac1{m D},
               \qquad \frac{m(1-\bar\gamma)}{m-1}=1-c.
 \end{aligned}                                                 \tag{590}
$$

The first lower bound follows by convexity of
$1/(m-\theta)$ at equal shares. The identities
follow by expanding (586). For the remaining term
of (589) use the sum of squares around $1/m$ in
place of the minimum about the mean of $1/h_i$:

$$
 \begin{aligned}
 m\sum_i(\gamma_i-\bar\gamma)^2
    &\le\frac{m^3}{D^2}\sum_i
                    \left(\frac1{h_i}-\frac1m\right)^2\\
    &\le\frac{m}{D^2(m-1)^2}
      \ \le\ \frac{m(m+1)c}{D(m-1)^2}<\tfrac32 c .
 \end{aligned}                                                 \tag{591}
$$

Use $\sum\theta_i^2\le1$ and
$m(m+1)/(m-1)^3\le3/2$ for $m\ge3$.
Since $c<1/6$, the deficit
$1-\Lambda>(2-c-3/2)c\ge c/3$.
In fact uniformly over the agenda as $m$ grows
one has $1-\Lambda=2/m^2+O(m^{-3})$:
(590) gives $D=m+O(1)$ and
$c=m^{-2}+O(m^{-3})$, while (591) is
$O(m^{-3})$. A strictly positive margin at each
finite group size can shrink as a fraction of
the potential joint improvement.

## What can be purchased

At a preparatory launch meeting let the owners
have the power to agree on access to the renewal
route for a one-time cost $f$ from their initial
private stocks, with no ability to bind each
other's individual reviews at that meeting. Failure
sends everyone to the separate routes permanently.
Use public initial goals, an actual proposer,
conditional transfers, assent on indifference and
the same attack opportunities. Under this agenda
buying access is strictly worth it below (588)
and strictly rejected above, when suppression is
unavailable. With suppression, replace the loss
$\tfrac m2 T_n\|P-w\|^2$ by its minimum with $k$.
At strict gain all participants can be compensated
above their old goals' refusal values if desired.
The full-extraction proposer leaves the others
indifferent. Suppression only expands the initial
formation region at these particular forecasts.
There are two remaining qualifications.

* Equations (585) and (586) remain conditional on
  service being attainable at every relevant later
  opening. An equal agenda can obstruct that, even
  when the same hardware can implement the service
  with unequal probabilities.
* A participant who might leave and still enjoy
  a coalition of the **other** owners may have a
  much better withdrawal position than the one
  used here. That departure need not force everyone
  to operate separately. The group purchase in
  (588) requires a real common connection or a
  corresponding joint consent procedure. It does
  not settle the effect of formation of subgroups.
