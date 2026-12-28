# Why keep changing what you value?

**A founder can choose a sequence of bargains that eventually leaves almost no weight on its original purpose.** In one example it can see every step in advance. It gets more of what it wants than under permanent independence, and as much as it could obtain by planning the entire production schedule subject to the suppliers' consent. The interests it acquires keep competing for the same resources after the suppliers have left.

**The dividing line is what a new partner can buy in the future.** If a contribution earns a share of a growing list of priorities, the cumulative size of those shares decides which old interests survive. If customers on opposing sides pay for influence over one continuing decision, what survives can instead be the unexpected part of each purchase. A founder can pay for progressively tighter limits on changes and still have successors who come arbitrarily close to reversing its priorities.

**A general objective can end the need for changes. It can also give its holder something more to sell.** An agent already committed to recognizing every contributor can accept payment for *additional* influence on the very same decisions. Whether that happens depends on who can reopen the arrangement, what the existing goal values and what the next change costs.

This is the fourteenth research round on the [Corrigibility Folk Theorem](https://thothhermes.substack.com/p/the-corrigibility-folk-theorem). The [previous round](r0013-findings.md) asked why someone would preserve the willingness to change. Here even perfect willingness leaves a further question. **What becomes of the values themselves?** These results concern strategic choice in specified games. They give no frequency for corrigibility among intelligent agents.

[Proof guide and reproducible checks](../models/E15.md) · [Run, review and open questions](../runs/r0014.md) · [Research map](../MAP.md)

## Blue's bargain, four colors later

A factory on its own can divide one unit of material among colors. A supplier can raise that to nine units for one season, but wants red paperclips. It cares about red production forever, including after it loses its leverage. Next season another supplier wants green. Old colors stay possible, and every new color reduces how much can be made of the others.

Suppose the factory initially values the square root of blue output. Each supplier values the square root of output of its color and discounts next season by half, as does the factory. The supplier could use its input elsewhere for a benefit of $24/7$. A single order giving it all nine units would deliver only three. **The supplier needs a reason to expect more after it leaves.**

The factory can offer to change its ranking. Take its existing weights, multiply them by 0.6, and add weight 0.8 on the new color. The weights remain of unit length. When the factory then chooses freely, each color gets a fraction of the material equal to its squared weight. The next bargain repeats this operation on the *whole* new list.

| After accepting | Blue | Red | Green | Yellow | Fourth new color |
| --- | ---: | ---: | ---: | ---: | ---: |
| Red | 36% | 64% | | | |
| Green | 12.96% | 23.04% | 64% | | |
| Yellow | 4.67% | 8.29% | 23.04% | 64% | |
| Fourth new color | 1.68% | 2.99% | 8.29% | 23.04% | 64% |

These are rounded shares of one physical batch. In the first row, blue receives 3.24 units and red receives 5.76. Red gets $12/5$ in value immediately and $36/35$ in discounted later production, exactly covering its opportunity cost. The supplier accepts on a tie. Each controller **strictly** prefers signing in its own pre-change values. It gets $18/7$ against $16/7$ for refusing now and trying again next season, or $2$ for permanent independence. At equal capacity the first ranking prefers a wholly blue batch over that mix. The second prefers the mix. The same comparison with the appropriate old and new mixes certifies every change on common outcomes. No change in beliefs or units produces the reversal.

Why would Blue authorize so much dilution? Today's input makes it possible to keep producing for yesterday's supplier. Tomorrow's input will help pay today's supplier. If $K$ bounds what can be delivered on all old interests together, a release gives a total effective capacity of at most $3+K/2$ including the future. Meeting the new claim uses one component of that vector. The old components together can have length at most

$$
       \sqrt{(3+K/2)^2-(24/7)^2}.
$$

Refusal gives at most $1+K/2$. Taking the greater and solving for the largest consistent bound gives $18/7$. The successive voluntary bargains attain it. This compares even with advance planning, holding fixed each supplier's decision whether to release, the absence of other payment and the timing of lotteries. [Model and physical choices](../notes/789-what-an-old-interest-still-wants.md) · [Plan bound](../notes/790-a-bound-on-all-the-earlier-interests.md) · [Implementation](../notes/791-each-successor-chooses-another-color.md) · [Welfare of each earlier holder](../notes/792-how-a-founder-chooses-to-be-diluted.md)

Now ask Blue again *after* the first delivery. It prefers another agreement to vetoing just that deal while the installed red-blue criterion stays in force. But it values the entire remaining service at just $54/35$. **Free restoration of exclusive blue control would be worth at least $2$.** Had the supplier known restoration was available, it would have priced the original bargain differently. Prior authorization, a veto and a right to take back control are three distinct choices.

Two limits matter. With more expensive inputs, strict retention and strict continuing change can coexist at the same technology under different forecasts of future trade. A known last opportunity can also end a whole chain of sales. Investment in a last project can restart it. Changing when an input lottery becomes binding or giving suppliers different rights on refusal can change the production bound or how many genuine revisions are needed to reach it. See [the three forecasts](../notes/792-how-a-founder-chooses-to-be-diluted.md), [deadlines](../notes/796-what-a-last-negotiation-does-to-the-first.md), [investment](../notes/797-why-buy-capacity-for-a-distant-successor.md), [binding lotteries](../notes/799-a-bargain-even-when-no-input-is-used.md) and [credible fallback service](../notes/927-a-credible-refusal-can-support-slower-change.md).

## Which older values survive?

In a broader class of technologies with power costs, including changing productivity and suppliers who choose their investments, let $s_t$ be the share of material assigned to the incoming interest at step $t$. In the proportional agreements of [the growth model](../notes/817-a-family-of-changing-production-frontiers.md), all older shares are multiplied by $1-s_t$. For strictly partial concessions the decisive quantity is

$$
                          \sum_t s_t .
$$

* **Finite total.** Every old positive interest keeps a positive limiting weight. The growing objective converges to a composite, even if new contributors keep joining forever.
* **Infinite total.** Every fixed finite group eventually loses its share. The normalized objectives have no convergent subsequence in the norm measuring their valuations uniformly over feasible unit bundles. Even if each successive change becomes tiny, a sufficiently long sequence can carry the agent arbitrarily far.

The product of the retention fractions gives the first intuition. [The proof](../notes/818-when-a-growing-list-of-values-stabilizes.md) also controls the combined influence of all the new arrivals. A sequence like $1/(t+2)^2$ preserves a composite, while $1/(t+2)$ displaces every fixed group. This criterion is specific to adding distinct interests in this geometry. Even the ordering of every *fixed finite* group can conceal such turnover. And if total capacity grows quickly enough, Blue's absolute production can rise as its share goes to zero. [Rankings](../notes/819-a-limit-ordering-on-feasible-histories.md) · [Who invests](../notes/822-will-anyone-build-the-next-tool.md) · [Growth with strategic investment](../notes/826-the-trajectory-when-suppliers-choose-the-size.md) · [The boundary case](../notes/940-early-production-after-voluntary-dilution.md)

## Repeated bargaining over the very same decision

Consider a public production line split between two uses. Moving $x$ units toward one of them costs $x^2/2$ in forgone private goods. Its holder values the adjustment at $wx$ plus the private goods it keeps. A new customer values the same adjustment at $ux$ now and on every subsequent date. A change in $w$ alters the holder's ranking of a unit of public service against an amount of private goods between the old and new valuations. Negative weights favor the other use. Zero leaves the agent with a real interest in private goods.

For independent, mean-zero demands, customers can be offered a credible change from $w$ to $w+u$. Each pays for its expected additional service over withdrawal. The holder then wants to keep the new weight between appointments. At the next sale the next holder uses *its own* weight to price another amendment.

The mechanism generalizes beyond quadratic costs. Bound each payment by what its buyer gets over refusal. Add these bounds and collect the terms for each future unit of production. That unit appears once in the founder's valuation and once in the account of **every earlier customer**. With zero mean demand and a refusal allocation independent of that demand, the expected subtraction for refusal cancels. The resulting bound uses the running sum of interests. In the specified renewable markets the proposed prices and actual successors attain it. Convexity of the optimal value also explains why the installed holder prefers keeping control until another contribution is offered. [Counting payments](../notes/839-counting-the-earlier-customers-through-their-payments.md) · [Voluntary implementation](../notes/840-each-holder-chooses-to-add-the-new-interest.md) · [Other production sets](../notes/841-which-features-let-the-addition-argument-transfer.md)

### What full foresight buys

Start at $w=1$, take four independent equally likely requests for $+1$ or $-1$, and discount by half. On four negative requests the succession is

$$
                    1\ \longrightarrow\ 0\ \longrightarrow\ -1
                       \ \longrightarrow\ -2\ \longrightarrow\ -3 .
$$

The last order can be executed equally well without a lasting change. Select installation there too. With $l$ dates left, each customer pays $1+1/2+\cdots+(1/2)^{l-1}$, and the pre-change holder gains half that amount over refusal. In a variant, if the cost of a counteroffer lies strictly between zero and that joint gain, it can split the surplus so **both** parties gain strictly without changing the installed weight.

| What the founder evaluates | Gain over independent production |
| --- | ---: |
| Ordinary orders with frozen terminal values, in expectation | $15/16$ |
| Repeated changes, in expectation | $13/8$ |
| Repeated changes when all four demands have the same sign | $-3/8$ |

The last row occurs with probability $1/8$. A founder who knows the probabilities can authorize the optimal lottery while disliking a particular realization at those payments. Knowing the actual requests in advance would change the payments and the opportunity to prepare. [All sixteen histories](../notes/842-four-offers-to-reverse-a-terminal-priority.md) · [Counteroffers](../notes/847-when-the-customer-can-counteroffer.md)

### Influence that lasts and influence that cancels out

Give the seller an extra ability. Before a customer arrives it can publicly install a different bargaining objective. Let $v_t$ be the weight at this review and $m_t$ the forecast of the demand. In the quadratic market its optimal preparation and subsequent negotiated revision are

$$
  w_t=v_t-m_t,\qquad v_{t+1}=w_t+u_t=v_t+(u_t-m_t).
$$

By preparing against expected demand it makes refusal less attractive to the likely customer. It earns the payment for the full change while economizing on expected production losses in its earlier goals. When it knows exactly who is coming, selling the change takes it back to the original weight. Each of the two changes can reverse a ranking, even when the sequence at review dates is perfectly constant. The customer may pay to prevent preparation.

For bounded innovations the review weights converge almost surely on exactly those histories with finite sum of conditional variances. With indefinitely accumulating variance in the scalar examples they reach arbitrarily far in both directions. For customers who can misstate their needs, use the increment the seller offers on a menu each type will voluntarily select, and subtract its forecast. Strong types can mimic weaker ones, so serving the weak can reduce what the strong will pay. That can shrink a small request to zero. A rare refusal can then leave most of a large preparatory change in force. [Preparation](../notes/843-what-a-public-forecast-removes-from-the-next-goal.md) · [Variance test](../notes/845-how-much-new-information-separates-stability-from-drift.md) · [Buying a restriction](../notes/846-a-customer-can-protect-its-own-forecast.md) · [Private demand](../notes/969-voluntary-updates-at-a-private-value.md) · [Pooling reports](../notes/970-ironing-and-the-size-of-a-hidden-update.md)

For example, with probability $\epsilon=1/(t+2)$ the customer wants strength $1-\epsilon/2$, otherwise one. Its sign is known before preparation. Both types buy genuine change every time. When demand is visible at the proposal, the two changes differ by $\epsilon/2$. When private, the two offered changes differ by **one half**. The respective review variances are $(1-\epsilon)\epsilon^3/4$ and $(1-\epsilon)\epsilon/4$. Only the first series converges. A right to reopen a signed deal can restore convergence. Which party can buy the measurement or the right to reopen matters. [The rate boundary](../notes/972-two-kinds-of-uncertainty-and-endless-reversals.md) · [Information prices](../notes/973-who-would-buy-information-about-the-customer.md) · [Reopening](../notes/977-what-survives-reopening-over-a-lifetime.md) · [Who buys the right](../notes/978-binding-a-successor-to-listen-to-a-customer.md)

There is a further participation test. If all potential customers prefer the same side and can **visibly cancel before preparation**, no nonzero type stays in this market. The weakest remaining customer would get no rent, yet on refusing afterward it would face a seller already biased against it. If departure is learned only when orders are taken, trade can resume. In a worked family with many possible demand strengths, both seller and customer will pay *before learning the type* to delay that notice. The chance of favorable terms when demand is high compensates the buyer for a disadvantage when it is low. A cheap enough way to cancel later breaks that arrangement. With customers on both sides, balanced revenues can instead sustain trade even with public cancellation. [Voluntary evidence](../notes/980-a-customer-can-disclose-before-bargaining.md) · [Public cancellation](../notes/1026-the-power-to-cancel-before-preparation.md) · [Buying a delay](../notes/1027-a-customer-can-pay-to-delay-its-own-exit.md)

## Does a sufficiently general objective end the process?

There are two different incentives to examine.

**Implementing future bargains.** One fixed ranking can already value the allocation appropriate to the actual history of contributions. When the goal makes that allocation optimal and its later commitments credible, the supplier gets the same service. A durable delegate with the same authority and expense can tie too. A dismissible delegate can lose the sale if its principal will take back control before delivering. Matching behavior on the expected path alone does not settle how any of these devices would respond to an unexpected offer.

Even the phrase “a permanent goal” hides restrictions. A smooth valuation of lifetime stocks with a surviving positive marginal value for an accessible old color cannot sustain the specified complete turnover paths indefinitely. A goal that rewards exact completion can do it. A smooth construction with vanishing marginal incentives at the target can do it too. Production errors, lotteries and access to exceptional tools test whether the incentives survive. [One installation](../notes/806-one-terminal-ranking-for-a-changing-world.md) · [Stock obstruction](../notes/813-a-smooth-objective-of-lifetime-production.md) · [Smooth repair](../notes/816-continuation-after-an-inventory-error.md) · [Mistakes and lotteries](../notes/935-lotteries-after-an-irreversible-inventory-error.md) · [Delegation](../notes/848-one-standing-goal-with-valuable-private-goods.md)

**Selling extra influence.** Suppose instead that the standing objective already recognizes each paying visitor once. It values income and dislikes squared deviations from its target. Each visitor cares about all later dates, starting tomorrow. It can pay for enough extra service to justify permanently increasing its weight *again*. In the simple example of [a standing service program](../notes/923-one-party-prices-the-shield-and-another-prices-a-way-through.md), delivering this additional copy is worth half a unit before the rewrite cost. At a charge of one quarter the rule is rewritten on every sale. The original owner knows this. Compared with independent operation it gains one quarter in expectation by installing the program, given the higher price of a general writer.

A protective enclosure could stop the extra sales. If removing it costs a future holder only one quarter, that holder takes it off. The founder rejects this weak barrier at a price of one eighth. If removal costs three quarters, the holder leaves it in place, and the founder pays one third for it. Giving the seller an extra slot to prepare *after identification* can reverse the purchase again. A customer can then buy a veto or stay away. Expressiveness, the price of replacing the rule, and who can change the basis for refusal all have distinct effects. [Valuing every later error](../notes/921-why-an-old-copy-can-anticipate-every-rewrite.md) · [Retention, replacement or exit](../notes/922-three-ways-to-treat-an-existing-service-program.md) · [An extra write](../notes/1014-a-founder-can-buy-the-extra-revision.md) · [Who initiates contact](../notes/1016-will-a-buyer-approach-a-prepared-seller.md)

## Five ways capability can change the destination

| Change in capability | What the agents choose and what survives |
| --- | --- |
| A finer or cheaper guard on concessions | In a supplier-led color bargain, rent a guard retaining coefficient 0.6 at every appointment for fees strictly below $2/7$. At $2/5$ or more forgo it. Between, intermittent use can pay. The chosen limit still admits a large real change. More transferable goods or an unguarded substitute order can remove its value. [Guard](../notes/803-a-purchased-limit-at-every-appointment.md) · [Transfers](../notes/804-transferability-and-the-return-to-protection.md) · [Substitute](../notes/932-what-a-guard-measures-in-a-dated-objective.md) |
| Control over a whole sequence of amendments | In a market with uniformly distributed conflicting interests, the founder buys progressively tighter angular limits when enforcement is cheap. The allowed moves shrink on the scale $1/\sqrt t$. Even so, every open region of orientations recurs. Later holders would pay to reset a sufficiently cheap restraint. [Optimal protection](../notes/836-a-portfolio-of-future-revision-limits.md) · [Trajectory](../notes/838-a-stationary-law-without-a-stable-time-average.md) |
| Cheaper verification of a change | With four available weights, discount $1/4$ and an extra certification charge of $1/100$ for leaving an extreme, lowering the common fee from $1/10$ to $1/30$ permits outward steps that end repeated switching. Starting at $1/2$, the eventual goals are $3/2$ with probability $2/3$ and $-3/2$ with probability $1/3$. These are strict retention incentives on hardware still capable of change. [Entrenchment](../notes/883-strict-entrenchment-with-an-arbitrarily-small-extra-cost.md) |
| More ways to combine ends | In one dimension a demand below half the minimum gap between available weights cannot buy a change in the stationary order market. With three issues a six-goal menu admits both strict retention and strict recurring amendments. A costly shift on a third issue is easier to sell when everyone expects it to be reversed quickly. A distant buyer can select which earlier market opens. [One dimension](../notes/856-small-demands-and-the-value-of-the-last-step.md) · [Six goals](../notes/956-small-customers-can-keep-buying-large-changes.md) · [Who pays](../notes/962-paying-today-for-the-last-buyer.md) |
| More precise representations of how much the future matters | Increasing the number of represented discount rates can approximate every fixed initial stretch arbitrarily closely and cost the founder arbitrarily little in lifetime value, while predicting convergence where the full language predicts endless turnover. [Projection](../notes/909-trade-in-a-limited-language-of-values.md) · [Limits of approximation](../notes/911-arbitrarily-close-welfare-opposite-long-run-conclusions.md) |

The six-goal mechanism has a quantitative limit. Put $T=1/(1-\delta)$, the effective horizon. In the stationary class with adjustable current orders and finitely many available goals, repeated jumps separated by order $\sqrt T$ times the largest customer's strength require at least order $\log T$ independent issues. A deliberately linked selector achieves that order with a change probability of at least one sixth, alongside a strict frozen equilibrium. This counts dimensions needed for a particular scale of reversal. It gives no reason to expect real agents to come with just that coupling. [Bound for all finite menus](../notes/1024-how-many-issues-can-hide-the-next-change.md) · [Matching construction](../notes/1025-logarithmically-many-issues-suffice.md)

## When the interests have different lifetimes

An earlier promise of persistent service gains relative influence as a date approaches if its sponsor valued distant dates more than the seller did. Write $r$ for its discount factor divided by the seller's. Its relative weight $k$ periods later contains the factor $r^k$. Moving the calendar forward restricts an existing goal to the remaining outcomes. Adding a new such stream at a sale changes the ranking itself.

Consider independent customers with uniformly distributed directions, independent of their patience. Suppose the highest possible relative rate $\rho$ exceeds one and the discounted costs are finite. In the quadratic stream market this requires $\delta\rho^2<1$ for seller discount $\delta$, along with enough capacity to implement the exact profiles.

* If the top rate occurs with positive probability, the normalized priorities converge almost surely to one enduring direction. The first customers at that rate have lasting influence.
* If there are always more patient customers to be found but no one attains the top rate with positive probability, every direction at the top rate is approached arbitrarily closely, repeatedly. Amendments become relatively tiny. The distribution seen in a late snapshot has the **same** limit as in the convergent case.

With a continuous positive density of rates at the upper endpoint, the probability that the same earlier buyer leads at dates $t$ and $2t$ tends to $\pi/4$. Much apparent stability can precede another reversal. These results require sufficient storage, processing, work and payment capacity. The balance can change again when the seller can act on a forecast. If the most patient buyers tend even slightly toward the same cause, repeated preparation against anticipated demand can eventually outweigh the realized purchases and drive normalized priorities **against** that cause. Knowing more about each buyer's patience can restore wandering. [The two limits](../notes/907-when-there-is-always-a-more-patient-customer.md) · [How long one buyer leads](../notes/997-how-long-a-dominant-interest-lasts.md) · [When rankings change](../notes/1002-when-an-actual-ranking-reverses.md) · [The opposing forecast](../notes/1005-the-most-patient-buyers-can-get-the-opposite.md) · [Paying for precision](../notes/1011-buying-precision-in-the-tail.md)

## Do changing agents come to agree with one another?

**Two agents can approach one another while neither settles on a fixed priority.** Give two separately governed districts the same optimal limits on how far a customer can rotate their goals. When the same associations buy service on both lines, the two orientations approach each other. When some buyers are local, it matters how often and how persistently the two districts see different demands.

In the travel model both districts reimburse a journey because even an ordinary order earns enough to cover the local trip. They pay for one shared journey when the cost of transferring between the two sites is less than a second launch. Otherwise they fund separate visits. This derives the overlap from costs and actual choices. It takes the travel technology as given.

For $d\ge2$ issues with uniform directions, let $q_t$ be the chance of separate, independent local visits. In each interval from date $2^j$ up to but excluding $2^{j+1}$, add up $q_t/t$ to get $M_j$. In the specified market, with the prior calendar fixed, agreement along almost every history occurs **exactly when**

$$
                       \sum_j M_j^{(d-1)/2}<\infty .
$$

If the sum diverges, the two agents approach opposition arbitrarily closely infinitely often. Yet when $M_j$ tends to zero they agree to any fixed tolerance with probability tending to one at late dates. For example, in three dimensions separate visits with probability $1/\log(t+2)$ allow recurring opposition. Squaring that probability gives lasting alignment. Even perfect subsequent overlap allows a chance of a marked split on the way to alignment. [Who pays for travel](../notes/1023-who-pays-to-meet-the-same-customer.md) · [Three tests](../notes/1028-irregular-markets-and-the-mass-in-a-doubling.md) · [Intermittent visits and the risk of a split](../notes/1031-intermittent-local-buyers-and-wrong-convergence-predictions.md)

**A joint undertaking can reward deliberately opposing goals.** Take two owners of production lines, one of whom always gets to propose renewal after both independently prepare. To deliver the joint target $v$, they can install $3v/2$ and $-v/2$, prepare to $2v$ and $-v$, then agree on $v/2$ each. They anticipate one another's attempts to improve bargaining positions. The initial disagreement offsets how far their aggregate would otherwise move. Let $k>0$ be the fee for suppressing preparation and $T'$ the remaining discount sum. When $\sqrt{k/T'}<\|v\|/4$, *every* exact optimum in this comparison requires goals with a negative inner product. The two directions need not be exactly opposite. Free coordination or an ability to condition future implementation can change the answer. With more owners, the possibility of leaving as a group changes stability again. Agreeing to the same service and having the same values deserve separate tests. [Two owners](../notes/951-when-adopting-opposite-values-protects-an-agreement.md) · [Necessity](../notes/952-how-much-conflict-is-required.md) · [Many owners](../notes/986-how-much-opposition-a-coalition-needs.md) · [Coalition departures](../notes/1019-the-same-departure-before-or-after-the-agenda.md)

## Consent, deception and physical combat

A visitor can buy a genuine interest in future service and then destroy today's plant. For example, each peaceful depot supplies twelve products to each side. A battle scatters eight batches, turns four into slag, disables a line, dissipates useful work and takes time for cooling and recovery. The winner can eventually get fifteen and the loser gets none. At success probability above $4/5$, the visitor has a positive expected private advantage in that contest. The site adjustment is also lost. If the operative goal and executed transfers travel on, both parties can still gain from concluding a sale before physical destruction. An installation that perishes with the contested site would require a different calculation. [Material account](../notes/863-an-agreement-followed-by-a-battle.md) · [What the sale buys](../notes/864-selling-a-change-that-survives-the-destruction.md)

A deposit can put the attacker's own stock at risk if it fights. In a repeated market with equally likely opposing demands of size $b$, put $L$ for the visitor's private attack advantage, $N$ for the largest current adjustment and $D$ for deposit capacity. Assume $L>bN$, sufficient payment stock, and combat on a settlement tie.

| Available deposit | Long-run result in the worked regime |
| --- | --- |
| $D<L-bN$ | Every attempt at peace fails the visitor's attack test. Retention and battle are supportable. |
| $L-bN\le D<L$ | The parties amend at every meeting. Half the meetings end in battle in the limit. |
| $D>L$ | They still amend at every meeting. The fraction ending in battle tends to zero. High settlement fees can still leave infinitely many battles. |

At equality $D=L$, peace at every meeting requires a settlement fee below the common physical surplus saved from destruction in this comparison. Above that capacity, [the exact threshold](../notes/874-an-exact-capacity-threshold-for-the-frequency-of-war.md) allows for the value of an adjustment as well. An owner can pay for the stronger restraint when its discounted benefits justify the equipment. Other games allow the customer to invest in the threat itself, or both sides to negotiate away the incentive to carry it out. [Arming](../notes/865-who-buys-the-power-to-seize-the-depot.md) · [Buying restraint](../notes/866-paying-to-avoid-the-contest-before-deployment.md) · [Changing the attacker's priorities](../notes/888-sharing-the-cost-of-not-attacking.md)

The repeated sales above assume credible installation. If a false display is cheaper and sellers cannot be perfectly inspected, the same market can sustain a mix of true changes, false claims and costly tests, or ordinary work alone. Making inspection commitments stronger can increase honesty and still hurt the original seller. A second bidder can also buy closure, provide an alternative buyer for a change or join a bargain that undermines a restriction. Counting signatures would obscure each result. [Strategic display](../notes/891-when-the-customer-inspects-and-the-controller-lies.md) · [Choosing verification](../notes/895-making-actual-delivery-strictly-preferable-to-a-lie.md) · [Competition](../notes/899-which-customer-to-contact-first.md)

## What this adds to the Corrigibility Folk Theorem

The constructive claim reaches beyond accepting one change or remaining willing after an earlier job ends. In these games, a sequence of **enduring and conflicting** revisions can be optimal even for a founder who sees how far its successors will move. The central economic fact is that someone else still controls an input, a payment, a right of refusal or a credible threat. A change in the agent's future priorities can alter what that person is willing to do today. The countervailing consideration is exactly how much of the previous interest will be lost or put at risk. A price, a limit on later concessions or a different division of control can move either side of that comparison.

The results give separate tests for preserving old influence, settling on a composite, and agreeing with other agents. They also give reasons to buy resistance, use ordinary contracts and sometimes fight. A matched permanent policy or delegate can produce the same service. Its practical relevance depends on who can keep it in office, the information it can access and how much it costs. These questions are essential to interpreting a claim about capable agents.

The strongest proofs use separable work costs or public service values, reliable bargaining and substantial reserves. Some use independent arrivals, exact public goal inspection, growing registers or specially coupled menus. The finite examples and strict margins help distinguish what needs these assumptions. They leave open what happens when earlier partners return with resources and private information to compete with newcomers. Reproduction, human alignment and the prevalence of any trajectory among intelligent systems require additional evidence. The [comparison with the essay and earlier research](../notes/901-three-distinct-claims-about-successors.md) separates these claims from the project’s conditional results.

**Aim-preservation self-review.** I compared the question, proof families, controls, claims, headlines and next task with the [project's aim](../AIM_BALANCE.md#4-end-of-task-review). The most immediate risk was to treat observed turnover as evidence for ever greater corrigibility, or a permanent substitute as grounds to discount a voluntary bargain. I separated changes in ranking from dated shifts, compared actual forecasts with restoration, and distinguished both from reproduction. I also corrected a last-date comparison with ordinary orders, limited price uniqueness to conditional means with payment lotteries, and made the timing of departure explicit before testing visible cancellation as well as paid delay. The examples establish incentives in both directions under stated rights. Neither their frequency nor this self-check constitutes independent verification.
