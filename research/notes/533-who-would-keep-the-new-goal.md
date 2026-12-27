# Who would keep the new goal?

[532](532-who-can-lower-the-renewal-price.md) leaves a case where the
operator has reason to withhold service even when the owner gives away
its input. Give **each** party a choice about valuing actual local use.
A royalty can then transfer the value of a new preference to somebody
else. This creates a reason to revise the preference **under that very
preference**.

## A downstream change and an upstream response

Fix one market. O has weight $\lambda$ and R has weight $b$ on successful
local use, regardless of provider. All other terms are as in 532, including
the consequence of refusing a license after O has committed the window to
that route. We assume enough discretion over output to bear losses up to
the allowed weight $\bar b$ on one delivery in addition to the liquid
port budget. Think of a processor that can forgo its own completed product
to meet a toll at delivery but cannot use that future product to pay an
early fee. A late payment can be passed directly from the delivery counter
to O. The cash distinction matters. Restrict royalties to covered bills,
$w\le H-c+\bar b$, with an option to decline an uncovered sale. The
maximizing quotes below fit. The port budget $B$ is a technological or
separately imposed **limit**, unchanged by transfers of earlier product
to R. Relaxing this distinction requires repricing the new limit.

R now maximizes the expressions in 532 with $c$ replaced by $c-b$. Hence
the pooling royalty cap rises by $b$, the port margin at the cap remains
$T$, and O can charge $H-c+b$ on a selective license. Write

$$
E=(T-B)_+,\qquad P_0=L-k-c-E .
$$

$P_0$ is an accounting intercept even if $r<0$. Under the earlier tie
rules the alternatives are

| Route | Available | O income | R income | Coverage |
|---|---|---:|---:|---:|
| New processor, selective | always | $S+qb$ | $-qb$ | $q$ |
| New processor, pooled | $b\ge-r$ | $P_0+b$ | $E-b$ | 1 |
| Legacy, pooled | always | $P_D$ | 0 | 1 |

Add the operative weights times coverage to get current utilities.
Selective legacy and idling remain dominated for O. In particular on either licensed route the increase in O's income at fixed coverage
equals R's added weight times coverage. R's criterion is genuine even then. It prefers to
sacrifice product for use where the original would refuse. The site sees
no retail saving on that branch, so financing the change for its own sake
would require some additional motive.

Suppose throughout the next result that

$$
S-P_D>(1-q)\lambda. \tag{4}
$$

Even an unchanged processor then beats pooled legacy by offering O the
selective alternative. This isolates an actual change of processor.
Comparing O's two remaining payoffs gives the least effective weight at R,

$$
m=\max\{0,-r,(S-P_0)/(1-q)-\lambda\}. \tag{5}
$$

Pooling occurs exactly at $b\ge m$. The two added weights substitute
one for one in the last term. **Only the downstream change** can cover
$-r>0$ with a nonnegative royalty in this tariff class. A funded rebate
from 532 or a credible retail mandate changes that restriction. Without
(4), one must compare the legacy row too. In particular, if legacy pools,
selecting it over the pooled license may leave R out of production while
still satisfying its goal.

## Revision before the royalty

A public handover precedes quotations. R holds an installed weight $\beta$
and can retain it or replace it by any $b\in[0,\bar b]$, observed by O.
A replacement costs $x>0$ out of personal resources, including testing,
switching work and delay. Initial installation is already sunk. The
replacement also covers an observable ordinary manager that behaves as
$b$, at the same or higher cost, with the incumbent evaluating under
$\beta$. A cheaper manager would lower $x$ for that action. At the last
quotation and price decisions there is no further strategic benefit from
paying to change the criterion if this cannot alter another party's prior
move or downstream rule. Each holder can already choose the act best by
its current lights. This argument covers O's revision **after** seeing
$b$, and R's after seeing the license. A preemptive move by O before the
public handover could change R's behavior and is a separate game.

For $0<m\le\bar b$, the current R values the two possible continuations
before revision cost at

$$
V_\beta(b)=
\begin{cases}
q(\beta-b) & 0\le b<m,\\
E+\beta-b & m\le b\le\bar b .
\end{cases} \tag{6}
$$

Subtract $x$ on a switch. This prices the entire interval of replacement
criteria. Each piece decreases, so the only serious challengers to keeping
$\beta$ are zero and $m$. On an exact net tie keep the incumbent, then
prefer greater coverage and the edit over a matching appointment. For an installed pooled criterion $\beta\ge m$,
retention is equivalent to

$$
x\ \ge\ \max\{\beta-m,\ q\beta-E\}. \tag{7}
$$

The first term is the gain from trimming the bonus and buying the same
service more cheaply. The second is the gain from selling less and escaping
the higher royalty. At $\beta=m$ the actual hurdle is $(qm-E)_+$.
Starting unchanged, R instead installs $m$ unilaterally precisely when
$E-m>x$. If $m=0$, all choices pool, with zero the cheapest. If
$m>\bar b$ all choices select, with zero again cheapest. These cases
follow directly from (6) on the nonempty piece.

The unilateral case can arise. Take $H=10,L=6,c=1,k=2,d=5.5,q=.5$,
$B=3$, $\lambda=2.5$. Then $E=1$, $P_0=2$, $m=.5$, (4) holds and
at $x=.2$ a processor starting from zero buys the change for a net
monetary gain $.3$. It captures part of a rent it could not previously
earn. This is a response to O's given weight. It does **not** count as a
joint signature by the site and R. For $\lambda=0$ in this example
$m=3$ and the same starting processor keeps zero.

## Can a thinner reserve help?

Use $q=.6$, $H=10,L=6,c=1,k=2,d=5.5$, so $-r=1$, $T=6$, $S=4.2$.
Take $\lambda=4$, $\beta=1$. Condition (4) holds. To pool with this
installed pair requires $E\le .8$ by (5). Then $m=1$ and (7) requires
$E\ge .6-x$. At $x=.05$ the exact band in which the installation survives
and covers both types is

$$
.55\le E\le .8,\qquad 5.2\le B\le 5.45 .
$$

At $B=6$ the site would get full service if R kept the goal. R changes
back to zero, O quotes 9 and R charges 10. The successor values this
selective service at $.6$ gross against zero from staying. At $B=5.3$
R would give up $.7$ of current value for only $.6$ before revision
cost. It keeps the change. O quotes zero plus $5.3$ up front, R charges
6 and everyone can operate. O earns $3.3$ and R earns $-.3$ under
their original monetary measures. Their combined original sacrifice is
$1.2$, below the site's $2.4$ ex ante gain. At $B=5$ even the installed
pair would get a selective quote. R can avoid paying for its own concern
by reverting. These are comparisons of externally given reserves. They
give no agent power to reduce a credit line without evidence that it can
commit to the reduction.

In general with $\beta=-r>0$, (4) and $x>0$, the corresponding interval
in retained rents, intersected with $[0,T]$, is

$$
q\beta-x\le E\le (1-q)(\lambda+\beta)-(S-L+k+c).
$$

The upper end comes from O, the lower from R. Within it, increasing $B$
can transfer resources from R to O with no new product. Past the upper
credit limit the transfer can cost the site access. Adjusting both
weights to the cheapest effective pair or arranging a return payment can
alter the interval. The strongest limiting conclusion here concerns
**retention by the current R in the specified revision order**.

## Side offers

In the pooled case with $\beta=m>0$, let O bid to induce a public return
to zero before the quote. Its gain before paying R is

$$
S-P_0-\beta-(1-q)\lambda\le -q\beta .
$$

The inequality follows from (5). R gains at most $q\beta-E-x$.
Thus even an unrestricted bilateral payment between these two cannot
make a joint return to zero strictly beneficial to both in this case.
But R acting alone can erase the bonus when (7) fails. O would then
lose at least $q\beta$, enough to make an enforceable **retention**
payment of $q\beta-E-x$ if feasible. A payment based just on the old
installation, made before the last public switch, is sunk in (6) and
cannot do that work. A funded conditional transfer, its timing and the
incentives to use it are the next test.
