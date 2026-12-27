# How joint failure changes the optimal license

Consider the entire interval of possible dependence of the two
fitting events in [562](562-when-the-common-offer-loses-a-local-job.md),
holding **each** reliability at $.8$. The exact resale constraints
of [563](563-what-a-processor-can-earn-by-imitating-another.md)
let us go beyond the first boundary. They also locate an economic
difference from a two-value auction with the same downward incentives.

Keep the offer to R with both sites, $\lambda_i=3.6$ and cent
criteria as in 562. Write $a=\pi_0$, so $\pi_1=\pi_2=.2-a$ and
$\pi_{12}=.6+a$. The feasible interval is $[0,.2]$.
Here $v=(.612,1.05)$ and $h=(.620,1.055)$ in (50).
Declare $r_i=s_i/v_i$, $u_i=a r_i-\pi_i$. Define
$$
 a_1=\frac{.2}{1+r_2}=\frac{42}{1535},\qquad
 a_2=\frac{1}{1+r_1+r_2}=\frac{238}{4213}.
$$
These are about $.02736$ and $.05649$. The first is where
$u_2$ vanishes, the second where $L=\pi_{12}-u_1-u_2$ vanishes.

## Three regions

There is an optimal menu with the following rents and selective
availability in state 0. All working interests are served, and
every singleton state offers both jobs. In every row $U_0=0$.

| Joint failure | $U_1$ | $U_2$ | $U_{12}$ | $x_1(0)$ | $x_2(0)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $0\le a\le a_1$ | 0 | $v_2-h_1$ | $v_2$ | 0 | $1-h_1/v_2$ |
| $a_1\le a\le a_2$ | 0 | $v_2-v_1$ | $v_2$ | 0 | $1-v_1/v_2$ |
| $a_2\le a\le .2$ | $v_1$ | $v_2$ | $v_1+v_2$ | 1 | 1 |
On shared boundaries either adjacent row works and public mixtures
can tie. In the interiors the table fixes all optimal allocation
probabilities on states of positive probability. At the endpoints
the menu actions for zero-probability states are extensions. The
owner could also have assigned a site directly to E. Even the two
independent prices beat the best such assignment since only
marginal fits matter for each single channel and (45) is strictly
maximized by its common charge here.

**Proof for low joint failure.** Ignore the additive constant
$\sum_i .8D_i$ in (49). Use $v_i x_i(0)\le U_i$. In the
notation of 562 write $x_2(1),x_1(2)$ for the other two low
allocations. The remaining objective is at most
$$
 u_1 U_1+u_2 U_2-\pi_{12} U_{12}
       +\pi_1 s_2 x_2(1)+\pi_2 s_1 x_1(2) .
$$
Here the direction of the **other** imitation matters. Since
$u_2\le0$, substitute $U_2\ge U_{12}-h_1$, then
$U_{12}\ge U_1+v_2 x_2(1)$. This gives
$$
 -L U_1-u_2 h_1+
 v_2[.2r_2-.8]x_2(1)+\pi_2s_1x_1(2) . \tag{51}
$$
The positive bracket uses $\pi_1+\pi_0=.2$ and
$\pi_2+\pi_{12}=.8$. Here $L>0$, so take $U_1=0$ and
both remaining allocations at one. Equality for strict signs
imposes the first row. To verify feasibility directly, for
each true state the maximal values of imitating the four
different reports in the implementing menu of 563 are
$$
\begin{array}{c|rrrr}
 &0&1&2&12\\ \hline
0 &0&-.620&-.625&-.625\\
1 &0&0&-.013&-.005\\
2 &.430&.430&.430&.430\\
12&.430&1.050&1.042&1.050
\end{array}
$$
The diagonal always maximizes. This checks all incomparable
deviations too. For example a true singleton 2 taking report 1
uses site 2 selectively and thereby gets the extra $v_2$, but
loses $h_1$ on the license for site 1. Ties are substantive.
The table is a construction with chosen acceptance and release.
**Remaining probabilities.** For $a_1<a\le.08$ both $u_i>0$
and $\pi_j r_i>\pi_{12}$, so (48) applies. At $a_1$ the same
weak upper bound in 562 still holds and the second row is feasible.
At $.2$, only the common states remain. The no-reservation
calculation in 561 then gives the fully inclusive offer. Its
value is constant in $a$. For **each** feasible menu the
expected value is affine in $a$ with fixed weights and unchanged
conditional choices. It therefore cannot beat full coverage
between $.08$ and $.2$ if it fails to beat it at both endpoints.
Equality in the interior requires equality at $.08$, which fixes
all four positive-probability types there. At $a=0$ and $.2$
one can keep hypothetical reports with zero frequency. Even if
omitted, a missing type can take a best response and be included
as a redundant report. Equivalently (51) uses no weight on the
empty allocation at zero, and (47) uses only the two possible
types at $.2$. These arguments complete the intervals.

## Why translating the wrong price loses revenue

If the buyer instead faces the ordinary additive sale in 563,
replace $h_i$ by $v_i$ in (50) while keeping the additive
objective constant. The proof of (51) then uses $v_1$ in place
of $h_1$ and the second row of the table attains its bound too.
For $a<a_1$ the actual license problem thus returns an additional
$$
 (\pi_2-a r_2)(h_1-v_1)>0 .
$$
At $a=.01$ the difference is $533/525000$ in expected current
return. This is small yet strict, and disappears completely
above $a_1$. It is a comparison of optimal objectives after
aligning constants. The working operator can pool on a zero
toll that a monetary operator can only use selectively.
Using an incentive constraint with a uniform marginal
difference would miss the value of that pricing discretion.
From the parties' original perspective, in the absence of E
assignment after a refusal, write $R(a)$ for the loss of original
product relative to separate inclusive offers. Within each row
$$
 R(a)=a\big[4.2(1-x_1(0))+4.375(1-x_2(0))\big]. \tag{52}
$$
The joint conditional operation and original gains depend on
the actual entries taken at ties. More shared failure can leave
less original product for a given pricing regime and then more
product on crossing its boundary. The change is in how selective
service is rationed. Neither the individual chances of fitting
nor the preservation of actual use preferences has changed.
Independent compatibility checks, a common replacement controller
or redundancy sharing a power supply could give different
dependence. The table is a distributional comparison. It does
not assume that any actor can or would choose those correlations.
