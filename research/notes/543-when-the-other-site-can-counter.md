# When the other site can counter

An offer can be easy to defeat **after** a buyer has named its target
and hard to protect against **before** the buyer chooses. Keep the
post-connection replacement market of
[542](542-who-buys-a-second-source.md) with the $t=9$ alternative.
Let $g_1=.34,g_2=.43$ be net local gains from building, $D=1.098$
the owner's gross gain from stopping it and $J$ the setup cost of
a successful buyout. Use the no-link branch as the zero of each
local payoff. Include the earlier installation expenses exactly once.

## Fixed help before a target is named

A joint site agreement can commit a net transfer $a$ from 2 to 1 on
successful installation, without pooling rights. Suppose initially such
adjustments are free and divisible, and both net gains are nonnegative.
As long as each endpoint can still separately be withdrawn and no bid
can be answered, O pays the lesser of $g_1+a$ and $g_2-a$. Maximizing
that lesser value over all transfers gives $(g_1+g_2)/2=.385$,
attained at $.045$. The mean is an upper bound since the sum is
constant. At $J=.50$ that is still below $D-J=.598$. Even a free,
prearranged side payment of this kind cannot deter the owner. Fixed
subsidies funded by the sites themselves cannot raise both prices
at once. Third-party subsidies could, but a third party would need
another motive to supply them. R earns **less** with the link.

## A public bid can be answered

O can still approach either site. Freeze its choice of addressee
and offer amount until the deadline. Give the partner time to answer
with a witnessed payment conditional on construction. If used, pay
a registration and verification cost $k_j$ from the **responding**
site $j$ at successful construction, plus the promised positive
multiple of $.01$. If withdrawal wins no such payment or cost falls
due. A recipient honors the owner's offer on a tie with building.
The responder funds a successful reply on a tie with losing the link.
As in 542 the owner abstains on indifference. The finite reply grid
ensures there is a least winning counterpayment when one exists.

The lowest winning owner bid directed to $i$ is

$$
P_i=g_i+.01\left\lfloor\frac{(g_j-k_j)_+}{.01}\right\rfloor .
\tag{14}
$$

An offer below $g_i$ loses even without a reply. For an offer between
$g_i$ and $P_i$ excluding the latter, the responder pays the smallest
lot making the recipient's construction payoff strictly greater.
It covers the charge from its gain. At $P_i$ the largest affordable
payment only ties, and paying more would make the responder worse off
than losing. Thus O retires an endpoint iff $J+\min_i P_i<D$.
The one-endpoint assumption matters. The owner is unable to wait for
a counterpayment to become sunk and then switch targets.

With no reply charges the price is $.77$ for **either** target. At
$J=.50$ the link is built, neither a retirement payment nor a defense
payment is made, and the outcome has just one genuine change. Under
equal charges, (14) is the minimum of the two values obtained by
rounding available response funds down. For $k_1=k_2=.17$ O faces
$.60$ and passes. At $.18$ O can pay $.59$, strictly gaining $.008$
after setup. It retires one endpoint and the resulting two changes
still permit both commands. Access, adoption count and welfare would
give different evaluations of this action.

A fixed advance fee for **maintaining** the reply channel is a
different price. It is sunk at the time of bidding, so does not reduce
(14). Suppose the default closes the response window and site 2 alone
can pay to open a public round for either partner with $k_1=k_2=0$.
The default payment is $.34$ to site 1. At $J=.50$ site 2 pays
any maintenance charge strictly below $.43$ if registration of joint
control is unavailable. Site 1 gains $.34$ either way. With the $.03$
joint-registration alternative in 542 and its tie rule, site 2 instead
compares the fee to $.03$. If the public response costs $.02$, site
2 keeps release rights separate and opens the round. If it costs
$.05$, site 2 proposes joint control. At the $.18$ per-use charges,
opening the round cannot protect the link. If a tie of targets is
broken toward site 1, opening it only raises the buyout that **site 1**
receives. Thus site 2 strictly prefers joint registration in that case.

This argument compares the named institutional offers **before**
their costs are incurred. There is no free private redirection of
the bid after registration. The witness sees the endpoint, owner
offer, response and completion. Give each party up to one additional
unit of early settlement capacity, separate from its future pricing
reserves, with atomic conditional settlement at the existing deadline.
The new actions occupy extra subslots before the commercial quotes.
Retain the post-shift contest at every subslot. Even losing another
unit leaves more than 10.5 from waiting at these early decisions by
the bound at the end of 542.

## Several complementary endpoints

The arithmetic generalizes conditional on a market supplying known
nonnegative construction gains $g_i$. Suppose every one of $n\ge2$
endpoints is required, any one can be bought out, and no other partial
build is feasible. The owner can make just one public bid. All other
sites in turn may pledge positive multiples of $\epsilon$, on the
same success-only terms with known $k_j$. All previously pledged
amounts are observable. When success and failure would both give
zero to a responder, prefer success. No independent liability arises
from an unsuccessful pledge.

For any target $i$ put
$B_j=\epsilon\lfloor(g_j-k_j)_+/\epsilon\rfloor$. The lowest winning
owner bid is exactly $g_i+\sum_{j\ne i}B_j$. With a strictly smaller
offer, either no money is needed or the total required in lots to
beat it fits the aggregate. For the last donor, any outstanding
positive requirement at most its limit is covered: it prefers that
outcome weakly to failure and chooses the least sufficient pledge.
Induct backward. If later limits suffice, the current donor can pass
and keep all its gain. Otherwise it can pledge precisely the residual
above those limits when that fits its own, inducing completion by the
inductive hypothesis. Any smaller pledge loses. A pledge above its
limit cannot be rational on a successful path. When aggregate limits
are too small, no sequentially rational successful path exists and
unsuccessful overpromises cannot force a later donor to lose money.
This proves the formula without postulating a joint customer. With
zero costs and integral gains in lot units the price is the entire
sum for every target, whereas an optimized fixed internal transfer
before a secret offer protects at most the mean.

The last statement is a **conditional response mechanism**. It
does not solve renewal prices with a growing number of sites.
Sequential conditional settlement may become infeasible for many
parties before a short observation deadline. A parallel, hidden or
irrevocably costly contribution game would need its own provision
test. The reason to keep the mechanism is that institutional control
over the timing of a nomination can substitute for selling a veto
to a common authority.
