# A smooth inventory goal with nested targets

Use [814](814-a-target-inventory-that-requires-every-contributor.md)
with inventory discount $\xi=\delta<a$.
A discontinuous objective is unnecessary
if the holder has a sufficiently long list
of increasingly precise, increasingly small
benefits tied to the output of all the
earlier interests. The following construction
makes the limiting gradient in 813 exactly
zero. It also exposes a particular reliance
on the physical order of availability.

## A twice continuously differentiable preference

For $n\ge1$ define

$$
 \begin{aligned}
  B_n&=\delta^{n-1}a^{-n},\qquad
  q=\delta/a,\qquad E=R\delta T,\\
  D_n(Y)&=R\sum_{i=1}^n B_i+E B_n-\langle d^{(n)},Y\rangle,\\
  C_k&=\sum_{i=1}^k B_i(R-\langle p_i,x_{i-1}\rangle),\quad C_0=0 .
 \end{aligned}                                                  \tag{70}
$$

Here $D_n$ measures the shortfall from
a **physical** maximum on the first $n+1$
colors. After date $n-1$ the maximum possible
remaining contribution to their scalar score
is $R\delta^n T a^{-n}=E B_n$. Actual
participation may prevent using all of it.
Through date $n-1$ the contribution is as
in (69) with the given truncation. Hence
for every physical history

$$
       C_k\ge C_{k-1},\qquad
       C_n\le D_n(Y)\le C_n+E B_n,\qquad
       B_{n+1}=q B_n.                                          \tag{71}
$$

Choose constants $L,U$ such that

$$
                    E+Uq <L<U<\Delta.                          \tag{72}
$$

This is possible for sufficiently small
$\delta$ at fixed $R$ and fixed desired
$a$ with $Ra>1$, taking
$h=R\sqrt{1-a^2}/(1-\delta a)$ as in (51).
At $\delta=0$ that choice gives
$h^2<R^2-1$, and strict trade with $a>\delta$
persists for small positive discounts.
For example take
$\delta=1/20$, $R=3$, $a=3/5$, $h=240/97$.
Then $K=180/97$, $E=3/19$ and $q=1/12$.
One can take $L=1/2,U=1$.

Let $\psi$ equal one for arguments at most
$L$, zero at and above $U$, and decrease
between them by the formula
$1-10z^3+15z^4-6z^5$, $z=(x-L)/(U-L)$.
Its derivative with respect to $z$ in the
interior is $-30 z^2(1-z)^2$, and its first
two derivatives match at both ends. Choose
$0<\tau<\delta^2$ and set

$$
                V(Y)=\sum_{n\ge1}\tau^n
                              \psi(D_n(Y)/B_n).                 \tag{73}
$$

This is a bounded, nondecreasing stock
objective, in addition to the same depot
income. It is twice continuously Fréchet
differentiable on the entire Hilbert space.
Indeed each gradient is bounded in norm
by a common constant times
$\tau^n\delta^{1-n}$ by (68), and each
second derivative in operator norm by a
constant times $\tau^n\delta^{2-2n}$.
The resulting series converge uniformly,
so differentiation follows by integrating
the finite partial derivatives along line
segments and taking limits. The function
is Lipschitz. At the target history all
$C_n=0$, every term is flat at one by
(71)–(72), and the gradient at $Y^*$ is
zero. This is precisely the missing condition
in (67).

The infinite sum is a specification of
preferences. Its coefficients are computed
by short recurrences and the maximum or
zero tails are geometric. No physical
operation has to evaluate an arbitrary
infinite input. The verification below needs
the current $C_k$, an earlier index if
a target became infeasible, and arithmetic
on the finite table of designs to date.
Reliable records of delivered product
and exact precision on a diminishing scale
are demanding. The function itself uses
**only** $Y$. In particular exchanging
early and late supplies to leave the
inventory unchanged never alters the goal's
ranking.

## The first missed threshold

At opening $n$ (date $n-1$) there are
two possibilities.

1. $C_{n-1}<U B_n$. Every term of (73)
   indexed below $n$ is already at its
   maximum regardless of future production.
   Indeed for $j<n$,
   $C_j\le C_{n-1}<U B_n\le Uq B_j$,
   and use (71)–(72).
2. $C_{n-1}\ge U B_n$. All terms with
   index at least $n$ are zero regardless
   of later behavior, since $C_j$ never
   decreases. At the **first** such opening
   all terms through $n-2$ are already
   maximal by case 1 at the preceding
   opening. Only the term at $n-1$ can
   remain sensitive to production, and
   it concerns just the colors through
   $n-1$. The criterion remains the
   very same function even if this term
   also turns out to be flat.

At case 1, **withholding** at opening $n$
forces $C_n\ge\Delta B_n>U B_n$. Thus
all remaining terms from $n$ on are
irretrievably lost. In particular after
on-path withholding the holder has no
incentive to deliver the missing color.
A production error instead can leave the
earlier active term unsatisfied: at opening
one, choose a feasible first assignment
with $C_1/B_1$ strictly between $L$ and
$U-E$ in the numerical example. Then the
second opening is in case 2, with term one
in its strictly decreasing range even
through the full possible variation of
the tail. That term still cares about
future red and blue production.

These inequalities settle what the
criterion wants on path and after a
withdrawal. To have a complete equilibrium
one must also verify decisions after earlier
errors that may still leave many benefits
within reach.
