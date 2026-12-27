# What one holder wants the next to keep

In the renewal game of
[627](627-a-willingness-chosen-again-at-every-appointment.md),
a holder bargaining over an unknown future has a
reason to care about the next holder's consent
standard. Those agreeing now can choose that
standard. Later agents remain free to change it.
Will they?

## The result

Define the following single-season functions,
with $S,G$ from 617. The argument $t$ denotes
the **minimum net product the current holder
requires on a negotiated change relative to the
end appointment if it refuses**.

$$
 \begin{aligned}
 u(t)&=e(pG(t)),             &q(t)&=u(t)S(t),\\
 a(t)&=(1-p)G(t)u(t),        &B(t)&=a(t)+tq(t),\\
 B_*&=\max_{0\le t\le M} B(t),
     &\Pi&=\frac{B_*}{1-\beta}.                                \tag{44}
 \end{aligned}
$$

Here $q$ counts only genuine joint changes.
Assume $B_*>0$ and $\bar K\ge M+\beta\Pi$. Take
any maximizing $t_*$. All the functions are
continuous. The maximum exists. Write subscripts
$*$ for evaluation there.

**Continuing choice.** There exists a stationary
equilibrium with successive holders voluntarily
keeping the standard

$$
       k_*=t_*+\frac{\beta}{1-\beta}(B_*-a_*)
           =t_*\left(1+\frac{\beta q_*}{1-\beta}\right).         \tag{45}
$$

Every season at that standard produces a survey
with success probability $u_*$ and a joint change
with probability $q_*>0$. On every such change
the new holder values the new client and has the
same numerical standard for **its own** future.
It will decline to pay for a different one at
the next opening. At the optimum the holder who
has finished serving its client has future utility
$a_* /(1-\beta)$ before the next survey. Its
future product for a predecessor whose first
change is already past is $\Pi$. The two can
differ substantially.

Moreover $\Pi$ is the supremum of opening product
across starting standards in **every** stationary
equilibrium of the stated game. No uniqueness
of off-path behavior, equilibrium among all
history-dependent strategies, or implementation
of a maximizing standard when entry information
changes is asserted. The following formulas also
give the starting holder's incentive to prepare
at any inherited standard.

## Values conditional on future product

First consider any stationary equilibrium.
Subtract common outside flows and measure product
in the owner's units, including the **real**
expenses of changing. Let $P_k$ be that discounted
product before the opening decision with the old
client already gone, $Z_k$ product after that
decision if operating at $k$, and $V_k$ the
then-incumbent utility starting just before the
decision. $Z_k$ omits any initial expense just
paid. Let $P=\sup_k P_k$.

We have $\sup_k Z_k=P$. At a state that keeps
its standard, $P_k=Z_k$. At a state paying to
change it, the owner obtains the product of the
target less $c$ and evaluates that net product
less $k$. By staying it would obtain at least
$Z_k-k$, since a discounted first penalty never
costs more than $k$. Thus $P_k\ge Z_k$ in that
case too. Conversely no opening choice gives
product above $\sup_k Z_k$. This argument also
allows randomization among optimal choices.
In particular the best early change can be
valued at $P-k-c$ in a maximum with keeping.
If $k$ itself is the inaccessible sole maximizer
of $Z$, that term is strictly dominated by keeping.

At a failed negotiation the owner's value and the
effective current threshold are

$$
 \begin{aligned}
  D_k&=\max\{\beta V_k,\ \beta P-k\},\\
  t_k&=k+D_k-\beta P=[k-\beta(P-V_k)]_+ .                       \tag{46}
 \end{aligned}
$$

An owner whose best new standard would be its
present one can always keep, and then
$\beta V_k\ge\beta P_k-k$. Thus the second term
again does no damage if an identical write is
unavailable. Suprema in these comparisons are
sufficient for deriving values. Whenever a strict
improvement is played it must be attained.

In a sale the owner can get $x-b-k+\beta P$
by securing the best continuation and offering
the worker $b$ net. An actual sale at a lower
continuation cannot improve either side's maximum.
Both proposers accordingly face the same frontier

$$
                        b\le x-t_k .
$$

More explicitly, the owner as proposer wants to
leave zero to the worker and secure the largest
product continuation. The worker as proposer gains
the most by leaving $t_k$ to the owner while
promising that same continuation. A strictly
inferior continuation could be improved upon in
either proposal on a positive job. Since the
client change is genuine even at the same next
standard, all targets qualify at the joint closing.
For $x>t_k$ the supremum argument therefore also
requires attainment in a best proposal. An
ordinary assignment with no positive net current
surplus cannot improve the end-only alternative.
Acceptance and sale use the ties in 627.

Now the worker plans on a return $pG(t_k)$ per
find. Averaging gives the exact equation

$$
     V_k=\max\{P-k-c,\ D_k+a(t_k)\}.                             \tag{47}
$$

The product if operating at $k$ for the season is
$B(t_k)$ **before** adding future product. A
worker's rent depends on the chance of getting
that very $t_k$ in place of a literal $k$ test.
A continuation that fully compensates the owner
for its present change can bring the minimum
product down to zero even with $k>0$.

For any given $P$ the right side of (47) minus
$V_k$ is strictly decreasing in $V_k$. Indeed a
unit increase in $V_k$ raises $D_k$ by at most
$\beta$ and can only lower $a(t_k)$ through the
weak increase in $t_k$. Continuity and the signs
at the extremes give a unique solution. A small
Lipschitz constant for entry response is unnecessary.

## Why the best product is pinned down

For every operating standard,
$Z_k\le B_*+\beta P$. Thus $P\le\Pi$. Also for
$k=0$ the current goal values future own product
alone, so $V_0=P_0\le P$. In (46) this gives
$D_0=\beta P$ and $t_0=0$. It follows that

$$
              a(0)\ \le\ (1-\beta)P\ \le\ B_* .                 \tag{48}
$$

To get the stronger lower bound, choose a trial
standard

$$
       k'=t_*+\beta\{P-a_* /(1-\beta)\}.
$$

It is feasible by (48), the monotonicity of $a$
and the assumed range. Substitute $V'=a_* /(1-\beta)$
in (46). The result is $D=\beta V'$ and
$t=t_*$. Changing early at that putative value
would gain

$$
       P-k'-c-V'=(1-\beta)P-a_*-t_*-c
                      \le -t_*(1-q_*)-c<0 .
$$

Thus (47) really gives $V_{k'}=V'$. The holder
waits. The current expected product is $B_*$.
On a sale it gets a continuation attaining $P$.
On failure it either has that continuation through
an end change or retains the same standard. Either
has product at least $P_{k'}$. Therefore

$$
         P_{k'}\ge B_*+\beta P_{k'} .
$$

Together with $P\le\Pi$ this proves
$P=P_{k'}=\Pi$, even if we began with a supremum.
The trial standard is exactly (45).

## Construction and verification

Set $P=\Pi$ and solve (46)–(47) at every $k$.
Propose the sales just given with target $k_*$.
Use that same target on any solitary change.
Take the higher value at each choice and keep on
a tie. In particular (45) passes the strict
opening comparison above, and at the end of a
jobless season retaining it is optimal. If $t_*=0$
there can be indifference at that end. At $k_*$
the product is indeed $\Pi$ since each season
operates with the same standard.

At any other $k$, changing at the opening gives
product $\Pi-c$. Staying gives $B(t_k)$ plus the
discounted continuation, which is $\Pi$ on a
completed sale or a solitary end change and
otherwise starts again with $k$. Iterating gives
a product at most $\Pi$, as does entering that
standard just after an opening. This verifies
the whole physical continuation comparison,
including deviations in which a proposal chooses
a different standard. The actual utility until
the next change also solves the chosen branches
of (46)–(47). To see this directly, at a first
change use the actual product continuation
net of the current penalty. On a no-change
history continue with the same criterion. The
weight of any bounded unresolved tail after
$n$ seasons is at most a constant times $\beta^n$.
Replacement of the finite continuation estimate
by the actual one therefore gives the asserted
utility. The same truncation verifies optimality
against multiseason deviations until that first
change, using the optimality inequalities at
each decision given the workers' actual responses.
Upon a genuine change control is with the new
holder, whose own choices satisfy the same tests.
There is no power to direct it afterward.

The worker cannot improve its chosen effort given
the resulting proposals. A new holder chooses
the prescribed split because its product and
client cap are active at conversion and any future
effect of writing an agreement is already settled.
Once the client leaves, carrying the same criterion
has no residual cost beyond what is evaluated in
(46). This is where the assumption that old issues
settle is doing work.

The resulting path need not settle on a last
goal. At the optimizing standard $q_*>0$ follows
from $B_*>0$. With independent sites and the
constructed stationary choices,
the probability of no further joint change in
$n$ seasons is $(1-q_*)^n$. After any finite
season there will almost surely be another one.
The countable union of the events of no changes
after a given season has probability zero. So
the owner agrees to infinitely many genuine
changes almost surely, **and** voluntarily keeps
the standard for considering them. A finite run
would see mean waiting time $1/q_*$ seasons
counting the next successful season. This is
an individual path on renewed supplies, not
an assertion about population frequencies.
