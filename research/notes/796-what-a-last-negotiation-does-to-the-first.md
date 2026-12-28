# What a last negotiation does to the first

The infinite construction of [791](791-each-successor-chooses-another-color.md)
has a coordination problem in part of its
parameter space. The same holder, with the
same physical knowledge, can act differently
depending on how later partners expect it
to act. One way to test this explanation is
to set a **known last encounter**. All active
agents now foresee the endpoint. No one is
given a deliberately short planning horizon.

Use 789 with $N$ suppliers, distinct colors,
no advance contracting with future suppliers
and no mandate extending beyond the next
opening. The same ordinary transfer and release
rules hold. Afterward consider three possible
physical tails, each using only the colors
already known.

* The operation ceases and the project is
  dismantled. The additional common-line value
  is zero, regardless of preferences.
* Undisturbed production at unit radius continues
  for all later dates. Its value is $T$ to the
  then-holder. A successor has full physical
  control at each date but no further trade.
* In the second case the first post-market
  radius is instead $1+e$, $e\ge0$. This
  adds $e$ in the evaluation then in force.
  It could be a batch and fuel made accessible
  after the last operating shift. The price
  and choice of this reserve will matter.

In the two operating tails continue the same
depot opportunities with an uninvolved other
user at each new site. No one can benefit from
an equal-strength contest, and a holder can
always secure its own best independent stream
by keeping. The equipment limit or exhaustion
of potential contributors can be set by a
production campaign with a known number of
research teams. Knowing in advance that no
new ones can enter is restrictive.

## The finite game

Write $B=0,T$ or $T+e$, respectively. Let

$$
          K_0=B,\qquad K_n=F(K_{n-1}),                         \tag{17}
$$

where $F$ is (3) in 790. At an opening with
$n$ suppliers still to appear including today's,
**every** subgame-perfect equilibrium under these
conditions gives projected vector $K_n p$ for
the colors already introduced before this date,
where $p$ is the installed objective. Trade must
occur for

$$
       h^2<\Delta(R+1+2\delta K_{n-1}) .                        \tag{18}
$$

The strict reverse requires withholding. At
equality the trade and refusal values tie,
and either can be implemented. With release
in the goal implementation substitute $K_{n-1}$
for $K$ in (6). This is a genuine negotiated
amendment. The projection statement alone
allows other implementations.

**Proof.** At the first terminal operation the
bound on projected length is $B$, and its unique
maximizing vector in $p$ is $Bp$. This includes
the zero case. Suppose the result proved from
the next appointment on, including for all
objectives reached by deviation. In particular
on withholding, even if the present color is
remembered, the controller can get $1+\delta
K_{n-1}$ and can do no better. Every maximizing
response in the absence of an order has its
current and future product on these coordinates
along $p$, by equality in the two length bounds.
The new supplier gets zero of its own color.
This also checks off-path withholding of the
uncommitted attachment.

A proposal promising the term (6) with the
new forecast gives $h$ to the supplier if
feasible and maximizes the controller's return
over **all** release agreements, by (2).
It is credible. Given installation a holder can
keep its goal and maximize both components of
its own evaluation. With positive continuation
this also pins down its next goal absent other
authority. If the tail is zero, indifference
about later writes has no effect on production.
At every maximizing agreement yielding at least
the withdrawal value, equality in the same
length bounds forces projected product to point
along $p$ on prior colors. This proves (17) on
both branches and their mixtures. The strict
trade comparison is (18) by squaring, and
the specified pure actions implement the
equilibrium by induction. As in 789 use the
sequential contest gates or no redundant
initiation.

## When arbitrarily long finite markets predict different behavior

With an ordinary operating tail $B=T$,
there is trade at every meeting if $h<h_c$.
If $h>h_c$, there is none, however large
$N$ becomes. At equality every term of
(17) equals $T$ and both routes are possible.
With dismantling, the recursion starts from
zero. At $h\ge h_c$ there is no trade for
any finite $N$ since even the last pre-trade
value in (18) is strictly below $T$. At
$h<h_c$ there can be an inactive interval
near the deadline, with active dates farther
from it. While it is inactive,
$K_n=T(1-\delta^n)$. The first strict
crossing of (18) as $n$ increases is permanent,
since $F$ is nondecreasing.

For either $B=0$ or $T$ the values increase
weakly to the **smallest** fixed point of (3),
by continuity and induction using the lower
bound $T$ on any fixed point. Thus when
$\delta\Delta>1$ and $h_c<h\le h_m$, the
active equilibria are not limits of this
finite-game selection. Earlier contributors
would accept less current output if confident
of high later service. But the last possible
supplier has too little service left to
offer a profitable first step in the backward
induction. Simply adding more suppliers before
that failure leaves it in place.

## What initial value at the far end suffices?

Continue with $h_c<h<h_m$ and $\delta\Delta>1$.
For $B\ge T$,

$$
 \lim_{n\to\infty}K_n=
 \begin{cases}
    T & B<K_-,\\
    K_- & B=K_-,\\
    K_+ & B>K_- .
 \end{cases}                                                    \tag{19}
$$

The sign of $F(x)-x$ is negative between $T$
and $K_-$, positive between $K_-$ and $K_+$
and negative above, by (5). Each of the
corresponding intervals is invariant under
the strictly increasing $F$. Monotone convergence
to the appropriate boundary proves (19).
A fixed initial value below $K_-$ gives
withholding at every date sufficiently far
from the end, since (18) is strictly reversed
near $T$. From $K_-$ or higher, every meeting
is active by (18) at $K_-$ and its strict
increase in $K_{n-1}$.

At $h=h_m$ replace both roots by
$K_c=\delta R/(1-\delta^2)>T$. Values
starting below $K_c$ converge to $T$.
All those starting at or above it converge
to $K_c$ and every meeting is active.

In the separated case, when (19) selects the
high root from a different starting value,
the ratio of successive absolute errors tends
to $\delta/a<1$ at the high root. This follows
from differentiating the active term of (3)
where it is strictly selected. The same ratio
holds for $h<h_c$ from either finite tail
$0,T$. At the double root from above, convergence
is slower. For $z_n=K_n-K_c>0$ the Taylor
expansion at $K_c$ gives

$$
   z_{n+1}=z_n-\frac{\delta^2 h^2}{2K_c^3}z_n^2+o(z_n^2),
   \qquad n z_n\ \longrightarrow\frac{2K_c^3}{\delta^2 h^2}.
                                                                    \tag{20}
$$

Take reciprocals and average their successive
differences. The same derivative that transmits
an allocation shortfall in (12) governs the
value of an assured terminal opportunity in
this direction. A terminal reserve can therefore
change the **limiting** action of a very early
holder. It remains to show why anyone would
want to provide one.
