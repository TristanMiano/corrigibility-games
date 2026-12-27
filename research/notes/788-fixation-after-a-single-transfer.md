# Fixation after a single transfer

In [787](787-one-transfer-of-an-acquired-standard.md)
even the fraction born with the **exact** pair
tends to one. Here use the specific equilibrium
constructed in 774. At the first end appointment
use (438) for the desired effort on every outcome,
including at endpoints. Keep those service fields
thereafter, with the same choice on jobs and
failures. In particular a job cannot be used to
switch gratuitously among standards giving zero
effort. Launch mixtures can still depend on birth
type, and every later $\tau_j$ remains unrestricted.

## The loss of an individual type

Use (471) and let $v_i=(X_i,Y_i)$,
$w_j=(\chi/\bar X_j,(1-\chi)/\bar Y_j)$, with
stars for the values at $i_*$. Then
$g_j(i)=w_j\cdot v_i$. Write $D_i=1-w_*\cdot v_i$,
$H_j=\Phi_*-\Phi_j$. There are positive constants
$c,C$, allowed to change below, such that

$$
 \begin{aligned}
   D_i&\ge c\left(\|v_i-v_*\|^2+N_i-x_i\right),\\
   H_j&\ge \int D_i\,d\mu_j(i),\qquad
            \|w_j-w_*\|\le C\sqrt{H_j}.                         \tag{480}
 \end{aligned}
$$

Indeed, putting $l=F'(\alpha)$ and using (471),
$D_i$ divided by $\chi/X_*$ equals

$$
 F(\alpha)+l(x_i-\alpha)-F(x_i)
          +F(x_i)-P_i+l(N_i-x_i).
$$

The first gap bounds a positive multiple of
$(x_i-\alpha)^2$. On the active interval
$B''(q(t))=\psi'(t)/q'(t)$ is bounded above by
a strictly negative constant by (310), since
$\psi'\ge .625$ and $0<-q'\le .265/.0196$.
Thus the tangent gap dominates the indicated
square by integration. The other two gaps are
nonnegative and bounded. Their squares are
therefore controlled too, and $F$ is Lipschitz.
This gives the first inequality and $D_i>0$
except at $i_*$ by the equality test of 785.
The logarithm tangent gives the second, and
averaging the first gives the last since the
two means are bounded away from zero.

The relative log growth of any fixed type satisfies

$$
 \log\frac{g_j(i)}{g_j(i_*)}
 \le\frac{-D_i+(w_j-w_*)\cdot(v_i-v_*)}{g_j(i_*)}
 \le -c D_i+C H_j .                                             \tag{481}
$$

Use (480) to bound the cross term by
$D_i/2+C H_j$. The denominator is uniformly
bounded above and is at least one by (473).
By (478), on **any** interval from generation
$h\ge1$ to $m>h$ the product of the growth
factors at the optimum is at most $1/a_h\le1/a_1$
and the sum of $H_j$ is bounded by $-\log a_1$.
Consequently $\prod_{h\le j<m}g_j(i)$ is bounded
uniformly in $i,h,m$, and for each fixed start $h$
it tends to zero at every $i\ne i_*$.

## What about arrivals from other types?

Let $\nu_j$ be the positive measure of recruits
whose service fields differ from their parent's
**birth** fields. Then

$$
 \mu_{j+1}\le g_j\mu_j+\nu_j,\qquad
 \|\nu_j\|\le C\int(N_i-x_i)\,d\mu_j(i)\le C H_j .              \tag{482}
$$

To see the middle bound, condition first on
a launch arm before sampling any job. An
initial change costs $r_0$ in extra normalized
writes. If the launch was unchanged and the
end choice of service fields will differ,
then it will differ on a failure as well.
A failure has probability at least $1-\bar z$
and costs one extra write in that case. This
accounts for at least $r_0(1-\bar z)$ in extra
expected writes on the arm. If neither occurs,
no different pair is supplied at any age.
The ratios of **realized** contributions of
the sampled record to population means are
uniformly bounded, since the product and
recording slots are bounded and both means
have positive lower bounds. Thus even after
weighting for actual recruitment the outgoing
mass to different fields is bounded by the
claimed constant times the expected excess.
Counting transitions to a different client
alone here would invalidate this argument.

Iterate (482) on the complement of $i_*$. Its
mass at $m$ is bounded by the integral of
the fixed-type product starting at 1 against
$\mu_1$ on that complement, plus the sum over
$j=1,\ldots,m-1$ of the integrals of products
starting at $j+1$ against $\nu_j$ there. Use
one for an empty product. Every fixed starting
term tends to zero by bounded convergence
using (481). The tail after any fixed cutoff
is bounded uniformly by a constant times the
tail of $\sum H_j$, which vanishes by (478).
Hence

$$
                     \mu_m(\{i_*\})\longrightarrow1.           \tag{483}
$$

There need be no finite date with mass one.
Exact copying matters twice. It gives an
absorbing optimum and limits later introductions
of other types to decisions with a summable
total loss. Independent errors at every copy
could violate both conditions. This conclusion
also relies on the operating convention at the
ends of the effort interval. The earlier proof
of weak convergence did not need (482).

## Quantities controlling the limit

For example a valid coefficient on the squared
displacement in the tangent gap is
$.625(.0196)/.53$. In (482), realized personal
output on a site is at most $\rho+1$ by (408)
and the net product division, and the archive
contributes at most one. Thus in these markets
one may bound the realized growth weight by
$\max\{(.25+1.1)/.25,1/.2\}=5.4$. This gives
an explicit bound on **all** introductions
of different service fields after the pulse:

$$
 \sum_{j\ge1}\|\nu_j\|
 \le \frac{5.4 X_*}{r_0(1-\bar z)\chi l}(-\log a_1).
$$

Also the number of generations with at least
mass $\eta>0$ at $D_i\ge\delta>0$ is at most
$(-\log a_1)/(\eta\delta)$ directly by (480).
This latter test concerns a fixed deficit. It
cannot establish (483) by itself, since arbitrarily
nearby points on (438) have positive but arbitrarily
small deficit. As the pulse shrinks these estimates
give no uniform time to fixation, consistent with
the finite horizon comparison of 787.
In fact, for one pulse from the diffuse start
and no subsequent acquired copying, $a_1\le\tau_0$
and $a_m\le (5.4)^{m-1}\tau_0$. The first bound
uses the common sampling probability and mean
growth one. In every later generation only
the exact type itself can supply an exact copy.
Consequently for $\tau_0<1/2$ even reaching
half the population requires

$$
              m\ge 1+\frac{\log(1/(2\tau_0))}{\log(5.4)} .
$$

This lower bound diverges as the initial supply
vanishes, despite fixation for every positive pulse.
