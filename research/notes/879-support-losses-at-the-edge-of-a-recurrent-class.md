# Support losses at the edge of a recurrent class

The market of [878](878-a-recurrent-market-of-two-unsatisfied-interests.md)
has a recurrent pair when a verified
write costs $k$ in (309). What
happens with successive reductions
in cost? The possible movement of
the endpoints affects both what is
worth paying inward and the incentive
to exit the recurrent set. Here is
a boundary method that works even
far from the two central settings.

Use positive weights $w_j=j+1/2$
indexed from $j=0$. Negative weights
have symmetric responses. Write

$$
      d_j=T-V(w_j),\qquad g_j=J(w_j)-T(w_j+1).
$$

For bookkeeping put $d_{-1}=2T-d_0$
and $g_{-1}=g_0+T$, giving the
correct $V$ and $J$ at $-1/2$
if the same linear baseline is
extended to that index. For a
positive weight an inward move is
to $j-1$, including the central
reversal at $j=0$. Its gross
continuation premium against a
current order is $B_j$.
The corresponding outward premium
is $A_j$. Substitution into (305)
gives

$$
 \begin{aligned}
  A_j&=\delta(d_j+g_{j+1}-g_j),\\
  B_j&=\delta(g_{j-1}-g_j-d_j),\\
  g_j&=\tfrac T2\{[A_j-k]_++[B_j-k]_+\}.                       \tag{310}
 \end{aligned}
$$

These letters denote gains before
the fee, not the per-site data of
876. For $j=0$, $B_0=\delta V(w_0)$.
Nonnegative premiums in both directions
on every adjacent edge establish
support for private reviews everywhere.
Indeed the two slopes on an edge
then bound its secant, so the slopes
are ordered and the comparisons
telescope across any number of
adjacent intervals.

## Interior equations

Use $0<\delta\le1/4$ for the complete
construction below. This narrower
range suffices to separate the
boundaries simply. Define $U_0=0$,
$U_1=1$,
$U_{j+1}=2U_j/\delta-U_{j-1}$.
Thus $U_j=\sinh(aj)/\sinh(a)$
where $\cosh(a)=1/\delta$.
On a sequence of positions with
both sign moves taken surely,
$h_j=g_j+Tk$ and $d_j$ satisfy

$$
        2h_j/\delta=h_{j-1}+h_{j+1},\qquad
        2d_j/\delta=d_{j-1}+d_{j+1}.                            \tag{311}
$$

For $g_j$ this follows by combining
the two active premiums in (310).
For $d_j$ it follows from actual
service $1$ on a positive weight
and (305). The same equalities hold
through an indifference when the
corresponding premium equals $k$,
with the service recurrence using
the actual mixing probability.
When the outward move at the
last interior position $n$ has
probability $p$ and the next position
is absorbing, (311) for service
uses an auxiliary boundary value
$d_{n+1}^{*}=(1-p)d_n$.
For the income equation (311),
a missing outward move can always
be represented by a fictitious
continuation
$g_{n+1}^{*}=g_n-d_n+k/\delta$,
which puts its premium exactly at
the fee. These auxiliary values
are used only to solve the interior.
To test the actual last transitions
use the **actual** outside forecasts.

The key edge identity for checking
every remaining incentive is, with
$Z_j=g_j-g_{j+1}-(d_j+d_{j+1})/2$,

$$
   A_j/\delta=(d_j-d_{j+1})/2-Z_j,\qquad
   B_{j+1}/\delta=(d_j-d_{j+1})/2+Z_j.                           \tag{312}
$$

On the interior and its auxiliary
extension through $n$, $Z_{-1}=0$
and $Z_j=Z_n U_{j+1}/U_{n+1}$
for $-1\le j\le n$. Indeed differences
of the recursions in (311) give
that same homogeneous recurrence for
$Z$ up to $j=n-1$. Also $d_j>0$
in the constructions below, so that
$d_{j-1}-d_j>d_j-d_{j+1}$ where
(311) holds, by strict convexity of
the service deficit sequence. Thus
if $Z_n\le0$, the genuine interior
outward premium on each edge is at
least the reverse premium there,
and inward premiums increase strictly
toward the center. This will enable
checks at just the last actual
placements without discarding any
distant offer or private change.
