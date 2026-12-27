# Why an owner pays for a more accurate test

In [548](548-when-a-positive-read-can-be-wrong.md) a public appointment
that is certain to work can leave an owner rationally treating **both**
readings as evidence of retention. Give the appointment a real risk of
failing before the visit, and let two laboratories compete to classify
the operative controller. This creates a reason to buy a test even if
the test sometimes motivates the very reversal it measures.

## Delivery, evidence and maximal retention

Use the binary revision game of 548 with $\beta=1$, $\lambda=2.1$.
The appointment attempts a real change at R. With probability $p$ it
reaches the operative decision maker, who can then keep or restore.
Otherwise an incompatible spare with the original zero criterion has
taken over the window. It cannot activate the new criterion in time.
It sees this failure and can refuse any license or choose its own
price. Its operational choice is Z. A redundant reset to zero would
only cost it work. The public appointment alone does not distinguish
the two cases. No extra chance of an independent private signal or
late communication. This is an assumption about the deadline for
fitting a replacement, not a consequence of the agent's self-knowledge.

O can buy a test **before** the private visit, seeing only $p$.
The test reads after the visit, always returns one public answer,
and applies the probabilities $a,b$ from 548 to the current state,
including failed appointments. Neither R nor a laboratory can choose
which results reach O. Evidence can support an immediate payment
$y$ upon a positive reading. The same $.02$ cost applies to a positive
bid. O then prices the actual license optimally. Without testing no
payment or read is available. A private visit then has no strategic
value because D or S gives identical pre-visit value under either
response and a visit costs $.12$. Thus the actual changed fraction
is $p$, and O quotes on that prior.

Write $A=6.1$, $S=5.46$, $\theta=S/A$. With the ordinary rival E
already present use $S=5.76$. Take

$$
r_L<p<\theta<r_H,\qquad .12<.6(a-b).
$$

Here $r_L,r_H$ are calculated separately for each proposed test and
outside option from 548. Let $r$ now denote the unconditional chance
the operating R is changed. The fit ceiling is $p$. If the appointment
takes effect, (20) is unchanged. If it fails, no current actor can
make that choice. Therefore:

* For $y<y_* = .6-.12/(a-b)$, the **only** rate is $r_L$.
  At $r=0$ successful installations would keep, and at $r=p$ they
  would restore, since O then uses D on a pass and S on failure.
  Interior indifference and the posterior thresholds force the lower
  mixed solution of 548. The probability of keeping **conditional
  on a successful installation** is $r_L/p$.
* Above $y_*$ the only rate is $p$. At equality every rate in
  $[r_L,p]$ works. Use $r_L$ on that tie when computing guaranteed
  retention. This convention also describes one assessment after
  every possible bid. The owner can force $p$ on a cent grid by
  offering the least grid point $y^+>y_*$ if it fits its reserve.
* At the lower mixed solution the owner's gross value is $S$.
  A positive bid preserving that solution cannot pay for itself.
  At $p$ all passes lead to D and all failures to S. The probability
  of payment is $P=pa+(1-p)b$. The value of purchasing this test
  **before** paying its supplier, relative to no test, is
  $\max(0,V)$, with

$$
V=(A-S)pa-S(1-p)b-y^+P-.02 . \tag{21}
$$

To verify the formula, true passes improve O by $A-S$ per case.
False passes induce the dedicated license which is rejected, yielding
zero in place of $S$. Other cases keep the selective option. Both
the conditional reward and setup must be paid. This result assumes
$y^+$ is available. Otherwise take value zero in this assessment.
With a positive test fee and $V\le0$, inducing **more mistakes**
by buying the test and making no bid would earn less than abstaining.

## Two suppliers

Let $p=.89$, with a maximum conditional payment of $.50$. L can
deliver $(a,b)=(.8,.2)$ at operating cost $.005$, H can deliver
$(.95,.05)$ at cost $.04$. Arithmetic uses the following values
with no rival processor.

| Laboratory | Least sure bid | Payment probability | Gross pricing improvement | $V$ |
| --- | ---: | ---: | ---: | ---: |
| L | .41 | .734 | .33556 | .01462 |
| H | .47 | .851 | .51109 | .09112 |

Both satisfy $r_L<p<\theta$ as is also apparent from the positive
gross improvements. For L, $.40$ could win under another selection
at exact indifference. For H the cent grid already misses the tie.
Each test's value is computed after optimizing the response to it.
The value difference is not the change in predictive accuracy times
a constant price.

Give the laboratories a sequential, public price competition with
verifiable specifications. H first decides whether to spend a setup
cost $k$ for the slot. Then L quotes at least its operating cost or
withdraws. If built, H quotes after L with the same restriction.
O buys the largest positive net benefit, breaking a tie between
suppliers toward H and taking an exact zero surplus purchase over
no test. On indifference H quotes to sell, L quotes cost if it
cannot profit even by deviating. No restriction to cooperate is
needed: a price below operating cost that actually sells would
lose money. L is a running laboratory with no avoidable entry cost.
The ability of a new entrant to see a posted price, secure a slot
before demand and charge for verifiable precision are premises.

H beats **every** feasible L price because
$.09112-.04>.01462-.005$. At L's cost the most H can charge and
win is $.09112-(.01462-.005)=.08150$. L cannot win otherwise and
the stated tie rule pins down its price. Thus H enters if
$k<.04150$ and earns $.04150-k$. Without H, L charges $.01462$.
At a tie for entry take no build. If L withdrew on a zero-profit
tie H could charge its standalone value instead. The lower entry
threshold is therefore conditional on how L behaves when it cannot
profit. The service delivered at $k=.03$ survives this particular
ambiguity. If H must post first and L can undercut, a cent or
smaller money grid and the purchasing tie would need repricing.

The calibration procedure could use a more discriminating load test
at the actual input port, with a larger one-off installation for H.
The numbers assume a reliably different distribution on the delegated
decision. A label that reveals only that somebody attempted an edit
cannot supply these probabilities. O can buy the stronger procedure
because of the money at stake in the next quote. H can recover real
work because its incremental value survives the other bid.

## What changes for the site?

At $k=.03$ H builds, earns $.01150$ net and O gets $.00962$ of
current value above passing. Actual installation and retention both
occur with probability $.89$, **the same as without a test**. Instead
of selective service at every state, O uses D on all passes. Coverage
becomes $.8455+.6(.149)=.9349$, and a fresh directed receipt at
least 7 occurs with probability $.8455$. False passes leave an
unserved fraction $.0055$ even though the credential was favorable.
In the L-only case coverage is $.712+.6(.266)=.8716$ and the
chance of the larger award is $.712$. In both cases no bid after a
mandatory test would have led to actual reversals. Buying better
evidence and paying for retention are complementary decisions.

If E is available, recompute $S$. For H the gross improvement is
$.34(.8455)-5.76(.0055)=.25579$, below $.47(.851)+.02$.
For L it is $.34(.712)-5.76(.022)=.11536$, below
$.41(.734)+.02$. Both gross improvements remain positive, preserving
the posterior conditions, but neither test is worth its bid cost.
H stays out and O switches to E with no test, while genuine R
retention remains at $.89$. The customer is served only with
probability $.6$. An outside processor can therefore **displace
testing and service without displacing the changed goal**.

Give the two labs operating and entry reserves of one each. The
seller and site reserves of 547 suffice for the test bills. Bound
posted prices at 1, which still permits all the indicated optima.
The laboratories can initiate a dispute too. For each lab add the
same peaceful external line as for E in 548 with the extra material
transformed and work dissipated in a fight. At equal post-connection
strengths their arrival lowers any individual's share of the same
recovery. The extra spending is less than a unit per actor on the
selected schedules. Keep the decision-level contest options and
protected-bill limits. No inference about the early crew's advantage
is drawn here. This is a continuation game. The original income cost
of the owner and the processor still has to be charged at the vote.
