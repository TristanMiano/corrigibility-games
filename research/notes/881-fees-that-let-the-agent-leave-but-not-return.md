# Fees that let the agent leave but not return

Keep [880](880-a-sequence-of-strict-recurrent-intervals.md) throughout.
Between two of its closed reflected
intervals, one direction can be worth
opening before the other becomes
viable. The first such boundary,
between the center and the two
positions next to it, is already
enough to give repeated changes
followed by a split that lasts forever.

## Two boundary calculations

Fix $n\ge0$. Use the notation
$X=U_{n+2},Y=U_{n+1},Z=U_n$, and

$$
 \begin{aligned}
  E&=\frac{2T}{X+Y},\quad
  \gamma=\frac{Y+Z}{X+Y},\quad
  H=\frac{2Y}{\delta(X-Y)},\quad
  k_n^*=\delta E/2 .
 \end{aligned}                                                  \tag{317}
$$

Here $0<\gamma<1$, $0<H<1/\delta$
since $X>3Y$. Suppose (311) holds
for $j=0,\ldots,n$ with the boundary
values $g_{n+1}=0$ and $d_{n+1}^*=l$,
where this last value can represent
a mix of moving and staying. Then

$$
        d_n=E+\gamma l,\qquad
     g_n=\frac{T}{X-Y}-H k
              =\frac{k_n^*}\delta+ H(k_n^*-k).                 \tag{318}
$$

Indeed back substitution gives
$d_{-1}+d_0=(X+Y)d_n-(Y+Z)l=2T$.
For $h_j=g_j+Tk$ use
$h_{-1}-h_0=(X-Y)h_n-(Y-Z)Tk=T$.
Use $X+Z=2Y/\delta$ to simplify.
The boundary data for income and
service obey **different** central
equations. In particular $1-\gamma$
does not give the coefficient of $Tk$
in the income loss.

## A switch that can end the process

For

$$
                      k_n^*\le k\le k_n^{\rm out}                \tag{319}
$$

use the full sign steps throughout
the old interval with one exception.
At $|w|=n+1/2$ take an outward step
on a same-sign visitor with probability
$p$. After the first such step, stay
at the new outer setting forever.
Every state of magnitude at least
$n+3/2$ is absorbing. Choose $p$
by

$$
  \frac{E}{1-\gamma+\gamma p}
       =d_n=g_n+k/\delta
            =E+(1/\delta-H)(k-k_n^*).                          \tag{320}
$$

The left equation follows from
$l=(1-p)d_n$ in (318), the right
from placing the outward premium at
the price of a move. This determines
$p$ uniquely from one at $k_n^*$
to zero at $k_n^{\rm out}$.
Indeed $E/(1-\gamma)=D_n>E$.
At the upper price the closed
solution of 880 has $A_n=k$ and
so its auxiliary **income** value
is exactly zero at $n+1$ while
the service boundary is $d_n$.
It therefore also solves (318)
with $p=0$. Since $1/\delta-H>0$,
this proves both the endpoint claim
and strict ordering of the prices.

To verify, $g_n$ in (318) is positive
throughout: it decreases with $k$
and is strictly positive at the
upper price by (314).
The actual outward premium is $k$
and the true reverse premium is
$\delta g_n\le k$, strictly less
above $k_n^*$. Farther outside
both are zero. The interior deficits
are positive and decreasing by solving
(311) backward from $d_n>0$ and
$0\le l\le d_n$. In (312) at
the auxiliary last edge we have

$$
        Z_n=g_n-(d_n+l)/2\le0
$$

since $g_n\le k/\delta$ and
$d_n=g_n+k/\delta$. Also
$B_n=k+2g_n/T>k$ by (310)–(311).
Consequently all interior moves
including the central reversal are
strictly optimal by 879. All private
reviews support retention. As before,
the customer sees and pays for
the actual chosen agreement even
when the holder mixes between two
equally good offers. The outward
change is made at indifference to
ordinary trade at that appointment.
Retention just outside is **strict**
against the reverse purchase inside
the interval of fees.

## Duration and direction of the final commitments

For $p>0$ an agent starting inside
the old interval exits almost surely.
There is a uniform positive probability
of reaching and clearing the same
endpoint in a finite block of signs,
giving a geometric tail bound on the
number of such blocks until exit.
Let $\tau$ count meetings through
the exit and $P^+(w)$ be the chance
of exiting above the positive edge.
Then at $|w|\le n+1/2$,

$$
 \begin{aligned}
  \mathbb E_w \tau&=
     2(n+1)/p+(n+1/2)^2-w^2,\\
  P^+(w)&=\tfrac12+\frac{pw}{2(1+p(n+1/2))}.                    \tag{321}
 \end{aligned}
$$

In the strict interior the first
expression is one plus the average
at its two neighbors, and the second
equals its neighboring mean. At
$z=n+1/2$ the mean duration satisfies
$[1+p]\mathbb E_z\tau=2+\mathbb E_{z-1}\tau$,
and the probability satisfies
$[1+p]P^+(z)=p+P^+(z-1)$.
The displayed expressions verify
these equations and the reflected
ones. Iteration with the geometric
tail gives uniqueness. There can
be arbitrarily many prior changes
and the two ultimate signs both
have positive probability. Nonetheless
actual ongoing amendment frequency
falls to zero. The enduring priorities
are changed and then **entrenched**
while the same opportunities and
physical powers continue. At prices
near the upper threshold a very long
history of frequent revision gives
little assurance of its permanence.
