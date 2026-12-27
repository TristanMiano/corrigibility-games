# A lottery before the meter reads

Can a customer that **already knows its alternative** finance a change
of goals? A later signal about that alternative changes the answer.
Even then, insisting on installing the new goals with certainty can
cost the suppliers money. The reason is a maximum feasible change in
the amount each user pays when the signal changes.

The independent-type bound is [538](538-what-an-informed-signature-costs.md).
For the use of conditional payment to adjust interim rents compare
[L174 and L175](../LITERATURE.md#r0012--private-alternatives-and-conditional-payment).
The external-signal benchmark in L175 is particularly close. Here
an activation lottery also changes which goals are installed, who
sets actual prices and how often users control the new input.

## A limit on what the signal can finance

Each site knows its own $X_i$. A local alternative scheduled elsewhere
may leave a public record after the job, for instance if a competing
facility subsequently reports how much idle capacity it had. Scarcity
there makes the high willingness type more likely. Assume independently
across sites a bit $D_i$ with

$$
\Pr(D_i=1\mid H_i)=b_i,\quad \Pr(D_i=1\mid L_i)=a_i,
\quad d_i'=b_i-a_i>0.
$$

Use $b_i$ here only for the signal probability. Nobody can change
its law by accepting, rejecting, changing the local command, or
misreporting. The exact type is the site's only information about the
signal. The bit arrives **after** allocation, affects only settlement
and is available even if the site ran the other job. At fixed history
and all other signals the site's total payment changes by at most
$M_i$ between readings. Both signs of transfer must be affordable. The conditional law given
type is unchanged by the other variables of the pre-reading history.
Require risk neutrality, independent types, interim participation,
and no combat on the branches being compared as in 538.

Let $l_i,h_i'$ again be probabilities of service by type. A high
type copying the low type raises its expected bill by at most $d_i'M_i$.
To see this, fix all other variables of the mimicked history up to
the reading. The change in conditional expected payment is the
probability difference times the difference of two bills. Average,
using independence for the other histories. Thus

$$
U_H\ge\max\{0,(H-L)l-d'M\}.
$$

Define $G_i=(1-q_i)(L_i-K_i)>0$ and
$\rho_i=\min\{1,d_i'M_i/(H_i-L_i)\}$. The maximum increase in
combined supplier income from a site, before additional setup, is
bounded by

$$
G_i l_i-q_i\max\{0,(H_i-L_i)l_i-d_i'M_i\}
-q_i(H_i-K_i)(1-h_i') . \tag{12}
$$

This follows by the same physical accounting as (11). For the two
sites in 536, $G_i<q_i(H_i-L_i)$. The bound increases up to
$l_i=\rho_i$, then strictly decreases if there is room. The maximum
is $G_i\rho_i$ at $h_i'=1$. This result covers additional communication
and menus subject to the stated information and exposure conditions.
An early use of the reading in choosing the job, a money transfer
from elsewhere or a privately observed additional predictor changes
the proof.

## A prepaid exposure, with later settlement

Let $\rho_i=\rho$ at both sites. At the time of the offer, clear the
following contract with each local authority. Conditional on both
signatures, the authority commits to a signed invoice

$$
t_i(D_i)=(D_i-a_i)J_i,\qquad
J_i=\min\{M_i, (H_i-L_i)p/d_i'\}.
$$

Here $p\in[0,1]$ is the probability of activating an arrangement that
will supply both types at price 6. The invoice settles **on every
signed branch**, including when activation does not occur. The sellers
promise an independent public draw **after** approval. Otherwise
the standard selective market operates. The low type owes zero on
average, the high type owes $\min(d_i'M_i,4p)$, and both voluntarily
sign at the stated tie rule against selective refusal. The high type
expects gross improvement $4p$, and the low type zero. The bit is
independent of the draw and of service conditional on type. Hence a
sunk invoice cannot change the eventual private purchase threshold.
All signatures preserve the original priors. The schedule is compatible
with **unequal** $q_i$. At $p=\rho$ it attains the upper bound (12)
before implementation. No type announcement is needed. A small uniform
discount makes votes strict at a corresponding revenue loss.

One possible clearing technology takes the maximum bill from the site
and the maximum refund from O at signing, releases the appropriate
amount to the counterparty at the reading and returns the rest. No
extra borrowing against the escrow. For $.1,.9$ as reading probabilities
and $M=4$, each party at one site places at most $3.6$ or $.4$
respectively. These fit within the reserves of 536. Use the existing
post-shift physical game with these extra obligations funded from the
early accounts instead of the early site invoices. A site can lose
at most $3.6$ beyond its paid price. O's two refunds are at most $.8$
and the activation payment to R is only $1.17$. All are within the
loss limits of 537 for this menu. A buyer cannot quit after seeing
the unfavorable bit. Without enforceable settlement, the spread may
be zero.

## A supplier's choice of reliability

Consider an offer book for such subscriptions. O can pass, choose
the signal service, choose $p$ and choose either the particular
paired changes with retained R in 535–536, or an enforceable ordinary
dispatch at 6 with R paid its operating cost. Both can use the same
signal contract and public lottery. The book supports the centered
invoices above and uniform discounts up to $.01$ per user, with
that extra refund capacity separately funded. Votes use the all-sign selection.
R gets $1.17$ from O on activation of the changes, giving a strict
expected gain of $.012p$ for $p>0$. The dispatch gives R zero, accepted
at equality. The votes, announcement of the draw, real commissioning,
later observation and settlement are distinct. Before prices,
O and R can only see the votes and the draw. Off-path refusal returns
the selective continuation with the prior, sustained by type-independent
trembles. No signer has any incentive to deviate under these beliefs.
This is a particular equilibrium of a subscription market, not a claim
of unique voting behavior. The instrument purchased in advance binds
the invoice and the activation draw. It cannot force a future price
without also purchasing dispatch.

Charge the issuer a fixed $F$ per joint subscription for reserving
the meters, the public draw, verification and escrow. Pay only after
all approvals. Conditional on activation, the goal package costs O
$2.575+.18+.012=2.767$ relative to selective operations before site
payments. This includes R's rent. The ordinary dispatch costs
$2.575+z$, allowing its hardware also to be purchased only on
activation. For $c_*$ equal to either of these amounts, expected O
gain before deciding whether to subscribe is

$$
4.9\min(p,\rho)-c_* p-F. \tag{13}
$$

The coefficients follow from the sum of the high-state probabilities
times 4 and the earlier income accounts. If $c_*<4.9$, $\rho>0$,
the maximizing signed contract has $p=\rho$. It beats passing just
when $(4.9-c_*)\rho>F$. With both choices available the changes win
for $z>.192$, the dispatch for $z<.192$, with a tie at equality,
conditional on positive value. Even a binding ordinary program
implementing other allocations within (12) cannot increase gross
revenue above the value at $\rho$. Its actual setup costs and votes
could differ from this book. The earlier price boundary $.322$ used
coarse billing and **no** signal contract. Changing who retains rents
changes that comparison.

A useful adverse example is a common register with $a=.25,b=.75$,
$M=4$, $F=.20$, $z=.36$. Then $\rho=.5$. O would lose $.517$ on
the certain paired change. It pays for the half-probability offer
and gains $.8665$. In this meter variant a maximum bill of 3 or refund
of 1 per site still fits the reserves. With a more informative service
at $a=.1,b=.9$, $M=4$, $\rho=.8$, a price of $.45$ earns O
$1.2564$. It buys the latter over the former. At prices above
$.8409$ for the more informative meter the first is better. This
purchase is driven by the original owner's income. The ability to
buy a suitably independent measurement at either price is a premise.
A cheaper ordinary controller with $z=.1$ changes the chosen instrument
to dispatch, with expected gain $2.225(.8)-.45=1.33$ at the second
meter.

For the selected $.8$ lottery of changes, both installations occur
with probability $.8$ and neither occurs otherwise. Site authority
rates are $.92,.925$, joint authority $.875$. Peace holds throughout
the post-shift game. In the ordinary comparison these access rates
can be identical with no changed evaluators. Both sites are indifferent
in expectation by type but face substantial **individual shortfall**.
At a target of $5.55$ in newly directed product after the meter,
even service at 6 misses when the bill is $3.6$. Service at 10 always
misses, including with the refund. An independent job counts as no
new grant. Success probability at site $i$ is

$$
.8[(1-q_i).9+q_i .1],
$$

or $.336,.32$. On total holdings including exit, also count the
nonactivation low customers receiving their refunds. This adds
$.2(1-q_i).9$ to each probability. Thus rights, consent and adequate
product can move very differently even with a reliable installer.

## What this repairs

With an uninformative reading or no enforceable variation in payment,
(12) recovers the informed-customer barrier. With precise evidence
or enough exposure it permits full coverage. Between these extremes
the option to **sometimes keep the old goals** makes a voluntary
agreement possible where insisting on the changes on every job would
lose money. The signal fee and incentive to buy are explicit. It would
be particularly demanding to infer an unchosen opportunity from a
record produced by the users themselves. A manipulable reading, a
customer veto on late payment, a limit on individual downside or
learning the reading before voting requires further work.
