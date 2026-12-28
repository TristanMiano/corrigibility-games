# Representation and bargaining power

## Why changing one's taste can affect a transfer

Bård Harstad's [*Do Side Payments Help? Collective Decisions
and Strategic Delegation*](https://artefacts-discovery.researcher.life/full_text/DA-2/f9/f91ccb74fd053b97b6776c3b536c9f1f/full_text/c57d6ffe62a22f58c2b3e7d52814065e.pdf#page=5)
has a useful comparison with 944–955. I inspected the
accessible copy on 28 December 2026. It has an EconStor
cover for Northwestern Discussion Paper 1452 and internal
paginated proofs dated 26 March 2008. The direct repository
page and the direct Northwestern PDF were inaccessible
here. I read the common project shock and bargaining
setup around pp. 470–471, the two regimes in §§3.1–3.2,
and the tradeoff around Proposition 3, pp. 473–474.
I used the qualitative comparison, without verifying
the exact equations in the text extraction or auditing
the equilibrium proof.

Representatives are chosen before common uncertainty
is resolved. Under transfers, a representative who
values the project less receives more favorable terms
in the bargaining solution when it goes ahead. This
can weaken support for collective action at the same
time that transfers allow compensation across differently
situated parties. The comparison against no transfers
matters for the scope of the strategic effect. A
delegation mechanism can generate it without changing
any principal's terminal preferences.

In the co-owner model here an actual operating preference
also affects withdrawal payoffs. However, an owner with
a temporarily altered priority may subsequently sell
another change, and today's buyer cares about how much
of the adjustment to its own uses survives **both**
steps. Anticipation of a later attempt to improve
bargaining power can affect the actual pair of goals
installed in a present consensual exchange. The role
of the proposal and withdrawal technologies needs to
be made explicit for this comparison.

## Filling out the order subgames of 944–946 and 951–952

Here are explicit conventions and deviation checks for
those proofs. In the basic partnership, renewal sets
the current seller pair, the initial sunk balance and
any binding **fallback** orders and next weights on
rejection of the customer transaction. Each specified
term on refusal is independent of the customer draw.
A blank fallback write keeps that office's exact
current goal. Upon refusal either execute these terms
or let the unbound controls be exercised as described
below. There is no new interoffice bargain over the
fallback after learning which customer refused. Both
the co-seller's rejection of the sale and the customer's
rejection invoke the same fallback. A sale approved
by both can replace the fallback, including with
binding orders even if some of the fallback is blank.
The step 3 proposer has the full menu of such new
terms. A broader step 2 ability to bind the entire
step 3 strategy is relevant to the upper bound
(450). That extra ability is unnecessary for the
present implementation.

At execution make any assigned current order binding,
whether the installation was an agreed replacement
or a fallback. This is essential even at the common
incoming pair $(7v/8,7v/8)$ of 945. The sum of its
operative public weights is $7v/4$ at this point and
its personal incentives need not yet call for $v$
on either line. Suppose an order is **blank** on line
$i$ with actual installed coefficient $r_i$ before
execution. Under pooling each office chooses its own
plant's order, valuing the aggregate adjustment and
paying half the sum of work costs in private products.
The strictly optimal order is the projection of $2r_i$
onto the available ball. Indeed, up to a constant,
the office maximizes

$$
            r_i\cdot x_i-\|x_i\|^2/4
                 =\|r_i\|^2-\|x_i-2r_i\|^2/4.                 \tag{584}
$$

It can accept this as a binding order as well. The
other operator's public interest in the result is
real even though its choice on its own line cannot
alter this optimization. In separate operation each
pays its own entire cost and uses the projection of
$r_i$ instead. These are responses to any actual
pair including an off-path sale or a fallback with
just one unbound line. Both apply after all earlier
transfers are committed, with no further change
permitted until the next review. Attack is available
and strictly dominated on the given payment and
depot bounds. Thus the blank controls are covered
by known actual production vectors in both versions.

In 946 the maximization across both forms is compact
with continuous prices and service predictions, including
the projected orders. In 951 the equipment decision at
the next review may jump. For that case, against any
current pair with sum $w$ and customer $u$, apply (477)
at $v=w+u$ and bind the two current orders $v,v$.
Even allowing an off-path refusal pair that **will**
pay for the equipment, compare to its actual expected
orders, pair, fee and private division. The priced
agreement attains the maximum of combined seller and
customer scores, since it costs no future fee and
maximizes current and continuing service as in (454).
The fallback result itself, irrespective of who
refuses, can be duplicated by an agreement with no
additional payments and identical orders and next
pair. Hence the bound after subtracting the actual
customer and co-seller reservations leaves the
proposer at least its fallback value. To implement,
price the change in the buyer's public service at
its true evaluation, then transfer the responding
co-seller's remaining increment, signed, to the
proposer. The stock for this operation is the
off-path stock of 952. This avoids relying on
attainment by continuity at the equipment threshold.
On asymmetric fallback terms neither the price
$2T_n$ nor an equal division of the gain is required.
