# The price interval for random reopening

For the construction option in
[861](861-reopening-an-excluded-setting-at-any-date.md) define the two
strictly positive prices

$$
 \begin{aligned}
   k_-&=G_1^B-C(bv-1/2)=C(b-1+t),\\
   k_+&=G_1^B-C(b-1/2)
                     =k_-+Cb(v-1)>k_- .
 \end{aligned}                                                  \tag{260}
$$

The equalities follow directly from
(256). There is an equilibrium with
no exercise at zero and exercise at
one according to

$$
 \begin{array}{c|cc}
   &\rho& G_0\\ \hline
  0\le k\le k_-&1&G_0^B-\theta k\\
  k_-< k< k_+&D=(1/2+(G_1^B-k)/C)/b
       &C[1/2-(1-b)D]\\
  k\ge k_+&0&C(b-1/2).
 \end{array}                                                     \tag{261}
$$

In the middle row solve for $\rho$
from (257), uniquely in $(0,1)$.
All prices and premiums here are
in private goods measured at the
holder's current date. All signed
payments, production and goal changes
are as in 861.

## Verification when the change is certain after reaching one

For $\rho=1$, $V_i=V_i^B$ at
$i=0,1$. At one the controller
expands, giving $J_1=J_1^B-k$.
From zero the same first transition
as in the broad market is available,
so (258) at zero gives
$J_0=J_0^B-\theta k$. This is at
least as good as immediate expansion,
strictly so at $k>0$.

The threshold from zero in the
protected negotiations is
$\tau=t+(1-\theta)k/v$ since the
intercept at one falls by $k$ and
that at zero by only $\theta k$.
At $k=k_-$ it equals $1-1/(2v)$ by
(260). Throughout this interval
$1/2\le t\le\tau<b$ by (255), so
the sign choices are strictly optimal
including after a failure to exercise
at one. At either weight an unpaid
change before the next fitting slot
strictly loses.

At one the payoff of foregoing expansion
for this site is the right side of
(258) with $i=1$ and these actual
next forecasts. Compared to $J_1^B$
it loses

$$
      \tfrac\delta2[v(b-1+t)+(1+\theta)k].
$$

On a positive sign it has to forgo
a change to two, losing $v(b-1+t)$
in the next joint continuation, and
will need to pay $k$ starting from one.
On the negative sign it continues
from zero with a loss of $\theta k$.
The price comparison with $J_1^B-k$
thus selects expansion exactly for
$k\le\delta v(b-1+t)/(2(1-\theta))
=k_-$, allowing a tie at the endpoint.
At that endpoint both wait equations
hold and $G_0^B-\theta k_-
=C[1/2-(1-b)v]$ by (259).

## Verification of the other two regions

Where both holders are willing to
wait, use (259). At one the value
of expansion is $J_f(1)+G_1^B-k$.
Equating it to the value of waiting
gives $D$ in (261), ranging from $v$
to one as $k$ increases. Thus every
interior lottery used by the controller
is voluntary. It can be implemented
by a public draw before the demand,
with actual installation in the
selected branch. The **new** customer
observes whether the expansion has
happened before choosing how to respond.
For $k\ge k_+$ set $D=1$. Expansion
then earns weakly less, strictly less
above that boundary. At zero the
advantage of waiting is already
$(1-\theta)k_->0$ at $k_-$.
It cannot decrease as $k$ goes up,
since $G_0$ in the remaining two rows
is nondecreasing and the immediate
expansion option falls. This verifies
the fitting comparisons at both weights.

There are two different private
revision tests. At the end of a site
a switch intended to trigger construction
at the next site cannot pay, by
$0<\tau<1$ for the actual continuation
values. If that same rewrite is
available just **after** a decision
to wait but **before** the sign is
observed, use instead the service
and value conditional on waiting.
Their differences between one and
zero are $1$ and $1/2+V_0$ respectively,
and conditional service from zero
is $V_0$. These facts follow by the
order and next-weight choices and
subtraction of (258)'s two right
sides even when exercise at one is
strictly better. Hence the gap from
immediate private rewriting is $1/2$
at either weight after waiting.
After expansion (236) applies in
the larger menu. Rewriting to induce
a different choice at the fitting
gate is likewise dominated by making
that choice directly with the current
weight. This checks the distinction
between the operative utility, the
timing of the gate, and its consequences
for information at the negotiation.
Prices and private incomes are genuine
bounded forecasts by iteration of
these equations, with the one-time
cost deducted when paid. The previous
combat, current-order and truncation
comparisons still apply.

## Purchase of a barrier in anticipation

At $0<k\le k_-$ a protected founder
loses $\theta k$ relative to an
already broad device, even in a case
where the permanent barrier would
have helped under (254). At $k\ge k_+$
the earlier full-protection comparison
is recovered. When $b<b_{\rm widen}$
the intermediate row is strictly
increasing in $k$, so there is a
unique strictly positive crossing
of the broad prior value, at

$$
             k_0=k_-+\theta k_-\, b/(1-b).                    \tag{262}
$$

Indeed the slope of the premium in
that interval is $(1-b)/b$. At
$b\ge b_{\rm widen}$ no positive
price for protection is justified
against broad access in this equilibrium.
For $b=2/3,\delta=1/2$, the three
prices $k_-,k_0,k_+$ are respectively
$7/60,7/36,41/180$. At $k=1/5$
the equilibrium has a strict gain
of $1/360$ for the protected option
over already broad access. A barrier
with this bypass cost and a smaller
purchase premium can be bought deliberately
if such goods are available. For example,
a seal can require the use of a
replacement assembly worth $1/5$
out of the later private stores,
and cost $1/500$ to fit initially.
The founder can verify and buy it
at departure.

Despite this **strict** purchase,
the original protection at that price
is removed eventually almost surely.
While protected, each positive demand
sets up another opportunity to remove
it from state one and $\rho>0$ there.
The conditional chance of exercise
within two successive sites is bounded
below by $\rho/2$ independently of
the current protected weight. Thus the
eventual frequency of actual changes
is $2/3$, the broad value. Only at
and above the upper price, with the
specified tie selection, is the lower
frequency $1/2$ sustained forever.
The result prices a deliberate delay
in acquiring an ability the founder
would have declined permanently. The
possibility of later expenditure by
the successor can be part of a
voluntarily chosen arrangement.
