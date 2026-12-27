# When a standard lasts and when the owner changes it

What will an **inherited** holder do in the renewal
equilibrium of [628](628-what-one-holder-wants-the-next-to-keep.md)?
We can solve this for the whole family of opportunity
laws there. The initial choice can depend on patience
in two different ways.

## The early decision and a boundary for continued refusal

Let $K$ be inherited. Define a strictly increasing
transformation using the single-season quantities (44),

$$
 \begin{aligned}
  F(t)&=t+\frac{\beta}{1-\beta}(B_*-a(t)),\\
  T(K)&=\begin{cases}
    0 & K\le F(0),\\
    F^{-1}(K)& K>F(0).
    \end{cases}
 \end{aligned}                                                    \tag{49}
$$

Let $a=q=0$ beyond the top of the project support.
$F$ is continuous and grows without bound because
$a$ is nonincreasing. In particular $F(t_*)=k_*$
and $F(0)\ge0$. Choose any one maximizing $t_*$
and the corresponding continuation in 628.

**Opening choice.** Change to that standard precisely
on the strict side of

$$
                    B_*>c+T(K)+a(T(K)).                         \tag{50}
$$

The sign of $k_*-K$ gives the direction. Keep on a
tie. When keeping, $T(K)$ is the actual bargaining
threshold. With $K\le F(0)$ a holder who keeps
may be willing to change at the end even if no
sale is made.

To prove the test, first solve the keeping branch
alone in (47) with $P=\Pi$. Write $V^0$ for that
solution. When the end appointment favors keeping,
$V^0=a(t)/(1-\beta)$ and (46) becomes $F(t)=K$.
When it favors changing, $t=0$,
$V^0=\beta\Pi-K+a(0)$ and the branch requires
$K\le F(0)$. Subtracting $V^0$ from $\Pi-K-c$
gives exactly the left minus the right in (50)
on both branches. The strict decrease of the
right side of (47) **minus** its argument means
the full solution is $V_K=\max(V^0,\Pi-K-c)$.
Indeed if the early option exceeds $V^0$, the
keeping branch evaluated at that early value
lies below it. A copy of the same goal is never
needed because the test fails strictly at $k_*$.

There is a timing subtlety. If changing early is
optimal, forcing a delay for just this one season
while allowing a new opening choice next time
gives the actual threshold

$$
       [K-\beta(\Pi-V_K)]_+
                =[(1-\beta)K-\beta c]_+                         \tag{51}
$$

in the delayed season. Use this in (46)–(47)
to price the **one-season deviation**. $T(K)$
in (49) was a device for making the initial
comparison. The two thresholds can differ because
the worker would anticipate the future opening
choice and could change its effort today.

Let $t_0$ be the lowest nonnegative standard with
$q(t_0)=0$. It exists by continuity, $q(0)>0$
and the bounded support. $q$ cannot increase,
and $a=0$ whenever $q=0$. Define

$$
 K_{\rm stay}=F(\max\{t_0,B_*-c\})
       =\max\{t_0,B_*-c\}+\frac{\beta B_*}{1-\beta}.             \tag{52}
$$

* At $K\ge K_{\rm stay}$ the owner retains its
  original goal indefinitely and the workers
  decline to search. It also declines to pay for
  a preliminary change.
* At every lower $K$ the original holder eventually
  changes with probability one. It can change
  immediately, at an end appointment after a missed
  job, or on a successful bargain. Under the selected
  continuation it then keeps $k_*$ and further
  joint changes recur almost surely.

Indeed, if the initial holder keeps and $T(K)>0$,
it retains on an unsuccessful job. Each new season
has probability $q(T(K))$ of changing until it does.
When the threshold is zero and it keeps initially,
it can change even after a failure if
$K<F(0)$. The event of retaining forever thus
requires both failure of (50) and $q(T(K))=0$.
This gives (52). In this comparison $q=0$
means zero effort by $e(0)=0$ and the absence
of another return to surveying. It can hold
with $S(T(K))>0$.

If the owner keeps and $T(K)>0$, its actual
discounted product and the change cost in its
utility differ by

$$
       P_K-V_K=
              K\frac{q(T(K))}{1-\beta(1-q(T(K)))} .              \tag{53}
$$

Sum the discounted first-change charge on the
geometric waiting time. If the solitary end
change is strictly chosen on a miss, substitute
one for the fraction. On a paid early change
one has $P_K=\Pi-c$ and $V_K=\Pi-c-K$.
These welfare comparisons distinguish continuing
action by the new holder from a former holder's
assessment of it.

## The role of a long future

An overly high inherited aversion can suppress
search forever even when both sides retain their
editing powers, all sites are renewed and some
joint jobs would still pay. At $p=.25$ with (7)
and $d\ge1$, $B_*=225/784$, $t_*=0$ and
$t_0=1-\sqrt{.22/.25}$. Take $\beta=.5$ and
$K=.6$. Then $K_{\rm stay}=2B_*-.01<.6$, and
$T(.6)=.6-B_*$ is strictly between $t_0$ and
one. A large project would clear the bargain.
It is never found because the worker expects
less than its initial marginal search cost. An
early change to zero would give negative utility
even with the whole line of successors.

For fixed $K$, increasing patience weakly lowers
$T(K)$ by (49) and raises $K_{\rm stay}$.
With the range of standards in 628, every **fixed**
finite $K$ is eventually below (52) as
$\beta$ rises toward one. The stronger claim that
the preparatory edit becomes more attractive
has two very different tests.

### Patience can remove the reason to relax early

Use $p=.25$ and instead start with $K=.10$.
Here $B_*=a(0)$ and $F(0)=0$. The gain test
$D(t)=B_*-a(t)-t-.01$ is negative at zero.
On $0<t<t_0$ the survey is interior and

$$
         -a'(t)=\frac{.75(1-t)(.25(1-t)^2-.11)}{.0196}>1.
$$

The lower limit at $t_0$ suffices. From $t_0$
through .10 there is no survey and $D$ stays
positive. Hence $D$ has one root $t_L$ in
$(0,.10)$, in fact $.002<t_L<.003$ by direct
substitution. The owner pays to relax before
search exactly when

$$
                       \beta<\frac{.10-t_L}{.11}.
$$

To obtain this threshold substitute
$B_*-a(t_L)=t_L+.01$ in $F(t_L)=.10$.
At higher patience the holder keeps its old
coefficient initially **and still attracts a
survey**. A sufficiently good job can bring the
valuable $k_*=0$ continuation as part of the
agreement. The owner eventually chooses it.
Waiting now provides an opportunity that did not
exist in the one-season game.
### Patience can create a reason to become more resistant

Take $p=.72$ and $K=.5$. Now $t_*=.40$,
$q_*=.60$, $B_*=.2904$, $a_*=.0504$ and
$t_0=1-\sqrt{.22/.72}>.40$. The gain test
through $t=.40$ is

$$
             D(t)=.1404-.72t-.14t^2 .
$$

It has a single positive zero $t_H$ between .18
and .19. Above .40 even $B_*-t-c$ is negative.
The three cases are therefore

| Patience | Opening | Next changes |
| --- | --- | --- |
| $\beta\le (.5-t_0)/(.5-t_0+.2904)$ | Keep .5 | No search or changes |
| From that point exclusively through $(.5-t_H)/.51$ inclusive | Keep .5 | Survey and eventually agree to a change |
| $\beta>(.5-t_H)/.51$ | Pay to increase resistance | Full survey, joint change with probability .60 per season |

The opening comparison again follows from
$F(t_H)=(t_H+.01\beta)/(1-\beta)$. In the last
row the installed coefficient exceeds the inherited
one by monotonicity of $F$. For $\beta=.9$ it
is $k_*=.4+.24(9)=2.56$. It exceeds **the value
of every single net job**. Nevertheless,
$\Pi=2.904$ and $V_{k_*}=.504$, so that
$2.56-.9(2.904-.504)=.40$. The future physical
output available to the old criterion makes
this once-expensive choice worthwhile. The
intermediate holder chooses to keep its standard
each time it can reconsider. Had we added the
future holder's penalty to the predecessor's
charges, these incentives would disappear.

For comparison the original $.5$ holder earns
$2.904-.5-.01=2.394$. If it delayed just one
season, (51) gives $.041$ and the worker would
still fully survey. Thus here hardening can be
chosen even when waiting already elicits full
effort. It improves the terms. Compare the first
example at $p=.25$, where a paid relaxation can
change whether a search is undertaken at all.

### Which primitives moved?

Patience is varied as a preference parameter.
No procedure for buying a higher discount factor
is assumed. A greater chance of reaching another
site before exogenous retirement can have the same
effect if survival multiplies all future flows
and charges and the lost flow is common. A party
choosing that chance would have to pay for the
physical changes and evaluate replacement under
its current goal. The admissible range of penalties
in 628 is deliberately large. It lets (45) grow
as patience rises. One must check bounded
representation and less flexible future objectives
before using the limit for a fixed agent.
