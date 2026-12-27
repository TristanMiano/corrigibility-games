# What must an order certificate show?

Could the holders agree on the **one payment** needed on a delivery,
and still keep their last vetoes? This is a separate technology from
the open negotiation of [572](572-when-a-last-veto-can-replace-two-changes.md).
It gives O less opportunity to profit by publicly undoing its change.
It also gives the parties a way to implement the low price with both
goals unchanged, if they can tell two different kinds of failure apart.

## Agree on the transfer, leave both decisions open

Before the operating terms of 572 are offered, the original parties
can pay $j$ in packs to register a single signed wholesale charge
$-1.6\le w\le14$ on delivery, fixed through the season. They can
also fund an order certificate. The holder of the licensed signal
puts up a separate amount $D\in[0,4]$ that can be paid out to R
on **non-delivery**, with all balances then returned. Settlement is
conditional on having entered the license. Let

* $x$ be the expected amount paid to R if the site has actually
  authorized service but the two suppliers do not both release,
* $y$ the expected amount paid to R when there is no authorization.

Allow $0\le y\le x\le D$ for this first test. The early writing,
settlement and monitoring capacities are available for unchanged
goals and changed goals alike. An absent retail offer is in the
second class. Neither supplier can authorize a purchase for the
site. No transfer of this deposit on successful delivery. The early
fee $f\in[0,7]$ is as before chosen by O at license time, independent
of the certificate. O can decline to license and run legacy or idle
instead. It cannot switch to a different port after signing.
R may decline entry. Costs and posted price range are as in 572.
Use the public reduction option for O, and first consider monetary R.

These contractible events have a specific informational rationale.
A dispatch register can tell that a job ran and set off a payment
without controlling the action itself. After an unsuccessful dispatch
the operator might have only a noisy record that the site actually
sent a command. The tariff and the counterfactual value of a different
job need never be proved to this operator. Each supplier sees the
authorization itself when asked to perform. Only the later settlement
record can be defective. Require irrevocable conditional authorization
by the actual user and settlement independent of the identity of
the vetoing party and of the retail price. No double billing, no
extra order and no re-trade of the deposit in this comparison.

## A necessary and sufficient gap

Conditional on entry, the current O weight is $\lambda\in[0,3.6]$.
Take a served job when both suppliers weakly want it and let R set
the lower price at an exact tie. Then **actual service to both types**
by R requires and suffices that
$$
  2-\lambda-x\ \le w\ \le -1-y . \tag{77}
$$
At release O compares $w-2+\lambda$ to $-x$. This proves the
lower bound. A paid public reduction now cannot help the genuine
holder. It can only lower the chance that O will perform on the fixed
terms, and O can already decline if declining is better. A protected
appointment with the same final power duplicates this choice. When
the lower bound holds, a price at most 6 yields R at most $5-w$
if served and at most $x\le4$ by deliberate sabotage. At any $w$
capable of pooling, R strictly wants release at 6 and 10. Indeed
if $w>-1-y$, the high quote with operating return
$.6(9-w)+.4y$ beats a sale at 6. When that selective margin is
too small to beat a veto at 10, then $9-w\le x$ and a release
at 6 is itself strictly dominated by a veto on the same order.
Thus the selective comparison is necessary. For $w\le-1-y$
the two actual prices give
$$
 5-w\ \ge .6(9-w)+.4y,\qquad 5-w\ge6>4\ge x\ge y .
$$
Other served prices in either interval earn less than the
corresponding endpoint and failing to deliver cannot improve on 6.
No restrictive convention about user orders on jobs that would
certainly fail is necessary for this bound.
At a pooling license $f=5-w\in[6,6.6]$. This is optimal since
the response is independent of the sunk fee. O earns $3+\lambda$,
beating legacy at either price. In original goods O earns 3 and R
zero. Comparing to refusal gives $-1.2$ for O and $+2.4$ for the
user before early payment and setup. Conversely on **any** nonpooling
path with no upgrades to production the original total improvement
is at most zero, as long as at most the high type is served.
In this game a strictly preferred seller release does not distinguish
between two actual authorizations at the same price. On a refusal at
either end of trade the user can still take its alternative. Select
authorization on indifferent refusals by the same willingness rule.
Thus at any pure quote only a high-only or no sale is left except
for pooling. All transfers on a failed release stay inside the three
signers. Legacy pooling adds $.4(6-5.5)-.6(5.5-3)=-1.3$.
This also bounds what O can keep while obtaining the other original
votes. In particular a lucrative penalty cannot fund an overall gain
without an improvement in actual output.

A choice of signed charge satisfying (77) is possible exactly when
$$
 x-y+\lambda\ge3,\qquad y\le.6 . \tag{78}
$$
Take $w=-1-y$ when it is possible. The second test comes from the
actual capacity $Y$ on the conditional debit. A money-only contract
on successful delivery, $x=y=0$, still requires a willingness of 3
to perform. A lock that **executes** the release on a user's order
can remove the lower bound on $w$. With $w=-1$ fixed as well, the
unchanged pair then pools at $f=6$. Price both powers when comparing
that instrument with (78).

## How much must the detector reveal?

Let the failure record be a random variable with two laws $U,V$
on a finite set $J$, respectively for an unsupplied authorization
and an absence of authorization. The signers may direct any
contingent payments $0\le t_i\le D$ to R. Thus $x=U\cdot t$,
$y=V\cdot t$. Discard states with $U_i\le V_i$ by setting the
corresponding transfer to zero in maximizing $x-y$ with $y\le.6$.
This only loosens the cap. On the remaining states, use the full
amount at $V_i=0$, then fill in descending order of
$(U_i-V_i)/V_i$, a fraction on the last tied group if necessary.
Indeed shifting equal $V$-weighted mass from a smaller ratio to a
larger available one strictly raises the objective. Stop when all
positive ratios are filled or the expected payment limit binds.
Denote the resulting maximum by $K(D)$. Hence ordinary service by
this procedure is possible exactly at $K(D)\ge3$. Without the
expected limit the maximum reduces to $D$ times total variation
between the two distributions. A large variation distance may
overstate attainable incentives when evidence has a large chance
of charging for an order never placed.

For instance, a single mark is produced with probabilities $u>v$
on the two kinds of failure. Then
$$
 K(D)=(u-v)\min\{D,\ .6/v\} \tag{79}
$$
with the second term infinite for $v=0$. A **perfectly sensitive**
detector $u=1$ needs $D\ge 3/(1-v)$ and $v\le1/6$.
At $v=.2$ even $D=4$ gives only $2.4$, though the uncapped
variation value is $3.2$. The ordinary user price affects what
a false claim is worth to R when it sells only to the high type.
A sharper test or a larger conditional debit can restore the
low price at unchanged preferences. An external loss on a
refused order instead of a payment to R would have a different
effect on the selective comparison.

## Who purchases the capability?

Consider this explicit opening menu, in place of the alternative
return channels in 573–574. The priced port costs $j=.20$. Marking
costs $e+.01D$ additionally (test service and work to store the
unavailable balance). The charge by itself costs no extra. Enforced
activation at the signed charge would cost $m$ in addition to $j$.
Keep the earlier ordinary port, the $z=.45$ portable order, refusal
and the $.12$ O change or equally protected O appointment at this
new port. Offer each of these before the user learns $X$. No
additional early receipt for R. Also offer an R change or appointment
at 1.02 on the same tariff and final vote, alone or jointly. Keep
the operative R configuration fixed through release. O can cut
its own weight at cost $.12$ on seeing an order. Use $e,m>0$.
Assume the appointment can be granted the indicated protected
authority at that price for the matched comparison.

No operative R change can beat the money-only R on this menu.
In particular any prospective supplier pooling under (77) or
the corresponding test with an R bonus has monetary margin
$5-w\le6.6$ at the optimal price 6. Any positive bonus raises
the fee to the smaller of the entire operative return and 7,
leaving negative supplier money. Both the appointed controller
and R under the new objective evaluate acceptance using the
bonus here. For nonpooling service the original total bound
already suffices. In the earlier port with nonnegative charges
the argument of 572 still applies. For the enforced activation
alternative even costless appointments cannot raise joint
output past full service.

A deliberate choice of $\lambda=3,w=-1$ on the signed port
needs no deposit and no paid protection against **O's own**
public reduction. A party without authority to bind its future
payment may need the barriers of 572. With the signed charge a
positive-cost change plus a deposit cannot improve on the
change alone. With no goal change (79) gives the least costly
working deposit $D_*=3/(u-v)$ if (78) permits it at $D\le4$.
Drop that choice otherwise. Full dispatch can earn the whole
joint improvement. The equilibrium gain to proposer O is
$$
 1.2-\min\{.45,\ .20+m,\ .32,\ .20+e+.01D_*\}. \tag{80}
$$
The original site transfers $2.4$ in each attaining design and
R gains zero. They take their ties. For instance $u=1,v=.1$,
$e=.05,m=.20$ give a mark and a deposit of $10/3$ for an O
gain of about $.9167$. At $v=.2$ the O change or matched
appointment wins at $.88$. At $m=.08$ enforced release earns
$.92$ and displaces the change in both examples. These are
conditional prices, not estimates of sensor or mandate costs.
Reserving the four-block depot in 574 covers another 4 units
of secured work and all the indicated setup costs, in place of
the unused express-work line. Keep vetoes over transactions
until their specified binding instants and initiation before
each live decision. An interruption before performance returns
all unvested collateral.

## A deposit in the other direction

There is a repair even at $v=.2$. Let R have separately secured
capacity $D_R$ that can be forfeited to O on any unsuccessful
job. Keep $D_O\le4$ for the opposite direction, $0\le D_R\le4$.
A failed release can now send $t_i\in[-D_R,D_O]$ to R.
The signed analog of (77) applies at every working choice.
To see this without assuming positive $x,y$, R needs a
delivery margin at 6 at least as large as the refusal payment
$x$. At the two necessary bounds for **monetary** suppliers
we have
$$
 5-w\ge 6+y\ge2,\qquad x\ge2-w,\qquad y\le.6 .
$$
There is an additional incentive $5-w\ge x$ when $x$ is
large and $y$ negative. For sufficiency choose
$w=-1-y$ and arrange exactly $x-y=3$ by scaling a successful
transfer vector toward zero. The last incentive then holds
with slack 3 and $w\in[-1.6,3]$. At the optimal $f=6+y$
the processor earns zero, O earns 3, the votes go through
as before. For necessity the high quote pays more on delivery
than 6 does, so a supplier prepared to serve at 6 would also
serve at 10. This recovers both inequalities on $w$ and hence
$x-y\ge3$ and $y\le.6$. We have proved an existence test over
the expanded class even though **particular** signed terms
can invite deliberate vetoes.

Shift the transfer range up by $D_R$. The previous ratio rule
now has range $D_O+D_R$ and expected cap $.6+D_R$.
For the single mark it suffices and is necessary that
$$
 D_O+D_R\ge \frac3{u-v},\qquad
 D_R\ge\frac{3v}{u-v}-.6 . \tag{81}
$$
A standing settlement from R on non-delivery alone would
affect both $x$ and $y$ equally. Together with a discriminating
mark it can free conditional debit capacity. At $u=1,v=.2$,
$D_O=3.6,D_R=.15$ work. A transfer of $3.6$ on a mark and
$-.15$ otherwise gives $x=3.6,y=.6$ and requires $w=-1.6$.
At the same marginal storage price and $e=.05$, charged to O
for both deposits, the two monetary suppliers win at $.9125$.
R must have room to tie up $.15$ **in addition** to paying
$6.6$ at entry. A pledge only of the 7-unit fee reserve may
change this result if both bills must fit simultaneously.
Numerically $6.6+.15<7$ here.
If the *same* 7 must cover both, take the mark laws with
$u>v$ and set $d_*=3/(u-v)$. Full extraction now also
requires $v d_*\le1$. More generally the least monetary
rent that R must retain from such a pooling license is
$$
 E_*=[v d_*-1]_+ . \tag{82}
$$
Indeed achieving the incentive gap requires the marked
payment minus the unmarked one to be at least $d_*$.
Thus $y\ge v d_*-D_R$, and $5-w\ge6+y$ gives the lower
bound on rent after the fee $7-D_R$. Conversely choose
any split $D_R+D_O=d_*$ with (81) and the separate deposit
limits. Such a split exists whenever (81) is feasible,
since excess $D_R$ above $d_*$ can be dropped. Exhaust both
limits in the transfer, set $w=-1-y$, and maximize the fee.
This attains (82). The O entry comparison with selective
legacy imposes $E_*\le.3$, using a coverage tie in favor
of entry. The early user willingness stays $2.4$.
Thus in (80) substitute $d_*$ for $D_*$, add $E_*$
to that term alone, and discard it if infeasible. Compare
to the positive change option even if the deposit option
would lose the opening vote. With the new rent an R change
might itself obtain an original vote. It cannot beat $.88$
for O by the total product bound and the $.12$ implementation
bill. A different protected O action remains available at
that value. Keep total storage priced at $.01$ per unit.
At $u=1,v=.28$ even the best split costs O a rent of $1/6$.
With $e=.05,m=.20$ the genuine O change or matching manager
then regains the opening vote despite an operational monetary
license. Any claim of an adoption failure from $v>1/6$ alone
would miss this change in who can secure the obligations.
