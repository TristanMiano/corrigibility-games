# What a public forecast removes from the next goal

In [842](842-four-offers-to-reverse-a-terminal-priority.md)
the initial holder assigns high probability
to gains and accepts some histories that
would look bad in hindsight. What changes
when all sides actually know more? The
future customer has a different withdrawal
position. The controller may now want to
change its utility **before** any particular
offer, even at an opening at which it expects
a negotiated change afterward.

## Distinguish two opportunities to write a criterion

Use the private work opportunity in 842
with $d$ signed adjustments, work cost
$\|x\|^2/2$ in private goods, no tool
needed, finite horizon and the same
orders, transfers and physical alternatives.
Use divisible quantities for general
calculations. The one-dimensional sign
examples remain on grids. The finite public
tree of customer directions $u$ may have
arbitrary conditional probabilities and
bounded vectors, say $\|u\|\le1$. Let
$\mathcal H_t$ be all public signals through
the opening forecast, and $m_t=\mathbb E
[u_t\mid\mathcal H_t]$. Then the customer
is drawn, its actual vector becomes known
and a current proposal can be made. The
distribution of future signals and directions
can depend on the observed history of
demands, but it is not affected by any
bargaining or production action. Earlier
preferences evaluate their own conditional
forecasts with precisely this information.

1. **Forecast observed.** At a final personal
   review before the customer draw, the
   holder of a criterion $v$ can install
   $w$ as its publicly operative bargaining
   preference, or keep $v$. No more public
   threats can be made after the draw and
   before bargaining. The same write
   opportunity will be available whether
   or not the last agreement was accepted.
2. **Demand observed.** With $w$ in force,
   the controller can offer a genuine
   installation, a private payment and
   any ordinary current order. The new
   operating criterion controls the
   conversion if there is no binding order
   and carries into the next review.
   Rejection leaves the independent optimum
   and the same future opportunities.
   No current proposal can condition a
   penalty on that rejection.

The separate preparation and negotiation
slots can be independently scheduled on
the journey to each site, with checked
operative tables as before. Announcing a
nonbinding plan for one's next goal does
not affect any customer's forecast.
For the bounds on physical menus, start
with $\|v_0\|\le b$ and permit an increase
of the public coefficient limit by one
at each writing slot, whether used or
not. Over $n$ dates radius $b+2n$
suffices for all prescribed work and
alternatives needed to realize a joint
or independent optimum from any such
weight. Allow a final committed direction
only in the range for that slot. Provide
the corresponding ready stocks, work and
private depots as in 842. The transfer
calculation will again need at most $T_n$
in private goods. Rational demands and
probabilities on a finite tree allow
finite exact arithmetic, with enough
bits to represent its conditional means
and the resulting sums. The information
structure, terminal units and agenda
are the same for every incumbent.

## The forecast and the realized adjustment

Consider an opening with $n$ dates left.
Write $Q_n(v)$ for value under $v$ at
the forecast review and $J_n(w)$ for
value under $w$ immediately after the
last pre-draw write. Let $Y_n(v)$ and
$V_n(w)$ be the corresponding expected
discounted vectors of actual adjustments.
State dependence on the current signals
is implicit. The following choices give
a public equilibrium:

$$
 \begin{aligned}
      w_t &= v_t-m_t ,\\
      v_{t+1} &= w_t+u_t
                      = v_t+(u_t-m_t),\\
      x_t &= v_{t+1},\qquad
      s_t=T_n\|u_t\|^2 .                                      \tag{192}
 \end{aligned}
$$

Here $s_t$ is payment **to** the controller.
On withdrawal choose $x_t=w_t$ and enter
the next review with $w_t$. The anticipatory
write subtracts the predictable direction
and the negotiated change then adds the
actual direction. The newly installed
concern for the current customer is real
even when these two writes exactly undo
one another. The cumulative movement
across complete appointments is governed
by the unpredictable part.

More explicitly the values satisfy

$$
 \begin{aligned}
       Q_n(v)&=\tfrac12 T_n\|v\|^2+C_n,\qquad
                  Y_n(v)=T_n v,\\
       J_n(w)&=\tfrac12 T_n\|w\|^2+D_n,\qquad
                  V_n(w)=T_n(w+m_t),\\
       D_n&=\tfrac12 T_n\mathbb E_t\|u_t\|^2+
                      \delta\mathbb E_t C_{n-1},\qquad
       C_n=D_n+\tfrac12 T_n\|m_t\|^2 .                          \tag{193}
 \end{aligned}
$$

At a terminal review the values and
constants are zero. The constants depend
on conditional information but not the
installed weights. The proof determines
which of the two changes is strict and
why the customer still agrees.

## Backward verification

Suppose (193) has been proved from the
next forecast dates. The expected private
flow net of effort and incoming payments
taken together with signs as in (176),
from a next review beginning at $r$, is
$Q_{n-1}(r)-r\cdot Y_{n-1}(r)$. Thus
its value in an arbitrary earlier
criterion $z$ is

$$
        Q_{n-1}(z)
             -\tfrac12 T_{n-1}\|r-z\|^2 .                       \tag{194}
$$

This equality follows directly by completing
the square and remains a valid upper bound
with the quadratic expression extended
to any argument for comparison. Past
review choices and current orders cannot
change the conditional constants.

At the current proposal take the realized
$u$. Without an input the customer's
reservation on refusal is
$u\cdot(w+\delta T_{n-1}w)=T_n u\cdot w$.
This accounts for future changes even
when the current draw reveals something
about the future. In particular the
conditional vector $Y_{n-1}(w)$ is always
$T_{n-1}w$. Independent conversion and
continuation on refusal optimize the
current criterion by (194). The largest
joint gain can be obtained by adding
the two present public vectors and
subtracting the work expense once.
With current assignment $x$ the maximum
of $(w+u)\cdot x-\|x\|^2/2$ is
$\|w+u\|^2/2$. By (194) with $z=w+u$
the next review should begin at $w+u$.
Both are implemented by actual installation.
Any split order retaining $w$ at that
next review loses $\delta T_{n-1}\|u\|^2/2$.
No randomization over these agreements
improves on the two maxima. With the
new goal in force its own conversion
choice is exactly $w+u$, and it does
not want a different criterion carried
into the next review. The physical
attack comparison is the one in 842.

Service to the customer is now
$T_n u\cdot(w+u)$. Therefore (192)'s
payment is the largest accepted one.
At a tie the customer agrees. The net
gain to the proposing controller over
withdrawal under its **present** $w$ is

$$
  \tfrac12 T_n(\|w+u\|^2-\|w\|^2)-T_n u\cdot w
                         =\tfrac12 T_n\|u\|^2 .                 \tag{195}
$$

This is strict for any nonzero arrival.
Averaging the actual product and old
return over the draw gives the second and
third lines for $J_n,V_n,D_n$ in (193).

Finally, at the earlier review an agent
with criterion $v$ anticipates all those
choices if it installs $w$. Its actual
value is

$$
 \begin{aligned}
      J_n(w)+(v-w)\cdot V_n(w)
        &=\tfrac12 T_n\|v\|^2+D_n\\
        &\quad+\tfrac12 T_n\big(\|m_t\|^2-
                          \|w-v+m_t\|^2\big).
 \end{aligned}                                                  \tag{196}
$$

Thus $w=v-m_t$ uniquely maximizes the
**preparation** comparison, strictly
beating keeping the criterion iff
$m_t\ne0$. The allowed range contains
that choice even after deviations and
$Y_n(v)=V_n(v-m_t)=T_n v$. This proves
the rest of (193) by induction.
On a grid the same proof works when
all indicated writes and conversions
are represented. Given off-path terms,
choose the actual optimal conversion and
review and evaluate acceptance against
the same reservation. Equal endowments,
public weights, tied approvals and
one final pre-draw commitment opportunity
are the selection and technology assumptions.

For any criterion $z$ from an earlier
occasion, (194) with the remaining number
of dates and current signals tracks
its residual evaluation at the current
review, using $r=v_t$. At a post-write
opening with operative $w$ use
$J_n(w)+(z-w)\cdot V_n(w)$ instead.
Realized welfare adds actual payments
and work as in (191). Thus a preparation
that improves the score of the criterion
choosing it can be priced separately
from the genuine change made in exchange
and from its consequences for the old
holders.
