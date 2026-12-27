# When the common offer loses a local job

One processor can have two separately installed criteria. A
compatible local library may be needed on each of two instruments.
One risk is common to the machine. Another concerns which of the
two libraries works. Keeping the **marginal** probabilities fixed
while varying the common risk changes the value of a bundle.
The result below allows correlation and gives a boundary in the
probability of joint failure.

Use the licenses and absence of further evidence in
[561](561-what-bundling-can-reveal-about-two-installations.md).
There is no second slot here. First take both sites offered to R,
then allow O to send either or both directly to E before negotiating
with R. As there, success on site $i$ installs a genuine interest
$b_i=\beta_i+\eta_i$ in operation at that site. The same person
at R maximizes money plus the sum of the installed values of all
local uses. It knows which criteria work. All other actors know
only the distribution. There is no special stand-down technology
needed with no reserved slot. Permitted communication and billing
can be arbitrary within the two-part licensing constraints of 561.
The public randomizer only has to implement the lottery below.
Each party retains its refusal rights and the processor can
privately restore goals before the closed price offer. No public
private-type declaration can bind a later message.

## A bound over all joint menus

Index the four possible sets of working goals by $0,1,2,12$,
with positive probabilities $\pi_A$. Use $D_i,s_i=S_{Ri}$
and $v_i=q_i b_i$ as in 561. Each is a constant, independent
of the other market's performance. Relabel so $v_1\le v_2$,
and let $j$ denote the other index when using $i$. Write
$$
 u_i=\pi_0 s_i/v_i-\pi_i,\qquad
 c_i=\pi_j s_i/v_i,\qquad
 L=\pi_{12}-u_1-u_2 .
$$
Assume $u_i>0,c_i>\pi_{12}$ for both sites. The numerical case
checks all four inequalities. These are sufficient restrictions
on the value of continuing a selective sale in different states.
Let $p_i=\pi_i+\pi_{12}$ and
$$
 B_0=\sum_i[p_i(D_i-v_i)+(1-p_i)s_i].
$$
This is O's expected current payoff from two inclusive licenses
at the best pooling tolls. The maximum over the enlarged R
mechanisms is
$$
 B_0+[L]_+ v_1 . \tag{48}
$$
If $L>0$ the maximizing allocation gives both jobs to R in every
nonempty state, pooling exactly on the operative sites. In state
0 it eliminates service on site 1 and retains a selective job
with probability $1-v_1/v_2$ on site 2. If $L<0$ every optimum
has full offers even in state 0. The allocation assertion concerns
sale opportunities. Realized demand on a selective job remains
private. At equality intermediate lotteries are possible.
**Proof of the upper bound.** Let $x_i^A$ be the chance of
selective service availability at $i\notin A$ in state $A$.
These are measured before the user's independent willingness
draw. Let $U_A$ be R's actual continuation value after paying
for licenses but before any early settlement, counting only these
markets. Imitating every message and action of the lower type
gives
$$
 U_0\ge0,\quad U_i\ge U_0+v_i x_i^0,\quad
 U_{12}\ge U_i+v_j x_j^i .
$$
Following the imitated strategy need not be optimal at every
later action. Freedom to optimize there only strengthens these
inequalities. No assumption about whether the price menu is
separable is used.
Relative to always making both jobs available, define the missing
opportunities in use-value units
$$
 d_i=v_i(1-x_i^0),\qquad g_i=v_i(1-x_i^j).
$$
A singleton type $i$ costs at least $v_i-d_i$ in R value.
The type with both criteria costs at least
$$
 v_1+v_2-\min(d_1+g_2,d_2+g_1).
$$
Before paying R its continuation value, total current returns to
O and R are bounded by $D_i$ for each working interest and
$s_i x_i^A$ for each missing one. For an operative interest
equality requires pooling, since $D_i$ strictly beats the return
from selective sale even after both use values are counted.
Subtracting the rent bounds, O's gain over $B_0$ is at most
$$
 \begin{aligned}
 &\pi_{12}\min(d_1+g_2,d_2+g_1)
      -\sum_i(u_i d_i+c_i g_i)\\
 &\quad\le \pi_{12}\min(d_1,d_2)-\sum_i u_i d_i
             -\sum_i(c_i-\pi_{12})g_i\\
 &\quad\le L\min(d_1,d_2) .
 \end{aligned}
$$
The middle bound adds at most $g_1+g_2$ to the smaller $d_i$.
As $\min(d_1,d_2)\le v_1$, (48) is an upper bound. Equality
requires $g_i=0$ and $d_1=d_2=h$ with $h=v_1$ for positive
$L$ or $h=0$ for negative $L$. Positive probabilities of every
state imply the conditional return bounds must also be tight.
This proves necessity of the stated allocations.

**Attainment.** For any $0\le h\le v_1$ offer just two entries.

* In the first give both licenses with $w_i=\eta_i$ and joint
  fee $\sum_i(T_i-v_i)+h$. The gross margin before this fee is
  $T_i-v_i$ per missing interest and $T_i$ per working one,
  with pooling on the usual retail tie. The net value in state
  $A$ is $\sum_{i\in A}v_i-h$.
* In the second, give each job with probability $1-h/v_i$ at
  royalty $C_i$ and no fee. A monetary operator earns zero.
  An operative one selects and earns $v_i$ conditional on getting
  that license. The net expected value is therefore
  $\sum_{i\in A}(v_i-h)$. Any public coupling with these marginals
  suffices.

Let all nonempty types take the first entry, the empty one take
the second, on exact ties. Refusal pays zero. The types with
one working interest are indifferent between the two entries.
Both interests together strictly prefer the first when $h>0$.
All the upper bounds are achieved, giving $B_0+Lh$.
Private restoration cannot improve on choosing a preferred
entry and the best retail prices directly. A positive visit
charge keeps all fitted goals, even on an entry tie. This proof
uses a genuine utility at the type-contingent choices. Recall
by an unchanged monetary owner is a different comparison.

## A switch under fixed marginal reliability

Use $\lambda_i=3.6$, the two cent weights at R, $p_1=p_2=.8$
and E from 560. Then $s_1/v_1=530/51$, $s_2/v_2=265/42$.
The unbundled inclusive return strictly beats selecting E or
targeting K at each site by (45). Thus assigning one or both
directly to E cannot beat the optimal bundle. Write $a=\pi_0$,
so $\pi_i=.2-a$ and $\pi_{12}=.6+a$. On $[.04,.08]$
the smallest $u_i$ is at least $.04(265/42)-.16>0$ and the
smallest $c_i$ is at least $.12(265/42)>.68$. Consequently
$$
 L>0\quad\Longleftrightarrow\quad
 a<\frac{1}{1+530/51+265/42}=\frac{238}{4213}\simeq .05649 .
$$
At independent fit, $a=.04$, the owner gets about $.17866$
more in current value than from separate licenses. In the
empty state no selective job remains at site 1 and one is
available with probability $1-.612/1.05$ at site 2.
Actual command probabilities fall from $.92,.925$ to
$.896$ and approximately $.91043$. Both commands now occur
with probability $.64+.16(.6+.625)=.836$. The frequencies of
operative interests remain $.8$ for each, but both are operative
only $.64$ of the time. At $a=.08$ the additional charge falls
to zero. Both ordinary high-price opportunities survive even in
state 0 and command probabilities return to $.92,.925$. These
comparisons change common risk, not the number of sites or their
individual willingness distributions.
The changed owner's gain includes a transfer from another signer.
When $a=.04$ the decrease in joint original product is exactly
$$
 .04[4.2+4.375(.612/1.05)]=.27 .
$$
In state 0 each lost opportunity saves no user payment net of
the alternative. Selective service would still have produced
positive seller income. The conditional monetary shortfall
to R is greater than on the unbundled offer. The original
votes must include that extra compensation. This gives a
reason to buy separation or otherwise redesign the agreement
**before** learning the fitting.
