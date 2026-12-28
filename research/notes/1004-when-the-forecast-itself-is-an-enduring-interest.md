# When the forecast itself is an enduring interest

Suppose very patient customers tend to want one
particular kind of public output, even slightly
more often than others. A controller may anticipate
this fact and prepare for negotiations. What if
that preparation itself adds a durable interest
with a time horizon **longer than that of any
actual customer**? We derive the resulting goals,
including the case in which the seller knows each
buyer's patience in advance. This connects the
preparatory changes in [843](843-what-a-public-forecast-removes-from-the-next-goal.md)
to the stream preferences in [905](905-the-exact-price-of-an-enduring-concern.md).

## Current goals, preparations and actual sales

Use $U_P$ of (370), the quadratic production and
private flow of 905 and the same assignment, transfer
and physical combat alternatives. Write $L(P)=
\langle P,P\rangle_\delta$. Customers at date $t$
draw public profiles $H_t$, independently across dates,
subject to $\|h_{t,k}\|\le b_k$ and (379).
Drop centering. At the preparatory opening a public
signal $S_t$ is available, drawn jointly with the
customer. For now these pairs are independent across
dates. Write
$$
      M_t=\mathbb E(H_t\mid S_t)
$$
entry by entry. This is also the conditional mean
in the norm induced by $L$, by approximation with
finite coordinates under (379). A personal write
may be made now, **before** the customer reveals
its actual demand at bargaining. Refusal later
leaves precisely this operative criterion in force.
Keep one negotiated slot, ordinary orders, no
penalty solely on refusal and no independent further
preparation before the next signal. The next site
can always opt to prepare again, also after a refusal.
Unilateral reversal after receiving payment is an
available choice at the next review. No past
contract can compel retention.

Double the allowance per appointment of 904–905
for potential writes, once per slot including on
unused slots. Take $N_t=a_t+2\sum_{i=0}^t b_i$.
Use the same construction of work, loss of private
stock and combat availability with these larger
radii. It covers all paths, even when preparation,
the customer and the incumbent favor the same
side. The discounted square stock remains summable.
Require a language including $M_t$ as well as
$H_t$ and all necessary sums and restrictions.
This can require a quite different description
from the original geometric language. Assume it
is available and verified, including at off-path
proposals. Transmission, calculation and site
validation work is reserved for both choices
as in 904. A live conditional strategy without
a change in terminal rankings is separately
assessed below.

For customer proposal cost $c>0$, define the
buyer's rent $R(H)=[L(H)/2-c]_+$ as in 905.
Cost above the maximum gives full extraction.
Given a holder $P$ on entry, these choices form
a public equilibrium, with $S$ denoting calendar
restriction of a criterion,
$$
 \begin{aligned}
   W&=P-M_t  &&\text{in preparation},\\
   Q&=W+H_t  &&\text{negotiated},\\
   x_t&=q_0,\quad P_{\rm next}=S Q,\quad
            s_t=L(H_t)-R(H_t). &&
 \end{aligned}                                                    \tag{640}
$$
Refusal gives $w_0$ and $SW$. At ordinary contact
the proposed amendment is genuine for every
nonzero demand. It is strictly beneficial to the
bargaining incumbent, even when later choices
will reverse it. The customer strictly gains over
walking away when $R>0$, agrees at equality
otherwise, and accepts the early offer on a
tie with paying to reopen. Preparation is genuine
and strictly beneficial to the earlier holder
exactly at nonzero mean. The preferred stream
comparisons in 902 prove these are real changes,
irrespective of which products are subsequently
available. Positive affine rescaling cannot
account for any of them.

## Verification

At a review with profile $P$, including the public
signal, forecast the sequence of adjustments as
$P$. Expected value is $L(P)/2+C_t$, where
$$
 C_t=\mathbb E\left[
      \sum_{j\ge t}\delta^{j-t}
       \left(\tfrac12 L(H_j)+\tfrac12 L(M_j)-R(H_j)\right)
                                               \ \middle|\ S_t\right].
                                                                  \tag{641}
$$
In particular an earlier preference $A$ gets
$L(A)/2+C_t-L(P-A)/2$ from starting this review
with $P$, in addition to any sunk receipts. Indeed
the forecast follows by conditional centering of
each residual $H_j-M_j$. For the value, use the
payments in (640), subtract the variable private
cost and add $P$'s public utility. Compared to
its own optimum without any sales, the loss in
production value at each delay is one half the
squared displacement from $P$'s prescribed
output for that delay. Orthogonality of successive
residuals gives the total expected loss
$\mathbb E[\sum_{j\ge t}\delta^{j-t}
(L(H_j)-L(M_j))/2\mid S_t]$. The sums are
absolutely integrable by (379) and the stock
bound. This yields (641) and the earlier-value
formula.

At negotiation with $W,H$ known the expected
sequence on withdrawal is $W$. At a new operating
goal $Q$ it is $Q$, with an ordinary order allowed
to change the first adjustment. Thus the buyer's
extra public value from $W+H$ is $L(H)$.
The quadratic loss at the next review applied
to $S(W+H)$ gives exactly the same joint optimization
as (380). More explicitly an arbitrary order $x$
and entry $Z$ for next time lose
$$
   \tfrac12\|x-w_0-h_0\|^2+\tfrac12\delta L(Z-S(W+H))
                                                                  \tag{642}
$$
from the joint bound. This includes downward or
opposing targets and extends to contingent lotteries
over those choices before the next signal, by
conditioning. No binding future policy beyond the
current slot is yet available. On withdrawal
the operative holder itself prefers $w_0$ and $SW$.
The joint gain over this refusal is $L(H)/2$.
The counterproposal right leaves the seller
$\min(c,L(H)/2)$, strictly positive for $H\ne0$.
It optimizes the new allocation endpoint and
restriction even without an order.

Before knowing $H$, the expected adjustment
from entering bargaining under $W$ is $W+M_t$.
A reviewer with criterion $P$ receives (641)
plus $L(P)/2$, **less** $L(W+M_t-P)/2$.
Expand the expected loss from using $W+H$
instead of $P$, then center $H$ to see this
identity. Thus unilateral preparation in (640)
is optimal. Public sale prices and verification
are feasible by 905 with the enlarged capacity.
Truncation with the summable stock bound verifies
the incentives against longer deviations while
retaining control. At a voluntary amendment the
new decision maker evaluates its own future
deviations. This proof also works for a fixed
history-dependent schedule of future signals
driven only by the exogenous public information
process, with conditional expectations in (641)
taken on the full signal history. Announcements
that the seller will change later, when its then
criterion would prefer otherwise, do not affect
the withdrawal path.
