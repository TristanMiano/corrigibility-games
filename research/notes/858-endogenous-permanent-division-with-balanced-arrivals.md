# Endogenous permanent division with balanced arrivals

The absorption at the exact tie in
[857](857-partial-amendment-and-tie-dependent-entrenchment.md) could be dismissed
as a peculiarity of selection. Here
competing priorities lead to different
absorbing positions with strictly chosen
changes and strict retention, over an
open set of parameters. The mechanism
is a common component in two opposed
requests. It makes both attractive to
an uncommitted agent but gives neither
enough reason to dislodge the other.

## Three goals and three sorts of visitor

Use the two-division version of 856,
quadratic work, ample current order
capability and a finite choice of
terminal vectors
$0,P_+=(q,r),P_-=(q,-r)$, $q,r>0$.
Two groups agree about the first
allocation but disagree about the second.
Possible customers have demand vectors

$$
 \begin{array}{c|c}
   u_\pm=(a,\pm b) & p/2\ \text{each}\\
   u_0=(-c,0)&1-p
 \end{array}
 \qquad
    0<p<1,\quad a,b>0,\quad c=pa/(1-p).                         \tag{244}
$$

The signs refer to enduring preferences
over the two uses of the **same second**
production line, which must share a
given stock. Earlier partners continue
to care about those uses. No promised
veto or cessation of visits follows
a change. There can still be ordinary
work done for every opponent. A finite
set of inspected operating programs
can arise when only certain combinations
of goals have been certified for use
in the equipment, or when a small
selector chooses among fixed drives.
Whether the parties would invest in
other combinations is a substantive
question, addressed below. Use enough
product in both divisions to make all
joint orders with total cost
$\|x\|^2/2$ feasible. The amount of
work for each division uses the same
convex schedule as in 842. Choose the
fixed depots and transfer supply to
cover the maximum norm and cost bounds
as in 856. Rational parameters allow
finite conversion and transfer tables.

Use (235) with inner products throughout.
For a finite vector menu the proof of
(236) holds word for word by taking
the same previous maximizer at each
arrival. One need not order the weights.
If the controller stays forever at
$P$ starting there, its expected service
is $TP$ and value
$J_f(P)=T(\|P\|^2+\mathbb E\|u\|^2)/2$.
This counts the repeated current orders.
Write

$$
   K=(q^2+r^2)/2,\quad h=aq+br-K,\qquad
   \theta=\frac{\delta p}{1-\delta+\delta p}.
$$

Start by imposing the strict inequalities

$$
               b<r,\qquad cq<K,\qquad h>aq\,\theta.            \tag{245}
$$

These hold at
$q=r=a=1,b=1/2,p=1/3,\delta=1/2$.
Then $c=1/2,h=1/2,\theta=1/4$.
The small adverse first-issue visitors
balance the aggregate. Their actual
ability to undo an agreement will also
depend on what follows a switch back
to zero.

## Accounting for the actual option to reopen

Consider keeping $P_+$ and $P_-$ at
every appointment starting at them.
At zero stay after $u_0$, and move
to $P_\pm$ on $u_\pm$. In every case
agree to $x=w+u$ with the private
payment in (235). If $J_f(0)$ is the
current-order-only value at zero,
the implied forecasts at zero are

$$
       V(0)=T(\theta q,0),\qquad
       J(0)=J_f(0)+Tg,\qquad
       g=\theta(h-aq\theta).                                   \tag{246}
$$

Indeed (235) for service gives
$V(0)=\delta[(1-p)V(0)+pT(q,0)]$.
Relative to the intercept $J_f(0)$,
the continuation at a favorable visitor
is $Th$ and at the remaining visitors
is $T(g-c\theta q)$. Thus
$g=\delta[p h+(1-p)(g-c\theta q)]$,
giving (246). This includes service
that **would already be received** by
a visitor who declined. Ignoring the
option to leave and still benefit from
later revisions would artificially
raise the willingness to buy the
change today.

For any desired direction $v=w+u$,
subtract $J_f(0)$ and divide by $T$
in the continuation comparison of
(235). The three possible scores are

$$
      g+\theta q v_1,\qquad
        q v_1+r v_2-K,\qquad q v_1-r v_2-K.                     \tag{247}
$$

At zero with $u_\pm$ the matching
endpoint beats the other by $2br$
and beats staying by
$(1-\theta)(h-aq\theta)>0$.
At zero with $u_0$ the endpoints lose
by $g+(1-\theta)cq+K>0$. At $P_\pm$
the opposite endpoint loses since
$b<r$. Returning to zero is strictly
inferior at every visitor precisely if

$$
   \min\{K-cq-\theta q(q-c),\
              K+aq-br-\theta q(q+a)\}>g .                      \tag{248}
$$

These are the weakening visitor and
the opposing visitor respectively.
The like-minded visitor gives an even
larger margin. In the stated numerical
instance the left side is $3/8$ and
$g=1/16$. Thus (245) **together with**
(248) suffices, strictly over a region.
In particular an offer of the formerly
available, more open goal of zero at
an endpoint has been valued including
all of its later negotiations.

Using (235) verifies the promised
prices, private returns and strict
choices. Starting at zero, the time
to actual installation is geometric
with parameter $p$ and the two enduring
outcomes are equiprobable. All changes
that occur are strictly better for the
then-current holder than an ordinary
order. At each endpoint ordinary orders
strictly displace all subsequent changes
even though the same physical writing
power remains available. This is a
persistent division of trajectories
across otherwise identical starts.
It is not reproduction or competitive
exclusion. In the original zero criterion
the prior improvement over freezing
is $Tg$. It would nevertheless lose
$TK$ relative to its own frozen value
if evaluated from an opening already
at either endpoint, since then
$J_f(P)-P\cdot TP=J_f(0)-TK$.
The payment for the change comes
**before** that residual evaluation.

The finite menus are restrictive but
this example uses no special equality
of optimal actions. In particular
small independent perturbations of
the vectors and probabilities, maintaining
centering and the prescribed pattern
of choices, have forecasts continuous
in the data. Solve (235) by inverting
$I-\delta P$ for the prescribed transition
matrix first for $V$ and then for $J$.
All inequalities between finitely many
continuation scores remain strict
near the exhibited point. Symmetry is
useful for computing the prices and
probability one half. It is unnecessary
for the strict split itself. Whether
the split survives a new choice of goal
outside these neighborhoods is a
separate agreement-design question.
