# Choosing how many future partners to find

[908](908-a-single-customer-can-decide-convergence.md)
allows buying one unusually patient initial customer.
What if there is **no accessible maximum**? Increasing
capability might let the seller search for ever better
partners to reshape its preferences, even while older
and older purchases dominate the criterion at each
negotiation.

Use (618) and the quadratic negotiation in
[905](905-the-exact-price-of-an-enduring-concern.md).
The site can complete one appointment before production.
Before making contact the seller chooses the number
$m\ge1$ of local records to inspect at cost $k_t>0$
for each after the first. It can skip the appointment.
Inspections are simultaneous, sampling independent
rates from a large fresh directory. Records contain
verifiable duration or survival information. The
seller chooses one of these partners, before learning
directions. A long-distance transmission commits
the site to this one line this period. A contacted
customer can decline and may have the right to
counterpropose as in 908. Blocking the transmission
does not reopen the other lines in time. There is
no bidder participation needed to list a public
record. This makes no claim about equilibria of
competing auctions where a losing buyer can pay
to divert the appointment.

## The incentive to search

Give the seller a private stock to fund the chosen
inspections, bounded for example by $1+g(\rho)$, and
cap feasible numbers accordingly. Take deterministic
$k_t$ known to all and provide the corresponding
scan resources. The plant, language and attack
opportunities are those of 904–905, with the **same**
maximum physical stakes whichever partner is chosen.
The scanner's energy can be reserved, with extra
inspections using material otherwise available for
private product. If improving the scanner also improves
production or seizure this is a comparative parameter
exercise until the wider technology is specified.
Pre-contact fighting here can erase only current
adjustment and costs more than that benefit. At this
stage no losing record has an active party at the
plant. After contact every earlier attack comparison
still applies.

For any informed buyer, the value of making the
appointment instead of leaving the line idle is
$b(r)=\min(g(r),c)$ to the incumbent, where
$g(r)=1/[2(1-\delta r^2)]$ and $c>0$ is the
counterproposal cost. This is independent even of
current disagreements. The seller selects the
highest rate, breaking ties of value that way.
Given $m$ inspected rates let $M_m$ be their
maximum. Put $v_m=\mathbb E b(M_m)$ and
$D_m=v_{m+1}-v_m$. Choose the smallest optimizer.
Then
$$
  m_t=\min\{m\ge1:D_m\le k_t\},\qquad
  D_m=\int_0^{b(\rho)}
          Q(y)^m(1-Q(y))\,dy,\quad Q(y)=\Pr(b(r)\le y).
                                                                  \tag{637}
$$
Indeed integrate the upper tail for a maximum.
The differences are decreasing to zero, strictly
until zero for a nonconstant distribution. Thus
every charged inspection in the solution has
strict marginal benefit greater than its cost.
In total the fees are bounded by $b(\rho)-v_1$.
The free first draw gives strictly positive
surplus, so skipping is worse. A current-order
control and both parties' other alternatives
after contact are priced as in 905.

There is a consistency issue. Future inspection
choices might depend on the newly installed
priority, changing what a buyer will pay. In
this equilibrium the solution of (637) is the
same at every profile at a given date. Thus
selected profiles remain independent across dates
and mean zero at every horizon. Replace the
constant visitor term of (380) from any date
$t$ by
$$
         \sum_{j\ge0}\delta^j
           [v_{m_{t+j}}-k_{t+j}(m_{t+j}-1)].                   \tag{638}
$$
It is bounded, and cancels for any two initial
profiles. The forecast, quadratic gap, incentive
to stay with the amended criterion and price
calculation are unchanged. In particular this
verifies the continuation assumed in deriving
(637), including deviations to other search
depths. Summable discount bounds permit truncation
of a sequence of deviations while retaining
control. Any pre-contact change solely for this
appointment is assessed before changing. Before
direction is known the chosen response for any
initial profile yields that profile in expectation
on the public goods, and the same private increment
(638) above its quadratic optimum. Entering with
a different profile incurs the quadratic gap.
A new module that could observe the direction,
replace the contact and condition **refusal**
on the revealed information would change the
game.

## Search depth at low cost

If $c\ge g(\rho)$ put $L=\rho g'(\rho)>0$ and
write $C$ for the constant $c$ of the tail law
(618) to avoid a clash with counteroffer cost.
Near the maximum $b_*=g(\rho)$,
$1-Q(b_*-x)\sim C(x/L)^\alpha$. Then
$$
  D_m\sim K m^{-1-1/\alpha},\qquad
  K=\int_0^\infty C(y/L)^\alpha
                         \exp[-C(y/L)^\alpha]\,dy .
                                                                  \tag{639}
$$
In (637) set $x=m^{-1/\alpha}y$. Near the endpoint,
$m(1-Q)$ lies between positive constants times
$y^\alpha$ and $Q^m\le\exp[-m(1-Q)]$, giving an
integrable bound. The remaining part is exponentially
small. This proves (639). Thus as $k_t\to0$ the
chosen search depth satisfies
$m_t\sim(K/k_t)^{\alpha/(\alpha+1)}$, by the two
adjacent inequalities in (637).

If $\operatorname{ess\,inf}g<c<g(\rho)$ then
$q=\Pr(g(r)<c)$ lies strictly between zero and one.
Now $D_m^{1/m}\to q$. For the upper bound use
$Q\le q$ below $c$, and for the lower integrate
on a fixed interval just below $c$ where
$Q\ge q-\epsilon$ and $1-Q\ge1-q$.
Thus $m_t\sim\log(1/k_t)/|\log q|$.
When $c\le\operatorname{ess\,inf}g$ the optimal
depth is one even at arbitrarily small positive
prices. In the interior case all sufficiently
high rates give the seller the same value. Actual
selection among them is consequential for the
subsequent goals. The value result holds across
ties, the rate distribution below uses the
specified most-patient selection.

Learning only a **rate** at selection has no
preparatory value for the symmetric orientations
here. This premise becomes important with even
a small correlation between patience and the
direction a partner wants.
