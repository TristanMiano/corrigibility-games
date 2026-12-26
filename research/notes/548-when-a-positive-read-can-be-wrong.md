# When a positive read can be wrong

A missing read in [547](547-who-wants-the-last-read-public.md)
cannot impersonate a success. Here both controllers can generate
each reading. This changes equilibrium selection even for an arbitrarily
accurate test.

## A public reading with overlapping support

Keep the one-site commercial decisions, $\beta=1$, $\lambda=2.1$
and the binary visit. Write K for keeping and Z for restoring. The
public test now passes with probabilities $a,b$ respectively,
$1>a>b>0$, $d=a-b$. A possible cause is a read of a diagnostic
operation on imperfectly sampled inputs. The diagnostic does not
consume the commercial window. It measures the installed state
through a noisy transducer, not by asking a strategic controller
to guess the desired answer. A processor that can fabricate the
sample needs a different game. Pay $y\ge0$ on a pass regardless
of truth. O incurs $.02$ for making a positive bid, no setup for
no bid. Allow mixed strategies on best-response ties in the revision
and quote subgame, retaining the pricing and acceptance conventions
**inside** each tariff.

At posterior probability $t$ of K the commercial upper envelope in
547 simplifies to

$$
\max\{At,S\},\qquad A=6.1,\quad S=5.46.
$$

Call the two responses D (dedicated license, fee 6 at zero royalty)
and S (selective tariff at royalty 9). The middle line in 547 is
strictly below that envelope. Let $\theta=S/A$. Write $z_+,z_-$ for
the probabilities of D after pass and failure. The pre-visit processor
values either configuration at zero under D and at $.6$ under S,
excluding test payments and costs. That comparison includes refusing
an unprofitable license after restoration. It values local use regardless
of provider. Its difference Z minus K is

$$
.6d(z_+-z_-)-.12-dy. \tag{20}
$$

A high probability of a pass under K can prompt a change *away*
from K when the quote following a pass leaves R with less value.
But in a pure K equilibrium both readings are attributed to K.

## All retention rates in this binary continuation

Let $r$ be the probability of K. Define

$$
r_L=\frac{\theta b}{a(1-\theta)+\theta b},\qquad
r_H=\frac{\theta(1-b)}{(1-a)(1-\theta)+\theta(1-b)},\qquad
z=\frac{.12+dy}{.6d}.
$$

Both readings occur at every prior. By Bayes' rule the pass posterior
reaches $\theta$ exactly at $r_L$, the failure posterior at $r_H$,
and $0<r_L<r_H<1$. Both posteriors increase strictly. The equilibrium
retention rates are

| Condition | Rates |
| --- | --- |
| $z>1$ | 1 only |
| $z=1$ | 1 and every $r\in[r_L,r_H]$ |
| $0<z<1$ | $1,r_L,r_H$ |

**Proof.** At 1, both readings lead to D, making K strict by (20).
At zero both lead to S, again making K strict, a contradiction.
In the interior R must be indifferent so $z_+-z_-=z$. To the
left of $r_L$ or right of $r_H$ the difference is zero. Strictly
between them it is 1. At $r_L$ the pair $(z,0)$ works whenever
$z\le1$. At $r_H$ use $(1,1-z)$. These exhaust all best responses
in terms of coverage and payoffs. In particular a pure hidden return
to zero cannot be sustained by a belief making one reading conclusive.
The exact-read endpoint $a=1,b=0$ falls outside the proof. With no
payment it induces actual restoration by (19), even though a pure
retention equilibrium persists arbitrarily close to the endpoint.
That endpoint is a real discontinuity in available inferences.

For $a=.9,b=.1,y=0$ the lower and upper mixed rates are $91/187$
and $2457/2489$, and $z=1/4$. The clearance rule D causes a
denied license when the actual controller is Z. In general let

$$
D_K=r[az_++(1-a)z_-],\qquad
D_Z=(1-r)[bz_++(1-b)z_-].
$$

Then local coverage is $.6+.4D_K-.6D_Z$, changed-and-served
probability is $.6r+.4D_K$, and original R income is
$-D_K-.12(1-r)+y[b+dr]$. The site receives an award above 7
only on $D_K$. At $r_L$ with no payment,
$D_K=.225r_L,D_Z=.025(1-r_L)$. A genuine pass on retention leads to service under D. A false pass
after restoration leads to refusal under that same quote.
Neither the successful jobs nor the positive readings alone count
retained goals.

## What would O pay for a guaranteed result?

Allow bids in hundredths up to $.50$. Take the same $.9,.1$ test.
At every bid below or equal to $.45$ an assessment with $r_L$
remains available. Its O value before the bid expense equals $S$:
at the pass O is indifferent, and at failure it takes S. This is
also a lower bound on gross continuation value at every equilibrium
because O could always take S. At zero bid the lower bound is
attained. Every positive bid up to $.45$ earns **less** than that
in at least one equilibrium. At $.46$ and above only K survives,
and the least such bid earns $6.1-.9(.46)-.02=5.666$.
Hence the best guaranteed payoff over continuation equilibria is
achieved at $.46$. This is also actual optimal bidding in the
specified selection that uses $r_L$ whenever available. With selection
of K at every bid O instead passes. A guaranteed-payoff comparison
alone cannot identify the equilibrium played.

## A different processor can take the work

Suppose a competing ordinary processor E is reachable in the same
window and uses $.5$ of processing fuel in place of 1. It signs
the same kind of two-part tariff, has no change in goals and no
time for a new public appointment after it is contacted. Include
a reserved quote line as common overhead. With this cost $r$ of
532 (the pooling royalty limit) is $-.5$. Even at zero royalty E
selects. O can take its entire operating surplus at $w=9.5$.
The alternative gives O $.6(10-2-.5+2.1)=5.76$.
A motivation would be spare capacity on an adjacent processor
with a cheaper conversion process and only its standard tariff
interface ready. A quote to either firm now uses the single port.
The comparison varies access to this entrant exogenously.

The proof above applies with $S=5.76$ and a higher $\theta$.
The new selective alternative also gives the current R $.6$ of
local use utility and zero commercial income whether K or Z.
The same mixed-strategy test applies, but the best sure retention
bid would still earn just $5.666$. Now O passes under the
lower-rate selection and the guarantee test. Under that selection
actual retention is $r_L$ computed at the new threshold and E
works with probability $1-D_K-D_Z$. The sale gives the user 4,
or the user exits. In contrast under the high pure selection
the original pair retains the goal and E stays idle.

Keep the post-shift attack option. With E present give it the
external line and standing of N in 544, with no sale or fit
payment. Its selective license has no port fee and no operating
loss. The one-site bills and bid remain inside the same protected
margin. Thus the calculations change supplier choice and service
with a peaceful continuation. An applicant able to choose which
test O sees, or to pay to suppress a contrary result, can change
both the inference and the decision to shop for a processor.
