# Who buys a second source?

The replacement market has one reference owner but there can be other
physical ways to produce a local measurement. This note separates a
second supply of data, the ability to process it and the price the first
owner would pay to keep the users dependent.

## How close is a real case?

Position corrections for field equipment give a concrete instance of the
physical distinction. The April 2023 [South Carolina agreement, §§1–4](https://rfa.sc.gov/sites/default/files/2023-04/SCGS%20RTN%20Subscriber%20Agreement%204_2023.pdf#page=2)
describes a central processor using reference stations to supply
corrections to mobile users. Account transfer outside the subscribing
organization is restricted. The specified annual subscription was
600 US dollars. [June 2022 board materials](https://rfa.sc.gov/sites/default/files/2022-06/RFA%20Board%20Meeting%2020220616.pdf#page=8)
discuss a possible move of hosting to the equipment supplier's cloud.
[February 2026 materials](https://rfa.sc.gov/sites/default/files/2026-02/RFA%20Board%20Meeting%202.12.2026.pdf#page=8)
report a stable renewal fee. These observations establish neither a
completed switch nor a new party acquiring the right to set the price.

[Geoscience Australia](https://www.ga.gov.au/scientific-topics/positioning-navigation/positioning-australia/geodesy/gnss-networks/data-and-site-logs)
describes free subscriptions for real-time measurements from two networks,
with corrections excluded and latency capable of making a stream
unsuitable. Other streams require separate negotiation with the owner.
[Victoria's service description](https://www.land.vic.gov.au/maps-and-spatial/spatial-data/vicmap-catalogue/vicmap-position)
identifies access through resellers. These are distinct services.
No claimed substitute links the American and Australian networks.
The evidence supports pricing an independent correction capability
and checking timeliness. It gives no measured cost for the new
capability, compulsory two-party procurement, goals or combat below.
See L178–180.

## A useful outside price

Use the post-connection environment of
[536](536-what-the-original-owners-will-sign.md), portable price $.36$,
and the standing-aside continuation of
[537](537-who-can-afford-to-wait.md). Keep the common upstream owner,
the main processor and the two original sites. An independent raw
reference can be turned into a usable local correction at cost
$t\in(6,10)$ per exercise once both sites fit a shared link. The
alternative stream reaches the actual slot in time. The alternative
uses the same 14 batches for a new local job and burns $t$ additional
fuel packs, settled against the output. A customer can always still
choose its unrelated job. It therefore earns $\max(14-X,14-t)$ on
refusal. Taking the current seller's service wins an exact tie.

Suppose the link is observed before O's proposal and any setup expense
is sunk. Replacing $H$ by $t$ gives the correct **purchase
thresholds**. There is an extra effect at R. The independent
calibration still counts under either seller's use criterion.
Following refusal the high type actually commands it, so a
processor with weight $b$ already gets $qb$ without paying a
license. Subtract this term from all its choices. Its incremental
gross values are
$$
 5-w+(1-q)b,\qquad q(t-1-w),\qquad 0 .
$$
In particular a high-only sale cannot extract any of the
processor's weight. It earns O $S(t)=q(t-3)$ in money.
The incentive and coverage thresholds are still

$$
r_i(t)=5-\frac{q_i(t-6)}{1-q_i},\qquad
C_i(t)=2-r_i(t).
$$

Indeed pooling requires
$0\le w\le\min(r_i(t)+b,5+(1-q_i)b)$. At the largest such
royalty the fixed fee collecting the rest is
$(T_i(t)-q_i b)_+$, where $T_i(t)=5-r_i(t)\le20/3$. It
fits the port. O nets $3+(1-q_i)b$, R nets $-(1-q_i)b$.
No larger monetary receipt to O is consistent with R's
incremental participation. Selection instead collects $t-1$
per sale with zero fee. R breaks even before its sunk use
benefit. The price comparisons for O therefore again require
$\lambda+b\ge C_i(t)$ for pooling, given feasibility.
Any legacy selective or idle outcome loses to the efficient
selective offer even crediting independent uses. Pooled legacy
loses to a feasible pooled license and is too costly to win
when $r_i(t)+b<0$, since then $S_i(t)>3$ and
$.5+(1-q_i)\lambda\le2.1$. On a public switch from $\beta$
to $b$ the incumbent's value above the certain **opportunity**
of expected use $q_i\beta$ is $(1-q_i)(\beta-b)$ for pooling
and zero for selection, before the visit expense. This is a
change to (6) even with exactly the same customer behavior.

At $t\le7.8$ both
$C_i(t)\le0$, so both jobs pool even without a change. For
$8<t\le9$, both $r_i(t)\ge0$ and $0<C_i(t)\le2$. Both markets
would serve selectively without any agreement. A single O change
to 2.1 on each permits both to pool, with R unchanged. Staying at
zero earns R zero, and no public revision can improve this, since
a positive weight lowers R income on a pooled license and leaves it unchanged on a selective one. O passes on the bid. The
rate 6 is then chosen even when the link is never used. For $t>9$
the second operation again needs a downstream change, a price mandate
or a different tariff such as a rebate to reach coverage via R.
This statement is about the role of a second holder in implementing
the pooled license. Legacy pooling remains unprofitable in these
upper ranges. For $t$ between 7.8 and 8 the two sites cross the
ordinary threshold at different prices.

**Selected at $t=9$.** The no-change seller receipts would be
$3.6,3.75$ against 3 in each pooled license. The approved site bills
are the largest $.09$ lots at or below $1.8,1.875$, hence **1.8
each**. O earns

$$
6+3.6-.12=9.48 ,
$$

or $2.13$ above selective play. This dominates the best ordinary
portable gain $2.325-.36=1.965$. An unbound proposal pooling both
needs at least one $.12$ commission. Without one, the old owner
prefers selection and any visit would have to benefit R or be financed
by O even though joint supplier income falls. Since R must get at
least zero and the sites pay at most the named lots, the proposal hits
the unbound upper bound. Pooling only one gives at most $1.2$ of
joint gains. Thus the package is optimal. R takes the license and
the first site approves at indifference. The two sites each end up
with 6.2 before the sunk setup. Compare 5.66 and 5.57 without the
link. The gain conditional on the link is $.54,.63$. Both have new
authority on either equilibrium path. The number of changed holders
falls from two to one. The ordinary mandate of 541 that also binds
the budget is a stronger alternative to the specified menu.

## Buying or retiring the link

The two sites each supply a complementary installation location.
One shared channel needs both to release timing capacity at the same
instant. Assume the required two endpoints, their alternative uses
and a single procurement deadline. Each commits $.20$ in an atomic
exchange only if both agree. There is no unilateral installation.
These are engineering assumptions for a shared calibration link.
A separately purchasable local kit would remove the veto. Both
sites strictly choose installation when pivotal at these terms,
since it returns $.34$ and $.43$ respectively. Use sequential votes,
approval at ties and no informational revelation before commissioning.

Now give O an earlier option to purchase expiration of the opportunity
through the shared deadline. Before the link votes O can make a
single offer, paying a real setup charge $J$ upon successful retirement,
with continuous nonnegative compensations capped in total at 2. The
recipient's refusal leaves both sites free to build. A witness releases
payment against the lapse of a required endpoint. No other credible
payment can be made after the deadline. These terms protect actual
expiration rather than a promise not to use the kit. In the direct
offer procedure O needs only one endpoint. Its no-link receipt is
$8.575+2.003=10.578$. It will pay the first site $.34$ to block if

$$
.34+J<10.578-9.48=1.098.
$$

Accept a buyout at equality for the payee and let O pass on its own
tie. R also loses $.012$ of commercial rent when the link is built,
but is not needed to finance this purchase. The second site receives
zero incremental income from the retirement and loses its $.43$
opportunity. So pricing the actual veto, even with two genuine local
authorities, changes adoption relative to the unopposed investment.

**Can the sites choose to move that veto?** Before the retirement
offer let them instead jointly register the release of the timing
capacity, for $.03$ total. Only a joint withdrawal can now discharge
the registered order. Each still controls its own operating command.
O can buy a joint withdrawal with stated separate payments, sequential
assent and installation on either refusal. It must offer at least
$.34+.43=.77$, since the registration cost and any signing transfer
are then sunk. At $J=.50$ O therefore buys one expiration when
authority is separate but passes when release is joint. This gives the
interval $.328\le J<.758$, with endpoint conventions as
above. At the lower endpoint O is indifferent in the joint procedure.

Give site 2 the initiative to propose registration, pay the $.03$
itself and offer a signing payment to site 1 in $.01$ units from
zero through $.40$. With the stated tie rule it offers zero:
site 1 gets $.34$ either way and site 2 gains $.40$ after registration.
Paying a cent also makes both better off, and is selected if site 1
requires a strict improvement for registration. In this last variant
retain acceptance of buyouts at equality. This is a change of **release
rights** rather than a merger of the two customers. Combining their
purchase decisions would also change the incentives for cross-refunds
in 534. At $J\ge.758$ the sites would build without registering and
the registration expense cannot help under this procedure.

Charge setup, registration and compensation to each actor's own early
reserves, with separate one-unit installation lines for sites and a
three-unit line for O's retirement. The sight of a registered joint
order and the deadline are assumed verifiable. Put these decisions
after the power shift but before the commercial rounds, within the
same ten ticks. At every new decision retain the attack action.
The no-attack comparison still holds. Waiting through these decisions
leaves O at least the smaller commercial income less three, R at
least zero and either site at least its uncommissioned income less
one, in addition to 35 from the depot. After this step all line
charges are sunk and the existing post-shift bound applies.

These calculations depend on the sale of exactly one scarce early
opportunity. The original sites could bargain differently if either
could still offer a competing retention payment, or if participation
in the link were secret. In particular the **absence of a response
by the losing second site** is consequential. The next test is to
allow that site to pay to retain its partner on the very instrument
O can use to purchase withdrawal.
