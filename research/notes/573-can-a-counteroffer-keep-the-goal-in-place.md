# Can a counteroffer keep the goal in place?

The [last vote](572-when-a-last-veto-can-replace-two-changes.md)
put the processor R in charge of naming one settlement. Opening
a reply may seem to reduce the value of an O change, because the
owner can now hold out for more. It can also make an otherwise
attractive public withdrawal unnecessary. Determine both awards
and incentives before deciding who buys time for a reply.

## A conditional last chance

At the release meeting, after user authorization and any public
O visit, R offers a signed transfer $w$ to O. If O rejects, a
reply slot is available with probability $\alpha\in[0,1)$.
If it opens O names the last signed transfer and R accepts or
rejects. Otherwise there is no sale and neither commercial party
receives anything more. One example is a timing risk from the
next transmission cycle. A reply still fits only if a return
line clears before expiry. No party knows this draw until after
rejecting. With a funded line its probability is known to all.
No fresh user price, no extra change opportunity in the reply
slot. The original price authorizes only actual delivery and both
sellers retain the same veto. On any reply that fails the user
takes its alternative. All ground-level costs and authorities
other than the specified responses are as in 572.

First use stable known weights $l,b$, $Y\ge1.6$,
$0\le l\le3.6$, and $0\le b\le1.02$. Use weak acceptance
at an exact offer tie. Let the buyer's posted price be $P$
and put
$$
 Z(P,l,b)=P-3+l+b .
$$
For $Z\ge0$ the best counteroffer is $w=P-1+b$, leaving R
zero on the authorized job. It meets O's lower payment bound
whenever $2-l$ does, since the difference is $Z$. Thus O can
get $\alpha Z$ by rejecting. R's best accepted offer is
$$
 w_*=2-l+\alpha Z . \tag{68}
$$
It gives R $(1-\alpha)Z$, whereas it gets zero upon rejection.
For $Z<0$ there is no mutually acceptable activation on either
turn. At $Z=0$ choose delivery. There is no positive-probability
rejection needed to secure the reply value. These values presume
the decision maker initiating a reply is the O holder whose
current interest in the job is $l$.
If R has no use interest, the reply reduces every commercial
margin to the **same fraction** of the one in 572. For fixed $l$
optimal pooling still requires $l\ge3$. With the cap 7 the
entry fee can extract $(1-\alpha)$ times the maximized full
current return
$$
 M(l)=\max\{3+l,\ .6(7+l)\}.
$$
O receives $\alpha M(l)$ at release in current value on average,
hence $M(l)$ across both stages. Monetary R earns zero net and
O still receives 3 in money on a pooled sale, $4.2$ on an
unmodified selective one. There is no transfer into the R
entry facility required. A price reservation bound on the
entry fee could change this cancellation at the total-price
stage even if the same retail prices were chosen.

## Restoration when reply is already possible

Let the holder start with $\lambda\le3.6$ and let $X>0$
be the total work charge for a public reduction to a different
weight $l\in[0,\lambda]$ after $P$ is authorized. Include any
previously purchased barrier in $X$. All reductions that actually
activate yield, in the pre-visit objective,
$$
 \lambda-l+\alpha Z(P,l,0)-X .
$$
If staying would activate, the difference is
$(1-\alpha)(\lambda-l)-X$. Thus the best reduction sets
$l=[3-P]_+$ whenever feasible and worthwhile. Losing the whole
trade is dominated by staying. When even staying cannot activate,
no reduction can create a gain. For every $P\ge3$ the owner
keeps precisely at
$$
 X\ge(1-\alpha)\lambda \tag{69}
$$
using retention on ties. The same inequality suffices for
retention on the entire price space since the maximum saving
is reached at zero. With the opposite inequality O publicly
restores at all prices at least 3. Even if some $P<3$ escapes
restoration, it gives R at most $(1-\alpha)3.6$, below
the available $(1-\alpha)4.2$ by choosing the high price.
It follows that the **actual** monetary R pools if and only if
$\lambda\ge3$ and (69) holds.
This retail response is conditional on selling the license.
On the retained branch O's commercial optimum covers both
legacy routes as in 572. On the restoring branch it receives
$4.2+.6(\lambda-X)$ under its pre-visit utility on the best
R sale. Compare this also to $.6(4.5+\lambda)$ from legacy
selection. At a high enough visit cost ($X>2.5$) the owner
prefers legacy service if it expects to make the visit.
Both choices give no new low-price job. Neither can beat
the old $4.2$ under O's original monetary goal. Legacy pooling
itself is below legacy selection throughout this weight range.
So this possible bypass of R cannot create an uncounted
advantage at the opening vote.

A revocable manager at O imposes the same monetary gain from
recall at an authorized job with $P\ge3$: recalling reduces the
outgoing payment or raises the incoming receipt by
$(1-\alpha)\lambda$. At lower prices a cancellation cannot
raise R's margin. Thus even giving the still monetary principal
a cost-$X$ switch directly to zero gives the same pooling test
under these powers. If it also wants to recall **before** R pays
the fee, credible delegation of the earlier price decision needs
a separate test. This comparison includes only the visible
choice at the named visit.

## Paying for reply capacity

Let O secure a public $\alpha$ at the joint signatures, paying
$C(\alpha)$ from its own productive reserves whether or not a
second turn ever occurs. A dedicated lower-latency return slot
is a possible implementation. Keep the optional price of
a barrier $.06 h$ for increasing $X=.12+h$, and $s$ for a
joint lock as in 572. Retain the one-site coefficient menu
$\lambda$ through 3.6 and $b=0$ or 1.02, and the same absence
of early payment into R. An R change that actually operates
would lose money, since for a pooled sale its best possible
pre-fee money under the changed criterion is
$(1-\alpha)(3+l+b)-b$. With a nonbinding cap the seller
extracts all operative value before paying the $b$ in this
calculation. With a binding 7 cap R's net money is at most
$3+l-7<0$. An R change alone gives insufficient concern for
pooling. Restoring O after a high-price authorization does not
fund the R change. So the other appointment alternatives do
not create a cheaper pooled sale in this comparison.
Suppose both sorts of protection and the line are available at
commissioning with
$C(\alpha)=a\alpha^2$, $0\le\alpha\le.98$, $0<a\le.5$.
Use the joint lock with no reply (the 572 protocol) or combine
the barrier and the line. A joint veto together with a positive
line cost could not improve on the zero-line joint lock's full
coverage. The cheapest support for a pooled R sale therefore
costs
$$
 H(a,s)=\min\left\{s,\
   \min_{0\le\alpha\le.98}
   \left[a\alpha^2+.06[3(1-\alpha)-.12]_+\right]\right\}. \tag{70}
$$
Indeed any stable choice must have $\lambda\ge3$, and 3 itself
minimizes the required barrier at each reply probability. The
first term is the opening price of protection, not a fee to be
deducted again when evaluating whether to revisit later. On the
line branch, the derivative before the kink is $2a\alpha-.18$
and beyond it strictly positive. Thus
$\alpha_*=\min(.96,.09/a)$, with
$h_*=[3(1-\alpha_*)-.12]_+$. At high return-line costs the
two safeguards can be complements in the chosen offer even
though each alone can stabilize the approval.

The original comparison becomes
$$
 \max\{0,\ 1.2-z,\ 1.08-\gamma-H(a,s)\}.
$$
Take $\gamma=.20,z=.45,s=.14$. At $a=.15$ the choices are
$\alpha_*=.60,h_*=1.08$. Protection costs $.1188$ and O earns
$.7612$ against $.75$ on the ordinary order. Neither the
barrier alone ($.1728$), the line alone ($.13824$) nor the
joint lock alone would beat the order at that price.
At $a=.40$ the cheapest line and barrier pair costs $.15255$,
the joint lock $.14$, and O orders ordinary service. At $s=.10$
the lock instead supports the change in both markets.
The user agrees to $2.4$ in advance for a guaranteed low job,
and for all pooled monetary-R prices the corresponding entry
fee leaves R its zero reservation payoff.
For example with the $.1188$ design, $P=6$ and $l=3$,
the transfer in (68) is $2.6$ **from R**. O can threaten to
counter for 5. The response is available 60% of the time, so
R offers enough to leave the owner $3.6$ of current value.
R's net cash from producing the job is $2.4$, also its entry
fee. Thus this arrangement works even though the original
one-turn protocol at the same weights required a payment in
the reverse direction. No rejection, second reply or trip
is used on the chosen path. The signed authorization to move
money in either direction is still available off path.
A choice $l=3.01,h=1.09$ at the same $.60$ reply probability
makes pooling and retention strict and earns $.7606$ under
weak user and fee acceptance. If a counter requires independent
setup after the first rejection, its credibility and price
must be recalculated.

These constructions use the reserves of 572. Increasing total
unspent operating slack by one pack covers the additional line
expense. Alternatively note the original worst-case sum there
counted both the buyout transfer and legacy production together,
even though no vote on a post-licensing buyout can lead to
legacy. Removing that incompatible branch gives the same
remaining-loss bound of 24. Keep the extra subslot conditional
on a successful draw before the deadline, with the same
commercial and dispute rights for every capable holder.
