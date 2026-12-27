# Does willingness keep increasing?

The decision in [780](780-the-cheapest-erasure-consistent-with-lasting-willingness.md)
does more than test whether a chosen standard can
remain exactly in effect. It also constrains which
direction the operating standards can take **over
an entire career**.

## Three ranges of record technology

For (408) write $y=1-t$. On the active interval,
including one-sided limits at both ends,

$$
 E(t)=\frac{y(.0625 y^2+.0275)}{.375 y^2-.11},\qquad
      E(0)=\frac{18}{53},\quad
      E(t_0)=.375\sqrt{.88}.                                    \tag{460}
$$

Indeed substitute (310). The derivative with
respect to $y$ has the sign of
$.0234375 y^4-.0309375 y^2-.003025<0$.
Thus the release expense needed to preserve
a specified **intermediate** willingness rises
strictly with resistance, from about .33962 to
.35178. These are values of product on the
current site, independent of the discount.

For $e<E(t_0)$ define

$$
     T_e=\begin{cases}
       0 & e\le E(0),\\
       E^{-1}(e)& E(0)<e<E(t_0).
     \end{cases}                                               \tag{461}
$$

Under 779–780 and starting at any **active** site:

1. For $e<E(0)$ every stationary equilibrium
   reaches the largest possible willingness
   within a finite number of seasons. Thereafter
   every season has rate $\bar z$. At $e=E(0)$
   the rates converge to $\bar z$.
2. For $E(0)<e<E(t_0)$ the rates converge to
   a level in $[q(T_e),\bar z]$. Every such limit
   is possible. For example an exactly retained
   interior willingness can arise at $t=.02$
   if $e\ge .3428923$, including at $.345$.
3. For $e\ge E(t_0)$ every active rate can
   be preserved. But also an initially active
   state can choose to **stop changing** and
   supply the old service forever when $e>E(t_0)$.
   Take $t<t_0$ close enough to have
   $t+e>\psi(t_0)$ and choose a permissible
   $n>\psi(t_0)$. Strict concavity makes
   $z=0$ its unique desired future policy.
   The goal at $k=n=1$ achieves this and can
   retain indefinitely. The initial activation
   need not persist.

In the first two ranges infinitely many genuine
client changes occur almost surely over an
unlimited career. There can be other, unilateral
changes too. None of these statements tells us
whether the teacher will release the lesson.

## An increase compelled by the next holder's choice

For a successor state with effective threshold $t'$
to maximize the old concern $n$, it is necessary
that

$$
                       F_n(q(t'))\ge S(n).                      \tag{462}
$$

The continuation after that state's own first
season can give at most $S(n)$ in the **old**
evaluation. For the average to reach $S(n)$,
the first season has to give at least that.
This argument works on almost every selected
state in a maximizing mixture since each
individually must attain the support.

For $T_e<t\le t_0$ and any feasible $n$,
$n\le t+e<\psi(t)$. Thus the proof of (459),
including the one-sided limit from the active
side at $t_0$, gives $S(n)>F_n(q(t))$.
Since $F_n$ is increasing through $q(t)$,
(462) forces $t'<t$. This is a statement
about the reservation a successor **will use**.
The holder cannot substitute a weaker current
job response and promise greater openness
by still later agents.

In fact for every $\varepsilon>0$ the minimum
of $S(n)-F_n(q(t))$ on

$$
          T_e+\varepsilon\le t\le t_0,\qquad 0\le n\le t+e
$$

is strictly positive whenever the set is
nonempty, by continuity and compactness.
Uniform continuity of $F_n(q(t))$ on the
bounded ranges therefore gives a strictly
positive lower bound on the threshold decrease
there. No given career can remain in this
region forever. For $e<E(0)$ one can first
reach a small positive neighborhood of zero
such that $t+e<\psi(0)$ throughout it.
The old holder then wants the full rate
immediately and can select a state already
attaining it every season.

If a state enters $[0,T_e]$, its $n$ is
at most $\psi(T_e)$ in the first two cases.
Its unconstrained maximizing rate over all
$z$ is now obtainable every season. Indeed
use zero threshold for $n\le\psi(0)$ and
otherwise the solution of $\psi(t')=n$,
which belongs to this same interval and
passes (455). Thus from the next season
onward the rate stays exactly at that
optimum, even if this first move within
the sustainable range **decreases**
willingness. If the interval is only
approached, the strictly falling thresholds
outside it converge to $T_e$. This proves
the rate statements. In particular from
any active starting $t$, all future rates
in the first two cases are bounded below
by $\min(q(t),q(T_e))>0$. Apply the
conditional probability bound of (296)
to prove recurrence.

The use of support comparisons is important.
An incumbent is not modeled as choosing
the next effective charge alone and forcing
later parties to face that charge forever.
It chooses what response the next appointment
can sustain, **including** the tendency of a
new holder to want still other offers.
