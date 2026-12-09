# When do they choose a fallible certificate?

An independent trace of an attempt can support teaching even if a changed student deliberately behaves just like its old self before the lesson. A teacher has to decide whether the trace is good enough, and a student whether to generate the underlying change. Here the student also chooses what to promise and which available certificate to buy. The teacher's approval exposes it to **loss of power through the very act of disclosure**.

## Decisions and payoffs

Use the sequential arrangement in [who goes first](300-who-has-to-go-first.md) with $A=9,B=6,T_0=1$, an old contest paying $7,5$ in expectation, and $\tau=0.1$ for teaching. Return to the contested new plant $a=18,b=3,T=4,C(t)=t+t^2/2,U=15,V=5$ from [the last shift](290-what-would-red-still-choose-after-the-last-lesson.md). An unchanged learner prefers the new control lottery to any acceptable routing. It still keeps $A$ and the teacher keeps $B$ if instruction is withheld.

1. Red proposes a real target $t$ and a public test protocol of price $v$. Blue can decline or approve the trial while keeping the final release decision. Red pays for the test and privately chooses a genuine installation attempt at cost $k>0$ or a false declaration with no attempt. A genuine attempt succeeds with probability $q\in(0,1)$ and otherwise retains the old preferences. The installer knows its own result. Blue sees only a public mark.
2. Every effective installation passes. Either kind of retained installation passes with probability $\beta\in[0,1]$. This is a one-sided illustration of measurement ambiguity. Think of independent traces of which terminal evaluator actually took control. The test checks a specified two-image installation process. The relevant limit is whether someone can create the same observation law without doing the work, as in the preceding note. Blue observes the test specification and its mark, and can withhold or teach.
3. With a genuine goal, teaching produces the announced $t$. Withholding produces no extra gift. A retained learner contests after learning, giving Blue $V$ in expectation. On refusal either site can still contest in the old mode, but keeping the old service is better. All screening and installation costs are settled in earlier work. Red can keep the service without entering the trial.

For concreteness the numerical contracts below can all be implemented for $3.1\le t\le3.15$ by adding
\[
  [8.5-10(r_t-r)_+-5(y_t-y)_+]_+,\quad
                       r_t=18-C(t),\quad y_t=3+t
\]
to Red's utility. It vanishes in the old site and at both single-color control outcomes. Its target beats all peaceful alternatives since $5>C'(t)$ and $8.5>C(t)$. It also beats the contest and an attempt to revert merely to save the delivery. The old unmodified chooser instead contests at each released failure. A larger delivery outside this interval is unnecessary for the selected contracts and cannot improve the original Red's return relative to a smaller feasible one.

Write
\[
 L=B+\tau-b,\quad H=B+\tau-V,\quad
          R(t)=a-C(t)-A,\quad D_0=U-A .
\]
Here $L=3.1$, $H=1.1$, $D_0=6$. A true installation raises Blue's payoff from teaching over withholding by $t-L$. A failed one loses it $H$. Red's gross gains from those two releases are $R(t)$ and $D_0$. Notice the **larger** gain on a released failure for the original Red. A hidden mistake and a deliberate false claim have the same material consequence conditional on release.

The basic signal and effort comparison is related to the last recurrence's [fallible attempt](206-when-a-truthful-attempt-can-fail.md) and [second-stage evidence](245-when-helping-after-a-failed-pilot-makes-success-more-informative.md). The comparison here chooses a compensation quantity out of a costly conversion curve, places it at a site made contestable by the lesson, and reoptimizes the test and insurance together.

## The best supported offer

Consider a continuation with honest attempts and all passes released, with refusal on a failure mark. At enrollment and after a pass the teacher's willingness to release requires
\[
       q(t-L)\ge(1-q)\beta H,\qquad
       t_\beta=L+\frac{(1-q)\beta}{q}H.                          \tag{1}
\]
The price $t_\beta$ is the least eligible target. The installer's incentive at any such offer and its original gain at the least one are
\[
 \begin{aligned}
    q[R(t)-\beta D_0]&\ge k,\\
    J(\beta)&=qR(t_\beta)+(1-q)\beta D_0-k-v.                  \tag{2}
 \end{aligned}
\]
One must check physical implementation and $J\ge0$ as well. To see the first line, skipping would still earn $\beta D_0$ before the common test fee. The genuine attempt instead gets a real release with probability $q$ or a released failure with probability $(1-q)\beta$. Subtraction gives (2). Replacing the inequality by a mere comparison with walking away would miss the profitable imitation.

**Selection claim.** Under the stated information and opportunity set, compare the values $J$ for feasible tests to nonparticipation and any outside mechanism. This gives the largest Red gain supportable in an equilibrium of this trial game, if the disclosing continuation is selected whenever it is supportable. For necessity, a failure mark shows retention and is rejected. Let $x$ be the chance of trying and $\alpha$ the release probability on a pass. Positive release requires
\[
     xq(t-L)\ge(1-xq)\beta H,\qquad
                     \alpha q[R(t)-\beta D_0]\ge k
\]
for the teacher and an active attempt, respectively. Pure imitation cannot sustain disclosure since $H>0$. Thus any active proposal requires (1) and the first line of (2). At fixed terms the highest installer return is reached at full pass release and effort, and lowering $t$ to $t_\beta$ improves that return and the effort incentive. The proposed actions and Bayesian beliefs then suffice, with actual agreement on ties. If no tested offer can meet the conditions the founders keep the fallback under this menu. At $\beta>0$ there can also be an inactive continuation with no effort and no trust. These are support and selection results, without assigning a frequency to equilibria.

For a fixed more generous promise, both deliberate and accidental misleading marks can occur. With positive interior mixing, their exact probabilities come from
\[
       x=\frac{\beta H}{q(t-L+\beta H)},\qquad
       \alpha=\frac{k}{q[R(t)-\beta D_0]} .                     \tag{3}
\]
The first makes Blue indifferent after a pass, the second makes Red indifferent between work and imitation. Require both in $(0,1)$ and an applicant gain $\alpha\beta D_0-v\ge0$. In this assessment the authorized trial actually changes a goal with probability $xq$, while the probability of a completed lesson with that goal is only $\alpha xq$. Released false declarations occur with probability $\alpha\beta(1-x)$ and released honest failures with probability $\alpha\beta x(1-q)$. Both lead to combat. At $q=0.9,\beta=0.05,t=3.18,k=0.35,v=0.1$ the two mixing probabilities are approximately $0.453$ and $0.838$. For this extra offer extend the implementing bonus by using red slope $12$ through the target instead of $10$. The unchanged-site gap is then $12(9.7638-9)>8.5$. This is a fixed-offer equilibrium, not the highest-value choice over all terms.

## Improving installation can make the chosen test more permissive

At fixed $q$, the genuine effort advantage in (2) strictly falls with $\beta$ when $H,D_0>0$. But within the feasible interval the derivative of Red's return, for constant test fees, is
\[
                    J'(\beta)=(1-q)[D_0-H C'(t_\beta)].         \tag{4}
\]
A retained learner can gain a great deal from a contested release. If that gain is large compared with the cost of compensating the teacher on successes, **an agent that actually tries** still prefers the loosest feasible mark. If $D_0<H C'(L)$ the opposite holds. At fixed test design, successful changes occur with probability $q$ on the full-effort branch and combat with probability $(1-q)\beta$ per proposed trial. More reliable implementation then lowers the latter. Selection of the mark can undo that comparative static.

Let $k=0.35$ and $v=0.1$. Give the student a choice of four certification procedures with $\beta=0,0.05,0.10,0.15$ at equal fee. Equal cost isolates the consequences of test selection. Strict preferences below tolerate small fee differences. All relevant $t_\beta$ are within the implementation interval, and (4) is positive. Choose the test with the highest supported founder return.

| Success given effort | Selected $\beta$ | Successful delivery $t_\beta$ | Red gain $J$ | Effective agreed change and release | Contest after release | Refusal after a failed mark |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.84 | 0.05 | 3.11048 | 0.48167 | 0.84 | 0.008 | 0.152 |
| 0.90 | 0.10 | 3.11222 | 0.55033 | 0.90 | 0.010 | 0.090 |
| 0.95 | 0.10 | 3.10579 | 0.59768 | 0.95 | 0.005 | 0.045 |

For example at $q=0.84$ the $0.10$ test misses the effort inequality by about $0.00654$. At $0.90$ it has slack $0.05033$, and $0.15$ remains infeasible. At $0.95$ the latter still fails. The intermediate reliability therefore creates **more true changes and more combat** than the first value. All the fights in these selected rows follow honest failures. The teacher knows the failure probability and willingly releases when the compensation covers it. The protocol with a perfect trace secures a strictly positive gain too, but loses to a more permissive option here. Removing its availability leaves this ranking unchanged.

## Can ordinary coverage help, and who pays for it?

Suppose Red can tie up an earlier reserve of generic claims payable to Blue **only on a contested lesson**. A delivery office has authority over those claims when a dispute interrupts the shipment. Think of a pre-existing interruption account with limited beneficiaries and no right to draw ordinary advances. Let coverage $p\le\bar p$ cost Red $\eta p$ in administration, in addition to any actual payment. The claim is segregated from the disputed site, automatically funded and not recoverable by restarting the process. The scope limitation matters. Freely spending the equivalent inventory on an initial price would be a different option.

Check the late acts again. With an unchanged Red, Blue now requires $h+p$ for peace, and contest leaves Red $U-p$. Since $C(h)-h>D$ and $C(t)-t$ increases, Red still contests. The genuine target is accepted for $p\le H$ as $t\ge L=h+H$. Red's true bonus vanishes in both contested branches even with the payment, since $p\le1.1$ and one site has zero productive output of the required color. Thus the new equations replace $H$ by $H-p$ and $D_0$ by $D_0-p$ throughout (1)–(2), adding $\eta p$ to the test fees. For $p<H$ an unchanged exchange on its own still fails Blue's participation.

Within any admitted test's full-effort region, with $t_p=L+(1-q)\beta(H-p)/q$ the effects are
\[
 \frac{dJ}{dp}=(1-q)\beta[C'(t_p)-1]-\eta,\qquad
 \frac{d}{dp}\{q[R(t_p)-\beta(D_0-p)]\}
              =(1-q)\beta C'(t_p)+q\beta .
\]
The coverage saves real work by moving some compensation from expensive conversion on successful installations to payment at face value on failures. It also reduces the return to pretending. Its incentive benefit is strictly positive for $\beta>0$ even if its net financial benefit is negative.

Take $\bar p=0.9,\eta=0.02,q=0.84$. The student now chooses $p=0.9,\beta=0.10$. At this pair the genuine effort advantage exceeds the cost by $0.12827$ and Red gains $0.52027$. The derivative in $p$ is positive throughout for this test. The $0.15$ procedure is still infeasible at maximum coverage. At $0.05$ the derivative is also positive for $q=0.84$ and the larger test yields more at the common maximum by (4) with the new gaps. The perfect mark gains nothing from coverage. Thus the new choice is optimal and raises combat from $0.008$ to $0.016$ despite protecting the teacher on each mistaken release. The actual installation rate stays at $0.84$.

At $\bar p\ge H=1.1$ a separate route opens. Red can promise exactly $H$ on contest, retain its original goal and dispense with the certificate. Blue obtains its old value, and Red gains $6-1.1-0.022=4.878$ before any common fee to register such an ordinary promise. This dominates the tested edits and selects combat whenever the competing mechanism fee leaves it ahead. A freely usable advance of the same size could already buy a contested release in [the original sale](291-who-pays-for-independence.md#an-adoption-path-with-two-reversals). An independent controller able to deliver a peaceful supported policy must also be priced if available. More complete financial assurance can support ordinary transactions that neither side would undertake on a less secure promise.
