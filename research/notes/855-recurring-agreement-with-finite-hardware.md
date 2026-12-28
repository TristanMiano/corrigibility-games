# Recurring agreement with finite hardware

For any fixed center $c$ in the continuing
market [854](854-which-interests-to-center-the-guard-on.md), suppose there
is no further ability to recalibrate.
This restriction might be a physically
sealed part, a one-use opportunity as
in (230), or an adjustment so expensive
that the operator would never buy it.
The changes in force within that part
are negotiated freely. What becomes
of the original and subsequent concerns?

## One holder's empirical frequencies

Let $m=2M+1$, $Y_t=w_t-c$. On a fair
sign advance from $y$ to $y\pm1$,
staying at the same endpoint if the
move would leave $[-M,M]$. This
transition matrix is symmetric, so
the uniform distribution on its $m$
states is invariant. To establish
attraction without assuming mixing,
drive any two initial states with
the same signs. Any $2M$ consecutive
positive signs coalesce **all** states
at $M$. The probability of failing to
coalesce by time $n$ is at most
$(1-2^{-2M})^{\lfloor n/(2M)\rfloor}$
for $M\ge1$. Coupling one copy to the
uniform initial law proves exponential
convergence and hence uniqueness.

For any bounded statistic of the current
state and sign the average over the first
$n$ appointments tends almost surely
to its mean under independent uniform
state and sign. Indeed at a lag $j\ge1$
the conditional expectation given the
earlier state and sign differs from the
invariant mean by at most twice the
supremum norm times the preceding bound
at $j-1$. Thus cross moments about
that mean decay summably and the mean
square error of an average is $O(1/n)$.
Sum these bounds along square $n$ to
obtain almost sure convergence there,
and bound the gaps by the vanishing
fraction of added terms. This argument
applies to each of the finitely many
indicators simultaneously.

In particular, almost surely

$$
 \begin{array}{ll}
  \text{fraction of negotiated changes}
       &=2M/(2M+1),\\
  \text{fraction of ordinary orders alone}
       &=1/(2M+1),\\
  \text{mean weight and mean public adjustment}
       &=c,\\
  \text{mean squared weight deviation from }c
       &=M(M+1)/3 .
 \end{array}                                                     \tag{231}
$$

Read the equalities as limits. The
ordinary orders arise exactly on the
two outward endpoint events. Summing
the integer squares gives the last
identity. $M=0$ is the deterministic
extension with compulsory fixed goals
and every customer still buying an
order. For $c>0$ the limiting fraction
at strictly negative weights is
$(M-c)_+/(2M+1)$, with the symmetric
formula for $c<0$. Every attainable
weight is visited infinitely often,
so there is neither final fixation nor
persistent departure from the old
neighborhood for $M\ge1$.

## Does the founder gain on a typical late date?

The same limits give a sharper distinction
between earlier welfare and the interests
actually in control. Measure the average
score of a fixed earlier weight $q$ on
the realized productive history and
transfer stream. Relative to its own
independent choice at $x=q$, the
limiting average per date is

$$
     \frac12+\frac{2\delta V_M(M)}{2M+1}
              -\frac{M(M+1)}6-\frac{(c-q)^2}2 .                \tag{232}
$$

In fact this difference at one date
is $s-(x-q)^2/2$. The mean payment
from (218) is $1+\delta(V_M(M)-V_M(-M))/m$
because every adjacent difference of
$V_M$ enters from both endpoints with
weight $1/(2m)$. The blocked steps
enter with increment zero. By (231)
the mean squared deviation of $x$
from $q$ is $1+M(M+1)/3+(c-q)^2$
as $x=c+Y_t+u_t$. This proves (232).
The same old criterion would gain
$1/2$ per date under a permanent freeze
at itself with efficient current orders.

In particular the founder that deliberately
centers on $q=c$ and paid less than
(224) at displacement zero **prefers**
the purchased device in discounted
expectation. Yet at any fixed discount,
sufficiently wide registers yield
strictly negative long-run average
relative even to independent choice,
since $V_M(M)\le T M$ by (219) and
oddness. Early welfare can be high
while the priorities it paid to allow
spend much time far away. The original
preference here still discounts at
$\delta$. The average is a diagnostic
of what late operation delivers at
that preference, not a replacement
evaluation of the initial decision.

Conversely at fixed $M\ge1$ sufficiently
patient agreements beat even the frozen
orders on the founder's average as well
as its prior. There is exactly one
discount in $(0,1)$ at which these
averages coincide, given by

$$
           \frac{2\delta V_M(M)}{2M+1}=\frac{M(M+1)}6 .          \tag{233}
$$

For proof the expected state at every lag
starting from $M$ is nonnegative by
monotone coupling to the uniform law.
It decays exponentially by the same
coupling estimate as above. Thus the
left side is continuous strictly
increasing from zero (the first state
is positive) and has a finite limit
at discount one. To evaluate that
limit solve the undiscounted Poisson
equation (218) on odd functions. Its
solution is
$V(y)=y[M(M+1)+1/3]-y^3/3$.
The interior second difference is
$-2y$ and $V(M)-V(M-1)=2M$ as required.
The series of means converges absolutely
and solves the same equation. An odd
difference of solutions is harmonic
and hence constant by coupling, thus
zero. Consequently $V(M)=M(M+1)m/3$
and the limit of the left side is four
times the target in (233). The direction
on either side follows by strict
monotonicity. A capability increase
widening the range can therefore improve
the authorized value while taking the
average late delivery across a genuine
welfare boundary.

The width dependence is quantitative.
Let $\delta_M$ denote the unique root
of (233). Then $M^2(1-\delta_M)\to
\lambda_*$, the positive root of

$$
       \frac{1-\tanh(\sqrt{2\lambda})/\sqrt{2\lambda}}
                         {\lambda}=\frac16 .                   \tag{234}
$$

Indeed at $\delta=1-\lambda/M^2$,
$aM\to\sqrt{2\lambda}$ and (223)
gives (234)'s left side as the limit
of the left side of (233) divided
by $M^2$. With $b=\sqrt{2\lambda}$
that expression is
$2\int_0^1 s^2(\tanh(bs)/(bs))^2\,ds$,
by integrating $\tanh^2$. It decreases
strictly from $2/3$ to zero since
$\tanh z/z$ decreases strictly for
$z>0$ by strict concavity.
Bracket $\lambda_*$ by any two positive
values and use the strict inequalities
at those points for all large $M$,
then shrink the bracket. This establishes
the limit without interchanging the
calendar and capacity limits. It assumes
the larger production and payment
budgets needed by each compared market.
