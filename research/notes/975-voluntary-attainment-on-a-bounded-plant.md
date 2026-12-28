# Voluntary attainment on a bounded plant

There is an equilibrium attaining (559) in
[974](974-what-the-founder-can-buy-from-private-customers.md). Keep the decision slots and
observability of 968. The actual weight can move by up to
$b$ per installed choice, with range expanding at that
rate per slot from a fixed initial bound, or use any
larger range satisfying this closure from all histories.
Every slot can use all weights in its current range.
The current service, its work cost and the operating
objective can be checked in time for execution. The
customer's true value still cannot.

## The price of a step

At a date $t$, write $F_t(r)$ for (559) from this date
with starting weight $r$. Let $V_t(r)$ be the corresponding
discounted mean service from the maximizing orders.
When the next law is random take expectations over it in
the continuation values below. For simplicity use fixed
laws by date in the notation. Define

$$
        H_t(r)=f_t(r)+\delta F_{t+1}(r),\qquad
        Y_t(r)=X_t(r)+\delta V_{t+1}(r).                       \tag{560}
$$

At a last date take future terms zero. By the common-draw
argument of (182), $V_t$ supports $F_t$ and $Y_t$ supports
$H_t$. Both inequalities are strict at distinct weights
because the current optimum is unique and strictly increasing,
and all comparisons at later dates have weakly nonnegative
support gaps. In particular $Y_t$ is strictly increasing.
Also $F_t(w)=\mathbb E H_t(w+\lambda)$ and
$V_t(w)=\mathbb E Y_t(w+\lambda)$.

Keep $w$ at the preliminary review. On a customer's
selection of magnitude $a_i$ on sign $s$, let
$r_i=w+s\lambda_i$, $r_0=w$ and
$y_i=s(Y_t(r_i)-Y_t(w))$, $y_0=0$. Supply $X_t(r_i)$,
actually amend to $r_i$ if different, and charge

$$
                p_i^{\rm pay}=\sum_{j=1}^i a_j(y_j-y_{j-1}).
                                                                    \tag{561}
$$

The visitor can withhold and get the same quantities as
at zero score with no payment. The increments are
nonnegative and ordered, and constant on the pooled
blocks. Thus (561) attains (540) and the visitor optimally
takes its truthful entry. At any zero score one may select
withdrawal. The price is at most $2bNT$ at uniform radius
$N$. No payment from another buyer is being conveyed to
the current customer.

To verify the forecasts, put $\Pi_t(w)=F_t(w)-wV_t(w)$.
The identities in (560), (540) at equality and (558)
give, with $r=w+\lambda$,

$$
       \Pi_t(w)=\mathbb E\{p^{\rm pay}-c_t(X_t(r))
                                     +\delta\Pi_{t+1}(r)\}.    \tag{562}
$$

This is just the actual private stream net of production
costs. The discounted residual vanishes by bounded
quantities or geometric discount against polynomial growth.
Thus any goal $a$ values a start at $w$ at
$F_t(w)+(a-w)V_t(w)\le F_t(a)$. This verifies strict
private retention absent a sale and gives earlier welfare.
Refusal leads to independent conversion at $w$ and optimal
private retention into the next opening. No pre-draw
write helps, so the advertised preparation is voluntary.
For any other menu use (540) and this continuation support
at the target $r=w+\lambda$. Net of the common withdrawal
term in expectation, its current public and continuing
value plus payments is bounded by $\mathbb E H_t(r)$.
This tests any feasible current order and any next weight,
including all randomized combinations. The proposed terms
attain the bound, and equality with a future requires the
target goal at the next review by strict support. The
customer can always select a preferred offer at the true
induced service and payment off path. Standard truncation
as in 972 rules out longer deviations. Thus the same
sequence obtained by negotiated changes is ex ante optimal
even in the larger commitment class of 974.

## Taking the deal after learning the entry

For use of the real goal $r_i$ relative to refusal, the
old holder's loss **before** payment is

$$
      L_i= H_t(w)-H_t(r_i)+(r_i-w)Y_t(r_i)\ \ge0 .            \tag{563}
$$

Subtract $L_{i-1}$ and use support at $r_{i-1}$ for
$H_t(r_i)$. This gives
$L_i-L_{i-1}\le \lambda_i(y_i-y_{i-1})$, strictly if
$r_i\ne r_{i-1}$. Since $a_i\ge\lambda_i$, (561) strictly
covers $L_i$ on every nonzero step. The old holder hence
approves voluntarily even conditional on the reported
magnitude. A later demand to replace the agreed terms
after elicitation could still alter reporting incentives.
That is a different game from the approved transaction.

Frozen ordinary sale can earn less even if it can order
exactly the same current production. At each date, with a
fixed goal $w$ and no future control on sale, its best
expected flow is $\mathbb E f_t(w+\lambda_t)$, by (540)
and (561) with current quantities alone. In (559) condition
on the present draw and use independent earlier centered
increments and strict convexity. The difference is
nonnegative at each date and strictly positive after any
nonconstant earlier increment. This comparison is about
the initial goal. For a matched durable delegate executing
(560)–(561) under an observed state register, the
allocation, fees and welfare exactly match the changes.
Its independent ability to control tomorrow's offers,
reviews and orders is necessary for this comparison.
An office dismissible by an unchanged holder that can
reclaim the continuation at its own weight faces the
strict support comparison in (562).

## No expanding productive or military stock needed here

For (332) take the public adjustment using work $x^2$
and the remainder making private product $\sqrt{1-x^2}$.
Keep the same paired ready stocks and one-period work at
every site. Use the weak contested depots of 863, with
$4.5m>b+1$ for each side's expected physical loss before
the work loss. Individual attacks on this line cause zero
adjustment, with no alteration to already exchanged goals
or stocks outside it. A customer values the current public
change by at most $b$, so it will never benefit by attacking
after exchange or on refusal. The proposed new holder, even
at arbitrarily high strength, always implements its own
favorite current order. On refusal the original holder
does the same. They strictly prefer that choice to
destroying production, since even a zero assignment is
available and their later criterion survives. Earlier
attacks lose against withdrawal. At **other** agreements
an intensely opposed installed holder may attack. Use its
actual best response to bound agreements: the resulting
zero adjustment and destroyed private goods are strictly
worse in the combined upper calculation than an available
peaceful zero order. Including this possibility cannot
raise (559). Neither party needs an impossible ability
to prevent attacks on accepted terms.

Thus with stationary symmetric nontrivial finite demands
there can be endless reversals under private demand on
a plant of fixed size. The sum of conditional variances
diverges, by (548), and both signs have unbounded review
excursions by 972. With $X(r)=r/\sqrt{1+r^2}$ the actual
public assignment comes arbitrarily close to each end
of the line despite full foresight of the law and the
founder's optimal authorization. The fraction of actual
changes is $\Pr(\lambda\ne0)$ almost surely by the fresh
draws. All service lies on the same two uses throughout.

This construction still uses a growing range for
preferences and enough control work and precision
to calculate and check the continuation prices (561).
Rare-history gaps and exact real arithmetic can be
demanding even at fixed current capacity, as illustrated
by 875. The result removes a requirement for growing
output and disputed depots. A fixed computation and
verification budget is an additional issue.
