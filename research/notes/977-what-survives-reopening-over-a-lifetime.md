# What survives reopening over a lifetime?

For a public law of private values at date $t$, use
the renewed proposal right of [976](976-the-customer-can-reopen-a-signed-deal.md).
Put

$$
   R_t=\max_{a\ge0} a^2\Pr(|u_t|\ge a),\qquad
   e_t=u_t\mathbf1_{\{|u_t|\ge a_t\}},\qquad
   M_t=\mathbb E_t e_t ,                                        \tag{565}
$$

where $a_t$ is a maximizing magnitude present in the law.
Use zero for the empty opportunity and choose the largest
maximizer among present magnitudes on a tie. A public sign
or other fresh signal is included in this calculation.

## Equilibrium and residual drift

From a review goal $v$ use preparation $w=v-M_t$.
Require a signed gain $L=H R_t/(2\Pr(|u_t|\ge a_t))$,
i.e. $H a_t^2/2$. A participating type proposes
$x=v'=w+u_t$ and pays $L+Hu_t^2/2$. Otherwise use
$x=v'=w$. Here and below $H=T_l$ or $T$. From 976
the posted terms maximize expected gain over all initial
menus, since a nonnegative least gain is a posted price
for an opportunity worth $Hu_t^2/2$. An optimal positive
price is attained at some such value in the finite list,
with participation at the threshold. The expected current
improvement over refusal is $H R_t/2$.
The new goal after agreement voluntarily keeps control
until the next review. The customer may accept the
original terms when already efficient. The stated
retention reservation uses the actual counterproposal
on every participating nonzero type.

Starting at $w$, service and value before the menu are

$$
 \begin{aligned}
  V_t(w)&=H(w+M_t),\qquad J_t(w)=H w^2/2+D_t,\\
  D_t&=H R_t/2+\delta\mathbb E_t C_{t+1}.
 \end{aligned}                                                  \tag{566}
$$

This follows by the joint optimum, withdrawal quantities
and the earned reservation gain. The exact same private
preparation comparison as (544) gives
$Y_t(v)=Hv$, $Q_t(v)=Hv^2/2+C_t$ and
$C_t=D_t+HM_t^2/2$. This proves the assumed continuation
in 976 by backward induction. In the infinite market
iterate to obtain the bounded constants and verify
service using mean-zero increments
$v'=v+e_t-M_t$. For a direct check of actual income,
the mean payment is $H(R_t+\mathbb E_t e_t^2)/2$,
while the expected squared displacement uses the sum
of conditional variances of $e_t$. Substitute in (546)
with $e,M$ in place of $\lambda,m$. Polynomial resources
and truncation then suffice as before. Earlier review
welfare uses $Q_t(v)+(a-v)Hv$ for each earlier $a$.

Thus convergence at reviews is again governed by
summed conditional variance, now of the **served**
demands, with all unserved ones replaced by zero. This
direction of causation comes from actual bargaining.
No one stipulated that weak demands were intrinsically
unsuitable for a change in terminal values.

In (555)'s example take the low type of magnitude
$1-c\epsilon>0$, constant $c>0$. All are served if

$$
                 (1-c\epsilon)^2>1-\epsilon,                  \tag{567}
$$

and only high types if the inequality is reversed, by
(565). At fixed $c\le1/2$ all are served and review
variance is exactly that with full observation. At
$c>1/2$ eventually only high types are served. For
$1/3<\alpha\le1$ and $0<c\le1/2$, reopening by itself
therefore turns endless review reversals under 972
into convergence, **with every single customer still
buying a real change**. At $1/2<c<1$ the low type
also wanted a change under the old menu but loses
service now, leaving reversals intact. The switch
in incidence and the switch in directional stability
come apart.

## What can be lost even with symmetric signals?

For sign-symmetric laws let $S_t=\mathbb E_t u_t^2$,
$B=b^2$ and $Q_t^e=\mathbb E_t e_t^2$.
For $R_t>0$ a useful bound is

$$
       R_t\le Q_t^e\le S_t
        \le R_t(1+\log(B/R_t)).                                \tag{568}
$$

The first two comparisons use actual coverage. For the
third integrate the tail probabilities of $u_t^2$ over
$[0,B]$, bounded by $\min(1,R_t/y)$ at $y>0$.
A zero $R_t$ implies all are zero. At a fixed bound $h$
on the number of magnitudes one also has $S_t\le h R_t$,
by summing the separate contributions. Thus with
boundedly many magnitudes the test for review convergence
under reopening, under 969 and under observation is
the **same** on these symmetric laws, by (548).
Unbounded variety of values may change that conclusion.
There is no uniform constant in (568) comparable to
the factor in (548).

## Unlimited reversals or a last voluntary sale

Here is a rational construction with a unique optimal cutoff
at every date. Divide the calendar into blocks indexed
by $h\ge2$. In block $h$ take $n_h=\lceil4^h/h^2\rceil$
independent appointments. The demand sign is fair and
private, independent of magnitude. Possible magnitudes
are $a_j=2^{-j}$ for $0\le j\le h$. Prescribe tail masses

$$
       \Pr(|u|\ge a_0)=2\cdot4^{-h},\qquad
       \Pr(|u|\ge a_j)=4^{j-h}\quad(1\le j\le h).              \tag{569}
$$

They are strictly increasing through one. At the highest
magnitude the revenue score is $2\cdot4^{-h}$ and at
every lower one $4^{-h}$. Thus (565) selects **only**
unit changes. The sum of their probabilities over
all appointments is finite by $\sum h^{-2}<\infty$.
Almost surely only finitely many amendments occur,
since the expected total count is finite. There is no
preparation at these symmetric openings. The choice to
cease actually selling on a path has required no final
closure of the capacity to change. Every sign and every
future magnitude remains possible on its appointment.

In contrast, each $2\le j\le h$ contributes
$(3/4)4^{-h}$ to $S_t$ at a single appointment.
Summing with $n_h$ gives at least
$3(h-1)/(4h^2)$ in the block. Hence $\sum S_t=\infty$.
By (548) and 972 the review goals under the same private
values without reopening visit arbitrarily large
positive and negative levels almost surely. So do
the goals when $u$ is fully observed at negotiation.
In fact essentially all customers can keep buying
changes in the former model. Below the level $1/2$
the virtual magnitude at $2^{-j}$ for $j\ge2$
is $(2/3)2^{-j}$ by (536). For $1/2$ it is zero,
because the mass of the highest type is doubled.
A merger may be needed near the top. But the loss
of participation need not be bounded by examining
that merger: a pooled block of entries below and
including $1/2$ ending at $1/2$ has positive weighted
average whenever it includes any lower level. The
strictly positive highest virtual value one is never
merged. Since $h\ge2$, the zero at $1/2$ must be
pooled with at least one lower entry. Thus all final
coefficients are strictly positive and in this
construction every single encounter in 969 buys an
amendment. Earlier values remain relevant in both
environments even after the physical resources of
every earlier customer cease to give it bargaining
power.

The appointments increasingly often involve small
interests. One physical motivation would be a succession
of users with decreasing dependence on a common product,
with rare large users remaining. The public block sizes
and particular rare-event rates in (569) are chosen
to test sharpness, and convergence versus divergence
here is a limit claim about a class with growing
representation of values. Uniformly frequent demands
above a fixed positive size would give a positive
floor for $R_t$ and recurrent unbounded review movement
under the same symmetric laws. All calculations keep
ordinary sales, physical loss, truthful self-selection
and the same range of actual preferences in view.
