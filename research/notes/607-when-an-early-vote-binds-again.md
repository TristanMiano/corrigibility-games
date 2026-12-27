# When an early vote binds again

In [606](606-how-much-must-an-office-put-down.md)
the offices voting on advances are initially better
off. A larger budget can lead to an offer they would
refuse. Here is a sharp test including every original
office vote and every private veto. It also answers
a question about the local consequences. Once the
office's **initial** participation binds, will the
proposal necessarily stop expanding its authority?

Use exactly the timing, charges, trustees and
operations of 606. Solve $1.40\le b\le2.05$.
This reaches the last advance such that even the
first site's full paired value of $.40$ can be
invoiced on top of it without breaching the grant
test at price 6. No extrapolation to larger advances
or conditional changes in the amount already paid.

## The allocation

Use constants $q_i,\mu_i,c_i,r_i,z_i$ of 605–606.
Set
$$
 \begin{gathered}
 k_1=z_1+a=11.05,\qquad k_2=z_2=341/30,\\
 W_1=(.014+.60b)/k_1,\quad
 W_2=(1/6+.625b)/k_2,\qquad
 L_i=b/r_i-\mu_i,\\
 H_1=k_1(L_1-W_1)/4,\qquad
 H_2=k_2(L_2-W_2)/(4+d).
 \end{gathered}
$$
Here $H_i$ denote signed amounts of probability
permitted by original consent beyond the earlier
solution, **not** high types. Nonnegative parts
$[H_i]_+$ become important. Retain the notation
$u_i$ of (183) and let $w$ measure paired offers
beyond $.75$. Use
$$
 \begin{aligned}
 w_*&=\min\left\{[H_2]_+,
             \max\{.04,(H_1+.04)/1.10\}\right\},\\
 u_1^*&=\max\{0,w_*-.04,H_1-.10 w_*\},\\
 u_2^*&=\max\{w_*,H_2\},\\
 D_1&= W_1+(4u_1^*+a w_*)/k_1,\qquad
 D_2=W_2+(4+d)u_2^*/k_2 .                                  \tag{184}
 \end{aligned}
$$
Then put
$$
 \alpha_i=\mu_i+D_i,\qquad y_i=\tau_i+u_i^*,\qquad
 J=.75+w_* .
$$
The optimal original seller increment before setup is
$$
             V(b)=2b+(a-d)J+d(y_1+y_2)
                               -c_1\alpha_1-c_2\alpha_2 .     \tag{185}
$$
Both advances are again collected at their ceilings.
Both grants are met with equality, yet more offers can
be made at price 6 than the number of adequate awards.
The **initial** office gains are $r_i\alpha_i-b$.
These must also fund willingness to pay for further
commitment, if the offices themselves pay.

## Why neither earlier signatures nor another invoice can earn more

For arbitrary $e_i\le b$ define $K_i$ as in (183),
before increasing advances there. Each office must
get at least $e_i$ in expected utility relative
to the alternative, measured at the later decision
before accounting for what it prepaid. The high
user rent alone is at least $r_i\alpha_i+[K_i]_+$,
the low rent nonnegative. Consequently retain
$$
        t_i=\max\{0,K_i,e_i-r_i\alpha_i\}
$$
as a lower bound on total utility beyond
$r_i\alpha_i$. Substitute $t_i$ for $\lambda_i K_i$
in (183). Raising each $e_i$ to $b$ can only
increase this upper bound since $t_i$ increases
at rate at most one. Also raise $y_i$ to $\tau_i+u_i$.
The gain from doing this is at least zero even
when $d y_2$ also enters the retained amount.
Write $w=J-.75$, so
$w\le\min\{.04+u_1,u_2\}$. Ignore any other
restriction on the pair and on $u_i$ except
nonnegativity of the latter. The expressions
for $K_i$ now simplify to
$$
 K_1=k_1(W_1-\Delta_1)+4u_1+a w,\qquad
 K_2=k_2(W_2-\Delta_2)+(4+d)u_2 .
$$

**Best low-type masses.** For given $w,u_i$
minimize $c_i\Delta_i+t_i$ over $\Delta_i\ge0$.
This chooses the smallest nonnegative value at
which both additional constraints inside $t_i$
are nonpositive. Indeed until they both hold
the maximum is decreasing at rate at least
$\min(k_i,r_i)>c_i$. After that $t_i=0$.
Consequently the minimizing masses above $\mu_i$ are
$$
 \begin{aligned}
 \Delta_1&=\max\{0,L_1,W_1+(4u_1+a w)/k_1\},\\
 \Delta_2&=\max\{0,L_2,W_2+(4+d)u_2/k_2\}.
 \end{aligned}
$$
There is no advantage to $w<0$. Increasing it
toward zero is feasible in this relaxation, and
$a-d>c_1 a/k_1$.

**Optimal overlap.** For fixed $w\ge0$ the
increment from either $u$ is $d$ per unit before
additional costs. Beyond the point where the
corresponding $\Delta_i$ starts increasing, the
unit costs are $4c_1/k_1$ and $(4+d)c_2/k_2$,
both greater than $d$. Thus the maximizing
$u_1,u_2$ are exactly the two functions of
$w$ in (184), using $w$ for $w_*$.

To check the maximizer over $w$, the resulting
objective is a constant plus
$$
 \begin{aligned}
 &(a-d)w+d(u_1+u_2)\\
 &\qquad-\frac{4c_1}{k_1}(u_1+.10w)
            -\frac{(4+d)c_2}{k_2}u_2 .
 \end{aligned}
$$
As long as neither $u$ has to increase it is
strictly increasing. Indeed $u_1$ has slope
0 or $-.10$, $u_2$ slope zero, and the worst
cost is $.4c_1/k_1<.10$ per unit. Once either
$u$ has to rise its slope is one thereafter.
The corresponding cost is at least $4c_1/k_1$
or $(4+d)c_2/k_2$, both greater than $.90$,
while the total positive contribution has slope
at most $.45$. Any other cost is nondecreasing.
The first such rise is at $w_*$, proving (185)
as an upper bound.

## A draw with all approvals

For the construction the following calculations give
the relevant ranges. The columns are rounded to five
places, and the first column is exact. The intermediate
breakpoints are where $H_2=0$, $H_2=.04$ and
$H_1=.004$ respectively. After the last point the
bound $(H_1+.04)/1.10$ stays below $H_2$ since
their intersection would be at $37067/11070>2.05$.
Direct substitution in (184) gives

| Advance $b$ | $w_*$ | $u_1^*$ | $u_2^*$ | $D_1$ | $D_2$ | $V$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $7/5$ | 0 | 0 | 0 | .07729 | .09164 | 1.78525 |
| $635/432$ | 0 | 0 | 0 | .08108 | .09549 | 1.90341 |
| $3499/2160$ | .04000 | 0 | .04000 | .09067 | .11799 | 2.12418 |
| $12777/7450$ | .04000 | 0 | .06537 | .09584 | .13226 | 2.25760 |
| $41/20$ | .13453 | .09453 | .15469 | .15167 | .18250 | 2.67113 |

Define $s_i=y_i-J$, the mass of sole general
offers at $i$. Use the following **unconditional**
masses on report pairs. Divide by the row mass
for implementation. A blank mass outside the
three columns gets no general offers. As in 606
any high report without one is charged 10 to buy,
and any low report without one gets no offer.

| Reports | Row mass | Both general | First alone | Second alone |
| --- | ---: | ---: | ---: | ---: |
| High, high | $.375$ | $J-\alpha_1-\alpha_2+.10$ | 0 | $s_2$ |
| High, low | $.225$ | $\alpha_2-.10$ | $s_1$ | 0 |
| Low, high | $.25$ | $\alpha_1-.10$ | 0 | 0 |
| Low, low | $.15$ | $.10$ | 0 | 0 |

The use of $.10$ on the two low reports is feasible
because
$$
 \begin{aligned}
 \max\{0,\alpha_1-.25,\alpha_2-.225+s_1,\alpha_1+\alpha_2-J\}
   &\le .10,\\
 \min\{.15,\alpha_1,\alpha_2,.375+\alpha_1+\alpha_2-J-s_2\}
   &\ge .10 .
 \end{aligned}
$$
These are exactly nonnegativity and capacity
of the rows. For instance the first left side
is at most $.092$ and the second at least $.102$.
Check at the five exact points with (184). Each
individual constraint is affine between consecutive
points, as is $0\le u_i^*\le D_i$.

The non-general high masses are $D_i-u_i^*$.
Among general high reports at each site mark
mass $u_i^*$ as insufficient for the grant.
This is possible since their mass is
$q_i-D_i+u_i^*$ and $D_i<q_i$. This marking
can be randomized independently conditional on
each high general report. Charge the same
two later amounts as in 606 except that marked
general reports also pay $3.10-b$. No other
general high report pays more than $2.45-b$.
Use equality for each unmarked one. Charge the
realized option value to every low report as before.

Every low job qualifies since $b+.40\le2.45$.
Each high type can imitate exactly for a gain
$4\alpha_i/(1-q_i)$. Under the prescribed offers
the actual gains attain those quantities as
well. Indeed $K_i=0$ by (184). The only first
low jobs are paired, the archive available
to high second reports only on their own
general offers. All high insufficient jobs
have exactly the two minimum receipts used
in $K_i$, depending on their prices. Every
low type can break even at the reporting date.
Mimicking a high report then gives it no positive
gain, as its largest option value is $.40$ and
the smallest subsequent invoice on those reports
is $2.45-2.05=.40$. It cannot gain on the price.
Use the same private choices, ties and refusal
rights as in 605. Initial gains are nonnegative
by the $L_i$ tests. Office 2 reaches equality
at $635/432$, office 1 at $12777/7450$. Each
then remains indifferent. This verifies (185)
at the actual initial and subsequent decisions.

## Command, output and the price of a higher limit

Site $i$ commands with probability $\tau_i+D_i$.
The probabilities of a sufficient award, a
marked price-6 award leaving $4.90$, and a price-10
award leaving $.90$ are respectively
$\tau_i,u_i^*,D_i-u_i^*$. On exit a low user
keeps $8-b$ less any realized option invoice.
The joint command probability in this implementation
is $.375+\alpha_1+\alpha_2-.10$. For **both**
sufficient, write
$$
 t_i=1-\frac{u_i^*}{q_i-D_i+u_i^*}.
$$
Under the independent marking just described the
probability is
$$
   (J-\alpha_1-\alpha_2+.10)t_1t_2
   +(\alpha_2-.10)t_1+(\alpha_1-.10)t_2+.10 .
$$
A commitment to a different coupling could alter
this joint outcome. Neither office is entitled to
approve on behalf of the other.

Compare two ways to authorize a larger register.
Keep the prices and competitors at the end of 606,
giving the ordinary device access to $1.40$
without any further expense. At its ordinary
commercial proposal O can pay one further cost
on all approvals to bring the limit to $2.05$.
A second accounting shift or a larger irrevocable
debit authorization might permit this. First let O
have the exclusive proposal right, with the old
selective market if anyone refuses. Now O will
pay up to
$$
      V(2.05)-V(1.40)
         =10815187787/12208482000\simeq.88587 .
$$
Take no extra booking at equality. The users
lose $.20371$ and $.04428$ of expected gain
to the displayed precision. The selected device
raises joint commands from about $.75893$ to
$.92417$ and reduces joint adequate awards
from $.75$ to about $.65566$. If asked to
approve just this substitution while the former
deal remained available both users would refuse.

### A real right to keep the earlier contract

Now suppose the $1.40$ solution is signed and
live. The larger capacity opens before collection
of the first payment. O can offer one **amendment**
including revised deliveries, messages and all
invoices, on the same equipment with the larger
capacity. The amendment must be ratified by the
original parties together. If anyone refuses
the earlier deal executes. One interpretation
is that an additional shift becomes available
for an existing order. A seller allowed to design
a fallback in advance knowing of the new shift
would need a separate proposal calculation.
Fix the signed earlier contract, with approval
ties taken and the new cost due only on acceptance.
Allow $b=1.40+x$, $0\le x\le.65$.

This is another optimization over the whole
invoice and price class. Preserve the two
trustees' earlier probabilities $.79,.75$.
The user reservation gains have risen to
$g_1=2251/11050,g_2=151/3410$. Simply change
$e_i-r_i\alpha_i$ in the proof to
$e_i+g_i-r_i\alpha_i$ and use
$L_i=(b+g_i)/r_i-\mu_i$ in (184).
Every preceding upper-bound comparison still
applies including monotonicity in $e_i$ since
the $g_i$ are fixed. Now
$$
 \begin{aligned}
 H_1&=(149/480)x,\quad H_2=(4/15)x,\\
 w_*&=u_2^*=(4/15)x,\quad u_1^*=(227/800)x,\\
 D_1&=427/5525+x/6,\quad D_2=125/1364+3x/20 .
 \end{aligned}                                               \tag{186}
$$
These follow since $H_1-.10H_2$ is nonnegative
and exceeds $H_2-.04$ throughout. Both user
votes bind at their **former** positive gains.

For implementation replace $.10$ in the report
table and joint formulas by
$.10+(41/650)x$. It satisfies the same capacity
inequalities. At zero it is the former assignment.
At $.65$ the allowed interval is
$[2295553/16368000,4263241/30144400]$ and the
chosen mass is $.141$. Also at that endpoint
$u_1^*=2951/16000<24613/132600=D_1$ and
$u_2^*=13/75<25799/136400=D_2$.
Each individual inequality is affine. The
argument for charges, commands and participation
therefore carries through. The two old gains are
preserved by more service and the corresponding
informed rents. No separate private transfers
to voters are required.

The exact price that O can pay for the change
is thus
$$
       V_{\rm amendment}(1.40+x)-V(1.40)
                        =(19667/16000)x .                   \tag{187}
$$
This is (185) after the substitution (186).
The binding right lowers willingness to pay for
the full increase to $255671/320000\simeq.79897$.
At $.85$ a sole proposer expands, a proposer
needing an amendment retains the old order.
At $.75$ both expand. In the latter case the
amendment itself gives about $.92376$ joint
commands and $.61413$ joint adequate awards.
Both grant agents still receive exactly their
required marginal probabilities. A joint grant
would give a different response. Each of these
decisions concerns institutional control and user
welfare on an ordinary arrangement. The funding
ceiling for a cheaper but discretionary pair of
commercial controllers is a separate problem.
