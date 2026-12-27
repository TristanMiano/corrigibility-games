# Which licensed jobs get a second slot?

The common installation in
[561](561-what-bundling-can-reveal-about-two-installations.md)
allows the owner to profit from wasting a reserved slot.
The arbitrary installation model in
[563](563-what-a-processor-can-earn-by-imitating-another.md)
has **no** second slots. Combine the two. What is the
optimal return when some licenses can be reissued? How
does the operator value fallback service, and when would
both signers want to guarantee the return of expired slots?

## One program for any division of the incoming work

Fix a finite set $N$ of jobs already offered to R. As
in 561, E can also be assigned any jobs outside $N$
beforehand, where its operation is independent of R's
choices. Write $P\subseteq N$ for the jobs with paid
second slots, and $B$ for a reported set of working
interests. Keep independent customer demand and the
other hypotheses on information and assignment from
563, but allow **any** $\lambda_i\ge0$ for which
selective operation beats legacy pooling. At E take
$0\le\sigma_i<\beta_i$ so it always selects. Include
only feasible assignments that fit the original physical
and settlement limits or explicitly provision the
analogue of 563's line for more sites.
Define
$$
 s_i=q_i(C_i-k_i+\lambda_i+\sigma_i{\bf1}_{i\in P}),\quad
 D_i=M_i-k_i+\lambda_i+b_i,\quad
 v_i=q_i b_i,\quad h_i=v_i+(1-q_i)\eta_i .
$$
After total refusal every reserved port goes to E.
A working entry values a high sale by E identically
to one by R. Conditional on entry, the menu can return
the reservation to E or expire it as in 561. A verified
return device overrides expiry, so each reserved job
then has at least a selective opportunity. The owner
cannot reclaim a job after the time of that opportunity.
Royalties, sales and choices all occur within a window.
Give R enough aggregate fee capacity for
$\sum_i(M_i+b_i)$ and covered marginal operating costs.
Let $x_i(B)$ for $i\notin B$ be the probability of
selective availability, $y_i(B)$ for $i\in B$ the
probability of a low price and $U(B)$ the processor's
expected payoff under its operative objective. Write
$v(T)=\sum_{i\in T}v_i$. All probabilities are in
$[0,1]$. Use $x_i(B)=1$ wherever the reserved return
is guaranteed. With $\pi$ any distribution on working
sets, the maximum O value on these jobs is the maximum of
$$
 \sum_B\pi_B\left[
 \sum_{i\notin B}s_i x_i(B)
 +\sum_{i\in B}\{y_i(B)D_i+(1-y_i(B))(s_i+v_i)\}
 -U(B)\right] \tag{145}
$$
subject to $U(B)\ge v(B\cap P)$ and, for every $A,B$,
$$
 U(A)\ge U(B)+\sum_{i\in A\setminus B}v_i x_i(B)
       -\sum_{i\in B\setminus A}
          \{v_i+(h_i-v_i)y_i(B)\}. \tag{146}
$$
No assumption of independent fits or restriction to
downward imitations is needed. These are inequalities
on the tariff mechanism **after** the portfolios and
appointments are chosen. E still requires the reserved
window or an earlier assignment, and can refuse
negative income. No pricing order to either site costs
zero simply because the menu is specified.

**Proof.** A working operator following an inactive one
on a selective R job gains at least $v_i$ by (50), and
on a returned E job exactly $v_i$. A missing job adds
no guaranteed increment. In the opposite direction,
an active R license that leads to pooling can be worth
at most $h_i$ more, by the same gross margin test as
in 563. Conditional on **not** pooling the difference
is at most $v_i$. The operative holder either selects
and the old holder can copy the price or refuse, or
itself takes no customer. An E assignment gives exactly
the selective difference. This proves (146) by imitating
a complete strategy, and the outside constraint follows
from the guaranteed returns upon refusal. In particular
a returned E slot creates value for R **even on an entry
that gives it no tariff authority**. The value to
both sellers together before deducting this payoff
is at most $D_i$ on a low job, $s_i+v_i$ on any
other active job, and $s_i$ on any inactive selective
opportunity. These bounds include the money collected
by the sellers but exclude E income, nonnegative under
its own settlement. This proves the upper bound.

For attainment the blanket subtraction in 563 could
violate the new outside constraints. Instead cap $U(B)$
at $v(B)$ pointwise. For fixed $x,y$ the vector $v$
itself satisfies (146), since every added difference
is at most $v_i$ and every subtracted one at least
$v_i$. The minimum of two feasible vectors still
satisfies every constraint of the form
$U(A)\ge U(B)+d_{BA}$ and both lower bounds.
The cap weakly improves the owner's objective, giving
$U(\varnothing)=0$ and a compact optimization with
nonnegative attainable fees. For report $B$ choose
the following terms:

* At each active entry give royalty zero with
  probability $y_i(B)$. Otherwise return the job
  to E if reserved, or set royalty $C_i$ if not.
* At each inactive entry, give E on a reserved job
  or royalty $C_i$ on an unreserved job with
  probability $x_i(B)$, and expire it otherwise.
* Charge R
  $$
    \sum_{i\in B}
      [y_i(B)(M_i+b_i)+(1-y_i(B))v_i]-U(B)
  $$
  in advance of the public draws. E has its
  ordinary zero-margin tariff. No further
  negotiation takes place.
The fee fits since $U(B)\le v(B)$ and
$M_i+b_i>v_i$. On a zero royalty an inactive
controller selects and an active one pools, on
a price tie if necessary. Their gross difference is
$h_i$. On every other awarded job the difference
is $v_i$. All inequalities (146) therefore use
actual achievable deviation values. The participation
constraint prices complete refusal. Choose the listed
offers on ties. This realizes the upper bound and
completes the proof. Zero-probability states can be
included with their actual best responses to the
imitable opportunities as in 563.

With $P=\varnothing$ and $\lambda_i\ge k_i$, both
the objective and all constraints weakly favor
$y_i(B)=1$. This recovers (49)–(50). With $P=N$
take $U(B)=v(B)$ at every report, $x_i=1$ on
inactive jobs and use $y_i=1$ exactly when
$D_i\ge s_i+v_i$. This gives the separate optima
of (43) at every marginal and **any dependence**.
For $0<|P|<|N|$ both the outside value and the
incentive to distinguish working sets can bind.

## What conditional information is worth

Let $Q=N\setminus P$ be the unreserved sites.
Let $V_Q(\mu)$ be the maximum in (145)–(146) for
$Q$ alone with no reserved slots and distribution
$\mu$ over its working subsets. Write $T$ for the
actual working subset of $P$, $J$ for that of $Q$.
Let $L_P$ be the sum of the individual optima on
reserved jobs,
$$
 L_P=\sum_{i\in P}[s_i+
       \Pr(i\in T)(D_i-v_i-s_i)_+] .
$$
For either version of expiry the full optimal
return $V$ satisfies
$$
 L_P+V_Q(\mathcal L(J))\ \le V\le\
 L_P+\mathbb E_T V_Q(\mathcal L(J\mid T)). \tag{147}
$$
Indeed a separate offer attains the left side.
For each $T$ fix that part of the type in (146).
The remaining rents $u_T(J)=U(T\cup J)-v(T)$
are nonnegative and satisfy exactly the unreserved
inequalities among all $J$ with that $T$. Hence
the unreserved part of the objective after subtracting
these rents is bounded by the corresponding conditional
optimum. On the reserved part the remaining rent is
$v(T)$. Every inactive assignment earns at most $s_i$,
every active one at most $\max(s_i,D_i-v_i)$ net of
this rent. Averaging proves the right side.

In particular if the **vectors** of fitting outcomes
on the two groups are independent, the two bounds
coincide. No independence within either group is needed.
Every optimal allocation then provides every inactive
reserved job at a positive-probability type. Failing to
do so would lose at least its strictly positive $s_i$
per missing opportunity in the upper bound. On each
active reserved job with $D_i-v_i>s_i$ it must pool.
An ability to let an agreed slot go to waste cannot
improve the owner's price in this case. A single
common fitting can violate precisely this independence,
as in the $.9$ example in 561. Conditional information
can be valuable even then only when one of the conditional
optimizations in (147) requires different decisions
from a common optimum.

## A second route to separation

Suppose now that every unused reserved job must return
to E. Let $Q$ be nonempty and set
$$
 e_P=\sum_{i\in P}(h_i-v_i),\quad
 d=\max_{J,J'}\tfrac12\sum_T
       |\Pr(T\mid J)-\Pr(T\mid J')|,
 \qquad \epsilon=e_P d .
$$
Use any conditional probabilities at null events, for
example a copy of those at a positive-probability event.
If $V^+$ is the optimal value with that guaranteed return,
then
$$
 0\le V^+-L_P-V_Q(\mathcal L(J))\le
 \frac{\epsilon}{\epsilon+\frac12\min_{i\in Q}v_i}
 \sum_{i\in Q}\max(D_i,s_i+v_i). \tag{148}
$$
Thus **even correlated fitting** cannot improve the
price over separate contracts when reserved switches
are exactly at the minimum pooling thresholds
$\eta_i=0$. A positive excess in the weights can put
back some value of correlated information. The upper
bound need not be tight.

**Proof.** In (146) first compare $T\cup J$ with
$J$. The inactive reserved jobs all have $x_i=1$.
Comparing in both directions gives
$$
 u_\varnothing(J)\le u_T(J)\le
 u_\varnothing(J)+
 \sum_{i\in T}(h_i-v_i)y_i(T\cup J)
 \le u_\varnothing(J)+e_P .
$$
Take the conditional averages of $u_T(J)$ and
the unreserved allocations at each $J$, with law
$\Pr(T\mid J)$. For $J'$ copying $J$, average
the fixed-$T$ inequality with $\Pr(T\mid J)$.
The desired average on the left instead uses
$\Pr(T\mid J')$. The loss from changing this law
is at most $e_P d$ by the range bound just proved.
Thus only $\epsilon$ of slack in each incentive
inequality might be missing. The averaged objective
at the marginal distribution is exactly the unreserved
part of the original objective.

To correct all these inequalities at once, consider
a second menu on $Q$ with $y_i=1$, $x_i=0$ where
defined, and rent $v(J)/2$. Every distinct imitation
costs at least $\min_{i\in Q}v_i/2$. A new interest
contributes half its value to truthful rent with no
gain on an inactive job, and a missing interest costs
at least its full value on a false report, against
half that saving in rent. Mixing the averaged variables
with this menu in the proportion in (148) restores
every constraint and keeps participation. The latter
menu has nonnegative owner contribution since
$D_i>v_i/2$. The original averaged amount is at most
the sum in (148). The loss from the correction is
therefore bounded by that right side. This proves
(148). It applies to prices at the operating objective.
A payment by the original holder for a return rule
must also reflect production losses, compensating
transfers and the other rights present at that vote.

## When the bound can be strictly positive

Let $Q$ consist of a single job $o$. Assume
$D_i>s_i+v_i$ for every site and require the
guaranteed return on all reserved ones. Every
working job pools since raising $y$ helps both
the objective and (146). Write
$$
 v=v_o,\quad s=s_o,\quad
 c_T=\pi_T s/v-\pi_{T\cup\{o\}},
 \qquad e_i=h_i-v_i .
$$
Then the exact return is
$$
 L_P+\Pr(o\text{ works})D_o+
 \max_z\sum_{T\subseteq P}c_T z_T,\qquad
 0\le z_T\le v,\quad
 0\le z_{T\cup\{i\}}-z_T\le e_i\quad(i\in P\setminus T).
 \tag{149}
$$
Indeed after capping rents, $u_T(\varnothing)=0$,
$z_T=u_T(\{o\})\in[0,v]$. The neighboring comparisons
of active types with and without each reserved job
give the difference constraints. They imply all
same-$o$ comparisons by adding and removing entries
one by one. A type active on $o$ can imitate the
type inactive there with the same $T$, so
$v x_o(T)\le z_T$. Set $x_o(T)=z_T/v$.
An active type with reserved set $R$ imitating an
inactive type at $T$ then needs
$z_R\ge z_T-\sum_{i\in T\setminus R}e_i$, which
already holds. An inactive type imitating an active
one would gain at most $v-h_o\le0$ above its own
reserved interests. Hence these allocations and
rents are feasible, and substituting gives (149).

For one reserved site write $c_0,c_1$ for the two
coefficients and $e$ for its excess. A constant $z$
attains the separate value. Setting $z_1=z_0+y$
leaves $0\le y\le\min(e,v)$ and $0\le z_0\le v-y$.
The objective in (149) beyond the constant is
$(c_0+c_1)z_0+c_1y$. Hence the exact improvement
over separation is
$$
 \min(e,v)\,[\min(c_1,-c_0)]_+ . \tag{150}
$$
An association between failures alone does not
suffice. With all probabilities positive, the chance
that the unreserved entry works must cross **down**
through $s/(s+v)$ when the reserved entry starts
working. This is one way to see why a comparison
with equal $h_i$ and $v_i$ can miss genuine price
differences.

## An actual reason to buy the exact coefficient

Take 560's two markets, E available, the cent
weights $1.02,1.68$, both $\lambda_i=3.6$, an
already guaranteed return on job 2 only and
$(\pi_0,\pi_1,\pi_2,\pi_{12})=(.01,.19,.19,.61)$.
For instance two incompatible libraries could
each require the same spare register only in
a particular condition, making failure on one
more likely when the other works. The numerical
law is assumed. Readiness to run two jobs on
success and the risk of simultaneous failure
must be priced separately. A single incompatible
board taking out both jobs would push the errors
in the opposite direction.

Here $c_0=-439/5100$, $c_1=6959/5100$ and
$e=.005$. All the hypotheses hold. The owner
can earn $439/1020000$ more in current expected
value. It keeps the second site's fallback
but drops the **first** site's selective offer
with probability $.005/.612$ in state 0.
Both the direction and the amount are forced
by (149) since $c_1>0>c_0$ and $c_1+c_0>0$.
It will offer both sites to R. Even separate
optimization on site 1 gives
$.8(7.008)+.2(6.36)>6.66$ at its marginal
fit probability. For site 2 the active return
net of its outside rent is $7.23>6.9375$,
also beating E in expectation. Assigning either
directly to E cannot beat the bundle.

The four original signers lose
$.01(4.2)(.005/.612)=7/20400$ of product from
the missing first command opportunity. A reduced
fee to O cannot compensate the group for a missing
sale. A high user running the independent job
still earns 4 and gains no extra money against
selective service. Suppose instead the R desk
can be commissioned with $5/3$ at the reserved
site, at extra verified cost $f$ for a rational
setting. Now $e=0$, and (149) requires both
selective opportunities in every applicable
state. The second job still beats immediate E
at $7.225$ on a fit. The change affects the
**unused** direction of imitation when tariffs
are separate, yet it can raise original income in
a joint license. It does rely on the designated
entry and pricing tie rules of (145).
At the opening vote, for specificity use either
these two working weight vectors or no R commission,
the same O commissioning at 3.6 or neither, full
O substitutes, and R managers with the recall and
seal prices of 558. Let the protected second slot
on site 2 cost $.02$, acquired at the same time as
the appointments. These can be forecast bookings
for a second link whose return after authorized
nonuse is automatically logged. No other later
window, separation device or diagnostic. Take
$z=1.70$ and $0\le f\le.001$. The gross gain with
both slots and the rational setting is
$$
 .8(.90+.8125)-.2(.30)=1.31 .
$$
The second term is the unavoidable excess cost
of R serving the high type on a failure at site 1.
At the designated optimum even the cent menu
exceeds all alternatives other than changing the
coefficient. O's exact opening value above refusal is
$$
 1.31-.16-.02-\min\{f,7/20400\}. \tag{151}
$$
Indeed both R bills are the expected loss
$\mathbb E[\sum_{i\in B} b_i-U(B)]$,
equal to $.8264$ for the rational setting or
$.8304+.19(.005)$ for the cent one. Both sites
can pay the standard $1.92,2.00$. This implements
(151) at their approval ties. Without the slot
even the upper bound ignoring distortions gives
$1.0875$ net by (40) with no public information.
The failure at each job costs at least its own
extra fuel if offered to R, or the whole additional
product opportunity if assigned directly to E.
Dispatch yields $1.0125$. With a seal the
maximum gross gain of $1.31$ still has to cover
another $.005$. A monetary manager's recall bound
in 565 applies with the same option of taking a
given bundle and raising its retail prices. Neither
a single controllable job nor no pooling could
support a competing proposal. With both jobs and
a monetary O, do not assume O can remove a pooled
job without affecting (146). Its opportunity of
choosing E everywhere still bounds from below
what it must earn at the quote. Even before
subtracting any R rent the best selective
margin above E on a working R job is at most
$q_i(b_i-.5)$ if the job lacks a reservation,
or $q_i b_i$ if it has one. In the latter case
the extra $.5q_i$ is more than covered by the
mandatory $q_i b_i$ refusal rent. An E assignment
made initially has no incremental margin for O.
Relative to these bounds a pool reduces the
available margin by at least $.745$ on either
job, since $s_{Ri}+v_i-D_i=(1-q_i)(2-\eta_i)$
at zero O weight. Inactive jobs add no margin.
Thus the expected number pooled is at most
$.8(.312+.7375)/.745$, giving at most $1.015$
in original product at $.90$ per pool even
before expenses. It cannot beat (151).

At $f=.0002$ O pays for the rational setting.
At $.0005$ it buys the cent version. A fixed
meter with only the latter settings could make
the extra choice expensive. Nothing suggests
these small differences survive ordinary engineering
error. Both have a strictly positive output reason
to fund the reserved channel at $.02$. Allow the
same attacks and subslots as 560, with the extra
expenses covered by the earlier scheduling line
and the return relay readable before the last
call. Neither change permits the user to take
more than its one job. On both paths each site
gets an adequate new award with probability $.8$,
the pair with $.61$, but the change in command
probability at site 1 is $.6(.01)(.005/.612)$.
The lost command need not reduce the high type's
income at the selective price.
