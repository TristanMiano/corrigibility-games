# Partial amendment and tie-dependent entrenchment

A one-step threshold in
[856](856-small-demands-and-the-value-of-the-last-step.md) applies when
no demand reaches halfway to another
goal. What happens just above it?
The answer already involves selection
with only three goals. The order is
still independent of the next criterion.
Use $G=\{-1,0,1\}$, independent fair
$u=\pm b$, $0<b\le1$, and sign-symmetric
stationary solutions of (235).
When there are multiple maximizing
terms the proposing holder may mix
**offers**, each individually priced
for the actual announced choice. No
hidden goal lottery or outside subsidy
is used.

## Two thresholds, one free variable

Write $v=V(1)$, $t=(J(1)-J(0))/v$.
Then $V(0)=0$, $V(-1)=-v$,
$J(-1)=J(1)$, $v>0$ and $0<t<1$
by (236) and (237). Let $\alpha$ be
the probability of moving from zero
to the sign of the visitor. Let
$\beta$ be the probability of moving
from an endpoint to zero **conditional**
on the inward sign. Outward demands
at an endpoint keep it. The threshold
from zero is $1-t$, that from the
endpoint is $t$. Thus

$$
  \begin{aligned}
    \alpha&=1\ \text{if } b>1-t,\quad
            \alpha=0\ \text{if } b<1-t,\\
    \beta&=1\ \text{if } b>t,\quad
            \beta=0\ \text{if } b<t.
  \end{aligned}                                                 \tag{239}
$$

At equality any probability is individually
optimal given the continuation.
The service at the positive endpoint
is $v=1/(1-\delta+\delta\beta/2)$.
From (235),

$$
 \begin{aligned}
  (1-\delta)J(0)&=b^2/2+\delta\alpha(b-1+t)v,\\
  (1-\delta)J(1)&=(1+b^2)/2+
                               \delta\beta(b-t)v/2.
 \end{aligned}                                                  \tag{240}
$$

For instance moving to zero at the
inward sign improves the joint
continuation by $(b-t)v$, and the
sign has probability one half. The
difference of these equations is

$$
   (1-\delta+\delta\beta/2+\delta\alpha)(t-1/2)
       =\delta[\beta b/2-\alpha(b-1/2)].                        \tag{241}
$$

Conversely consistent solutions of
(239)–(241) give all forecasts and
choices in this symmetry class.

## Classification

Define $b_*=\tfrac12+\delta/[4(1+\delta)]$.
The complete solutions in the stated class
have probabilities

$$
 \begin{array}{c|cc}
  & \alpha & \beta\\ \hline
  0<b<1/2 & 0 & 0\\
  b=1/2 & [0,1]&0\\
  1/2<b<b_* & 1 & 4(1+\delta)(b-1/2)/\delta\\
  b_*\le b\le1 & 1&1 .
 \end{array}                                                    \tag{242}
$$

Below the first threshold use 856.
At equality any $\beta>0$ makes $t>1/2$
by (241), contradicting $\beta>0$.
With $\beta=0$ the threshold is exactly
one half whatever $\alpha$.
For $b>1/2$ put $x=b-1/2>0$. Adding
$x(1-\delta+\delta\beta/2+\delta\alpha)$
to the right side of (241) gives a
strictly positive result. Hence $t>1-b$
and $\alpha=1$. The sign of $t-b$
is now the sign of
$\delta\beta/4-(1+\delta)x$.
In particular $\beta=0$ is impossible.
An interior $\beta$ requires this
expression to vanish and $\beta=1$
requires it to be nonpositive. This
proves (242). When $\beta=1$,
$t=1/2+\delta(1-b)/(2+\delta)$.
All indicated $t$ lie strictly between
zero and one. Thus (235) verifies
the actual appointments.

At $b=1/2$ and $\alpha>0$ a holder
starting from zero almost surely
eventually adopts one of the two
opposed extremes and keeps it forever.
The time until first adoption is
geometric and its direction is fair.
At each opportunity the holder gains
$b^2/2$ over rejection under its own
criterion, but is indifferent between
ordinary order and adoption. The
absorbing split is a **selection**
possibility. With $\alpha=0$ the same
environment instead permits perpetual
retention of the initial goal.

For $b>1/2$ the walk is irreducible
with stationary mass $\beta/(\beta+2)$
at zero and $1/(\beta+2)$ at either
endpoint by balancing the two edge
flows. A pair of positive signs with
the inward move accepted on the first
when needed coalesces all states with
probability at least $\beta/4$, using
common random draws to implement the
mix. Thus the argument of 855 gives
almost sure limiting amendment rate

$$
                          \frac{2\beta}{\beta+2}.                \tag{243}
$$

This rate can be arbitrarily small with
almost sure repeated revisions and
eventual visits to **both** opposite
priorities. In the interior mixing
regime the move from zero is strictly
better than a current order by
$\delta v(2b-1)$, but the return to
zero is made at indifference to the
ordinary order. For $b>b_*$ both
moves beat the order strictly. Every
meeting still gains at least $b^2/2$
over withdrawal in the old criterion.
Thus long expected spells of unchanged
goals can result from current strategic
indifference about future authority.
At fixed $1/2<b<5/8$ raising patience
eventually reduces the rate strictly
via (242). Greater patience increases
the importance of **both** the service
sold by changing and that already
delivered on retention.

This result permits exact implementation
at rational parameters and prices as
in 852 with a randomizing device for
rational mixing where used. It depends
on a symmetry of opportunities for
both extremes. Strict convergence to
one of several enduring positions calls
for a stronger test than the knife-edge
second row.
