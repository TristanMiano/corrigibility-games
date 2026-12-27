# A demand law for genuine changes

The survey model asks how much effort
one worker invests in finding a design.
What if resistance changes **which
kind of project** to pursue, how much
of the outcome to insure, or whether
to deal with another owner altogether?
Even then a simple monotonicity result
survives. We can also say which part of
it depends on who can make the offer.

## An enlarged preparation problem

Hold fixed the effective owner threshold
$t$ for a change, visible or reliably
inferred before investment. It may be
the actual charge of 617, or a required
receipt after credit for the opportunity
to make a different agreement later as
in 628. Compare different thresholds at
the same initial public information.
Use these ingredients.

* A preparer can choose any plan $j$
  from a common set. Each incurs cost
  $C_j$ and gives a distribution of
  states. A plan may involve choosing
  a different client, varying quality
  and risk rather than the frequency
  of finds, or using no project.
  It can include a contingent rule
  for later experiments using private
  information that arrives along the way.
  Price all actual effort, communication
  and travel in that plan. Limit it to
  available resources and time.
* At a final proposal the joint
  surplus over a reference withdrawal
  is the greater of $O\ge0$, from the
  best unchanged assignment including
  withdrawal, and $X-t$ from a **joint
  genuine amendment**. $X$ is net of
  physical and implementation costs.
  $O$ and $X$ can be related in any way
  and can depend on the plan. For example
  in 631 a cheaper manager for the
  particular design gives $O=(X-d)_+$.
  In 659 a different destination yields
  a return independent of the first
  owner's threshold.
* A final proposer can claim the surplus
  and both parties can withdraw. The
  preparer makes this proposal with
  probability $P\in[0,1]$ conditional
  on the state. Taking the expectation
  over earlier random outcomes includes
  randomization in this probability.
  The new criterion and its performance
  must be secured as they are in 617.
  No receipt is available for a mere
  claim to have changed. For the
  unchanged implementation, its real
  and verification costs and actual
  control must also justify $O$.
Assume integrable receipts and finite
preparation values, attained for the
comparisons below. The feasible plans
and their conditional laws are
independent of $t$. An outside worker
value can enter a plan's cost with a
negative sign. The preparer's optimized
value is

$$
     W(t)=\max_j\{\mathbb E_j[P\max(O,X-t)]-C_j\}.              \tag{280}
$$

One may always include the empty
withdrawal plan. A different preferred
partner can be represented by $O$ and
$X=0$ if only amendments with the
original owner are being counted.

A literal implementation uses the
site and appointment of 619. Give
the worker a menu of surveys using
the same boxes of processing time
and material. Only one design can
be completed on this site. Its
realizable preparation and release
requirements must fit in the packs.
Surveys of different locations can
have independent design risks, even
if some designs require a different
operator to make the last connection.
This can change $P$. The original
owner's installation technology and
all parties' attack rights can stay
fixed. If the ordinary order is sold
at the same appointment, its net
surplus belongs in $O$. For the
examples below use equal depot power
and the same production loss on
attack as in 619. Withdrawal then
remains better than attacking. A
credit, persistent reputation, or
opportunity to fight that depends
on the **choice of threshold itself**
could add another term to (280).

## The bound

For an optimal plan at $t$ let $J$
be one on states with $X-t>O$ and
zero where $X-t<O$. On ties use
the conditional probability of a
joint change under the actual
resolution, including both proposer
roles. Let $Q=\mathbb E[J]$ and
$Z=\mathbb E[P J]$. In particular
$Q$ is the probability of an actual
joint change, counting all plans
including ones that never produce
a proposal. The weighted $Z$ is
a product of two conditional numbers.
When implementation on a tie depends
on who proposes, it need not be the
probability of a change **and** a
preparer proposal.
For $t_2>t_1$ and **any** optimal
plan and tie choices, with
$\Delta=t_2-t_1$,

$$
          Z_1\ \ge\ \frac{W(t_1)-W(t_2)}{\Delta}
                   \ \ge\ Z_2 .                               \tag{281}
$$

In particular if $P=p>0$ on all
potential joint changes, the more
receptive owner induces at least as
many actual joint changes, even after
arbitrary preparation responses. If
$p_-\le P\le p_+$ on these opportunities
and $p_->0$, then

$$
                       p_- Q_2\le p_+ Q_1 .                     \tag{282}
$$

More tightly, compare the average of
$P$ over actual changes at the two
thresholds when both are positive.
An increase in amendment frequency
as the owner becomes **harder** to
persuade requires the mean proposer
power of its preparers on those
amendments to **fall**.

**Proof.** Hold the selected plan at
$t_i$ fixed. Pointwise at any $s$

$$
       \max(O,X-s)\ge
         \max(O,X-t_i)-J_i(s-t_i).
$$

This uses the slope of the winning
line or any mixture of the slopes
at an intersection. Multiply by $P$,
average and subtract the same cost.
Optimizing can only improve the
value at $s$. Apply to each plan at
the other threshold. This proves
(281) and (282). Equivalently $W$ is
decreasing weakly, convex and
1-Lipschitz, and $-Z$ supports it.
Thus at a differentiability point
even the weighted frequency is
identified without selecting a
particular plan. If the plans are
only within $\epsilon_i$ of optimal
at the indicated thresholds the
same proof gives

$$
                  Z_2-Z_1\le
                     (\epsilon_1+\epsilon_2)/\Delta .            \tag{283}
$$

The proof also works for mixtures of
selected plans.

## Sharpness and an owner who buys the reversal

Take $0<p_-<p_+$. Give the preparer
two techniques with proposal chances
$p_+,p_-$, job probabilities
$p_-/p_++\eta,1$ and the same positive
job value $x$ above both thresholds.
Use a small positive $\eta$ such that
both probabilities fit. No positive
ordinary surplus. Charge the second
technique $h>0$ and the first

$$
           h+\eta p_+(x-\bar t),\quad t_1<\bar t<t_2 .
$$

Choose $h<p_-(x-t_2)$. The first
strictly wins at $t_1$ and the second
at $t_2$, by subtracting their
returns in (280). As $\eta$ decreases
to zero (282) becomes tight even
with strict project selection. Equality
itself permits the two tied techniques.

Use $p_+=.8$, $p_-=.2$, probabilities
$.3,1$, $x=.8$, $\bar t=.2$ and
$h=.04$. The risky technique costs
$.064$. One origin for the difference
is an expensive attempt to secure a
compatible remote part and make the
final proposal before the plant sets
its terms. If this fails the hour is
lost. Using a piece already on line
instead guarantees a job but leaves
the plant more time to make the offer.
Require that a technique and its order
of work be chosen together by the
start of the shift. Independent
options to buy the proposer role or
switch after failure would require
adding those plans. The example also
works with the same narrow uniform
productive draws of mean .8 supported
above .50 in both techniques, so the
specific design remains unknown.
Let the owner in 617 start at $K=.1$,
with $c=.01$ and every $0\le t\le.50$
available as a first-change charge.
At $K$ the worker prefers the risky
technique, .104 against .100.
The owner's current payoff if it
waits is $.3(.2)(.8-.1)=.042$.
After a preliminary edit the
physical product to that owner in
the two techniques is respectively

$$
            .3(.16+.8t),\qquad .64+.2t .
$$

The second technique wins strictly
above .2 throughout the available
range and remains better than outside
work even at .50. The owner's optimum
is therefore unique at .50, whatever
the tie at .20. It clears both
the original change charge and the
expense with $.74-.1-.01=.63$.
Every job there is followed by an
actual consensual change under the
specified votes, compared with only
.3 of opportunities at .10.
The owner pays to **shrink** its
set of acceptable terms. More actual
changes follow. The worker receives
.02 net of investment instead of
.104. No party pays for rigidity
as such.

The direction would be impossible
at constant proposer probability
in (280), even with unlimited hidden
experimentation. With varying
proposal opportunities the positive
conclusion concerns $Z$. A new
source of combat risk, a change in
the credibility of the division, or
a different optimizer facing its
own future write would require
checking (280) again. In particular
a change in the willingness of
**other** owners when one owner
changes can alter the set of
outside choices.
