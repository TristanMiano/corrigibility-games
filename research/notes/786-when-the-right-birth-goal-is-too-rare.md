# When the right birth goal is too rare

In [785](785-which-receptiveness-would-the-lesson-spread.md)
one can say more about spread. It matters
whether inheritance can actually supply a
**joint relation between preferences** and
not just all the separate numerical values
to arbitrary precision.

## Convergence if the relation is transmitted

Use the fixed response and copying rule
of 785. Write $\mu_j$ for the law of birth
pairs at generation $j$. Then
$\mu_{j+1}=g_j\mu_j$ by (468), with each
type's $X,Y$ fixed. Let

$$
  \Phi_j=\chi\log\bar X_j+(1-\chi)\log\bar Y_j,\qquad
  \Phi_*=\chi\log(b+F(x_*))+(1-\chi)\log(1-\omega x_*).
$$

The latter is the highest possible value
by (469), concavity and (470). The former
is nondecreasing. Indeed apply concavity
of the log to the ratio
$\bar X_{j+1}/\bar X_j$, the mean of
$g_j$ under the law reweighted by
$X/\bar X_j$, and similarly for $Y$.
Adding the two inequalities gives

$$
          \Phi_{j+1}-\Phi_j\ge\int g_j\log g_j\,d\mu_j\ge0,
$$

where the last inequality uses mean
growth one. At any fixed type $i$,

$$
  \log g_j(i)\ \ge\ \chi\log X_i+(1-\chi)\log Y_i-\Phi_j         \tag{473}
$$

by the same concavity.

Suppose for every $\epsilon>0$ the
initial law assigns positive mass to the
types with the two log terms on the
right of (473) summing to more than
$\Phi_*-\epsilon$. Then $\Phi_j\to\Phi_*$.
Otherwise fix $\epsilon$ smaller than
half the shortfall in the limit. The
indicated set must grow by a factor at
least $\exp(\epsilon)$ every step,
contradicting mass one. An atom $a>0$
at an efficient birth pair even gives
$\sum_j(\Phi_*-\Phi_j)\le-\log a$ by
tracking its mass. Arbitrarily small
mass with full support **on the curve**
(438) through the feasible region also
suffices, without the atom. In this
statement support on the curve means a
positive component of the initial law
giving mass to every relative open
neighborhood there.

The mean $x$ therefore tends to $x_*$
by the strict maximum in (470). The
gaps in (469) go to zero in the mean.
Indeed

$$
 \bar X\le b+\int F(x_i)d\mu(i)\le b+F(\bar x),\qquad
 \bar Y\le1-\omega\bar x .
$$

A persisting strict gap would reduce
the weighted logs by a positive amount.
Strict concavity makes the operating
rates concentrate at $x_*$, even at
individual season choices sampled with
the discount weights. For example use
the tangent to $F$ at $x_*$, whose
gap has a unique zero. The probability
of a paid initial edit goes to zero
since each costs at least $r_0$ extra
expected writes.

For $0<x_*<\bar z$, even the birth
pairs concentrate at (438). The chance
of an unchanged launch approaches one,
so the first season's rates force the
initial $k$ to approach $q^{-1}(x_*)$.
In a neighborhood of this positive
interior threshold, failure at the first
worker still has probability at least
$1-\bar z>0$. For any pair off (438)
there the next effort is different by
774. Thus a solitary amendment on that
failure is compulsory for optimality.
Its excess write probability could
not vanish if a positive mass of
unchanged launches off the curve
persisted. Continuity on the curve
now gives convergence of the second
field as well.

## Why full support on both coordinates can fail

Take instead a birth distribution with a
strictly positive density on the whole square,
absolutely continuous with respect to area.
Every open set is represented. But both the
curve (438) and the edge $k=0$ have zero mass.
Weighting by the bounded factors (468) cannot
create mass on them in any finite generation.

For any pair outside these sets there is
a uniform lower bound on the **extra**
changes needed to start a career with any
worker agreements. Specifically,

$$
  N_i-x_i\ \ge\ r_0(1-\bar z)\frac{x_i}{\bar z}.                 \tag{474}
$$

Condition on a launch arm. A paid arm already
incurs $r_0$ extra in the normalized count.
An unchanged active start must use a solitary
change on a first failure by 774, giving at
least $r_0(1-\bar z)$ extra. An unchanged
inactive start with positive later activity
must switch to an active goal at the first
end appointment. It cannot wait for a sale
that its continuation would not induce.
If no such activity is desired, its client
rate is zero. Thus every arm with a positive
rate, which is at most $\bar z$, satisfies
the inequality. Average over the arms to
obtain (474).

Put $d=r_0(1-\bar z)/\bar z$. The following
bound holds at **every generation** from
this diffuse start:

$$
  \Phi_j\le\max_{x\in J}
   \left\{\chi\log(b+F(x))+
          (1-\chi)\log[1-\omega(1+d)x]\right\}<\Phi_*           \tag{475}
$$

whenever $x_*>0$. The logarithm is defined
since $(1+d)\bar z\le1$. At positive $x$
the quantity is strictly below the original
competitive objective and at zero the
latter is strictly below its optimum.
Continuity and compactness give uniform
strictness. In particular (473) implies
that the missing birth standard would
grow strictly if introduced at rarity at
**every** such population, by a factor
uniformly above one. This conclusion uses
no continuity of the selection map at
the eventual limit of the birth laws.
Concentration of a sequence of continuous
densities around an exact goal is not
enough to bound the loss from actually
rewriting a slightly different one.

For example in (471) with calibration,
every cohort satisfies

$$
       \bar N-\bar x\ge
             .5\,\frac{23}{75}(.5025)=.07705 .                 \tag{476}
$$

No amount of selecting within that initial
law makes the excess disappear. Nor does
this say the population will be unable
to cooperate. All the lines can still be
taught and voluntarily change. The loss
is in the **choice to spend scarce capacity**
on a launch or a unilateral correction
instead of preserving an existing goal.

## Constructing the relation

This effect needs a genuinely discontinuous
price on *any* edit, the same recording
cost for a minute adjustment and a large
one, and exact copying of the inherited
fields. A reserved time slot spent whenever
the write switch is operated supplies a
possible source. Continuous distances and
the division of an idealized large population
are mathematical assumptions. A finite
installation table may contain the exact
pair already, or lack it entirely.

There are feasible ways to supply the
missing choices. One production standard
can encode $k$ and compute $n$ from (438)
at commissioning. With (408) this uses just

$$
                   n=k+I+.25(1-k)^2
$$

on the active interval. The identity follows
from $Au=.125(1-k)^2-I$. Such a paired
installation can be copied by the same
goal archive. Ordinary mutation selecting
both fields independently from smooth
densities is different, since it still
gives the exact relation probability zero.
Provision of a positive component on the
curve suffices for the convergence result
if no further mutations occur.

No parent in this game values offspring.
It would be unwarranted to assume the
parent will pay to set up such reproduction.
An operator about to be commissioned has
no earlier independent decision in this
model either. The **operating** student
in 775 has an incentive to pay to enter
the right relation for the lesson. Whether
those very choices can transmit the relation
to future operators is a separate question.
