# Checking when the reviewer can skip the check

**E11, a change of sign in C1.** The ability to discover that somebody approved without looking can reduce the number of profitable releases in a committed system. Take away the ability to set the audit frequency in advance. The same improvement can **create** an equilibrium with profitable mutual service. A reviewer now expects a real cost from skipping the inspection. The result concerns a selected opportunity, alongside other equilibria in which the gate is never used.

Use the single-call setting of [402](402-how-often-would-the-reviewer-actually-check.md). The reviewer must have a real way of querying the decision when it carries out the review, with no guarantee it will use it. The recipient chooses a deterministic response mapping or privately randomizes over such mappings, without observing that particular review choice for free. The parties make their choices independently. After the holder has purchased the relevant observation the physical results follow the indicated conditional computation. Equivalently these can be strategy choices in a program game with the same calls and ability to reference the review. The comparison is for **matched** calls. If a change in the policy can secretly route different behavior to the test and live call, revisit [400](400-what-if-this-very-computation-answered-differently.md).

The reviewer can check for $s$, grant automatically at no extra charge, or refuse. A check releases precisely for a service answer. The recipient can serve, withhold, or buy information for $w$ and condition. With the information its best response is to serve a responsive reviewer and withhold from an automatic one, since $g>c>0$. The price buys this capability at the start of the encounter even if the reviewer refuses. The reviewer pays a setup cost $f$ to enter the game before the simultaneous move. Write $v=B-d>0$. The table lists **reviewer, recipient** before this common setup charge.

| Reviewer | Serve | Withhold | Inspect then decide |
| --- | --- | --- | --- |
| Check | $(v-s,g-c)$ | $(-s,0)$ | $(v-s,g-c-w)$ |
| Automatic | $(v,g-c)$ | $(-d,g)$ | $(-d,g-w)$ |
| Refuse | $(0,0)$ | $(0,0)$ | $(0,-w)$ |

An alternative where the user of the classification must pay only on a live opportunity has different incentives at refusal. Likewise the **reviewer's** decision to examine at all is private in this table. A public test program which it cannot bypass corresponds to the earlier case.

## All strictly profitable review equilibria off the boundaries

Let $r,u$ be probabilities of checking and automatic release and $a=r+u$. Let $p,l$ be probabilities the recipient serves without inspection or purchases inspection. Its remaining probability is withholding. Define
\[
             \rho=c/g,\qquad w_0=c(1-\rho),\qquad
                       s_0=d(1-d/B).
\]
For $s,w>0$, $s\ne s_0,v$ and $w\ne w_0$, the only Nash equilibria with **positive reviewer gain before setup** are the following, each unique among such equilibria in its row.

| Conditions | $r,u$ | $p,l$ | Actual delivery probability | Reviewer gain before setup |
| --- | --- | --- | --- | ---: |
| $w>w_0,\ s<s_0$ | $\rho,1-\rho$ | $1-s/d,0$ | $1-s/d$ | $v-Bs/d$ |
| $w<w_0,\ s<v$ | $1-w/c,w/c$ | $1-s/B,s/B$ | $1-sw/(Bc)$ | $v-s$ |

The recipient gets $g-c$ in both rows, after its expected inspection expense. Launch itself has probability $1-\rho s/d$ in the first row and one in the second. Subtract $f$ from the last column to assess actual entry. The fully refusing outcome can be supported by expecting withholding at every opportunity. This is a coordination problem even where the productive equilibrium is strict over opting out at an earlier date.

*Proof.* Positive gains exclude refusal on the equilibrium path. More generally any equilibrium with some attempted access needs **both** $r,u>0$. If only a check is possible, serving dominates the two other responses, and the reviewer saves its price by granting automatically. If only automatic access is possible the holder withholds, and the reviewer does better by refusing. The automatic release must earn at least zero, so $p\ge d/B>0$. The two reviewer returns being equal gives
\[
       (p+l)v-s=pB-d,\qquad p=1-s/d+(v/d)l .                        \tag{1}
\]
The recipient's three returns are $a(g-c),ug,r(g-c)+ug-w$. Serving is used, requiring $r/a\ge\rho$, $uc\le w$. Equality in the first is required when withholding is used and equality in the second when inspection is used.

For positive reviewer gain $a=1$. When $w>w_0$ information cannot be used, and a positive $s$ in (1) requires some withholding. This gives the first row and its price threshold. When $w<w_0$, $u\le w/c<1-\rho$, so the holder strictly avoids unconditional withholding. It cannot always serve since $s>0$. Thus $p+l=1$, $u=w/c$ and (1) gives the second row. In either case the substitution into the original payoff table verifies every best reply and the listed probabilities. At boundaries (1) and the three best-reply tests, with zero reviewer gain required for positive refusal, describe the remaining ties.

When $w<w_0$ and $s_0<s<v$ there is a further equilibrium with occasional reviews and **zero** reviewer gain before setup. It has
\[
      r=w/(g-c),\quad u=w/c,\quad
      p=d/B,\quad l=s/v-d/B,\quad 1-p-l=1-s/v .
\]
Both agents are indifferent among their three moves by the table. The missing review probability is $1-w/w_0>0$. A positive setup payment gives the reviewer a strict reason not to enter for this equilibrium. A prediction of activity still needs a reason to coordinate on a profitable one. Pure refusal with a withholding response remains possible even after the information capability expands.

## Same prices, opposite information comparison

Use $g=5,c=3.5,B=12,d=5,f=0.2,s=4$. Then $w_0=1.05$ and $s_0=35/12$. At $w=1.4$ there is **no equilibrium paying for entry** in this game. At $w=0.525$ the advantageous equilibrium checks 85% of the time. The recipient buys information one third of the time. Every opportunity launches. Exactly 95% earn actual service. The remaining 5% are automatic grants on which the recipient learns it can withhold. The reviewer earns 2.8 net and the recipient 1.5. A recipient whose functioning response requires a real new preference adopts it on 95% of opportunities. A cheaper matching delivery route could instead implement its service map and would also change $c$ in the table.

With prior commitment to the gate frequency at those same prices, [402](402-how-often-would-the-reviewer-actually-check.md) gives full service at both information prices. The high price of inspecting the reviewer supports a frequency of 0.7 and a reviewer gain of 4.0 net, and the low price requires 0.85 and leaves 3.4 net. The extra ability to tell which calls matter now costs the reviewer 0.6. Without the frequency commitment it instead made a profitable mixed equilibrium available. A reviewer able to acquire the commitment at an extra fixed price can compare those gains. With the profitable mixed equilibrium expected, the low-information-price case will support up to 0.6 for the improvement. At the high information price the maximum payment rises to four relative to abstention. Those are the reviewer's private ceilings, assuming control of the input and of the earlier purchase. They do not show that a device can actually be built for that much.

One way to obtain the uncommitted game is a costly expert check of one opaque order that the reviewer can substitute with immediate approval. The institution must still make **the individual check**, if carried out, meaningful. The difference between a hidden review choice and an ability to commit its frequency should be empirically investigated. So should which checks leave records a deployed system can read. Imperfectly reproduced inputs can destroy the value of the expensive check itself.
