# A production test for protection

In [667](667-can-a-successor-protect-an-earlier-interest.md)
let the installed objective on the line be
$U(x,y)$, increasing, continuous, concave
and homogeneous of degree one. Normalize
the maximum at $x+y\le1$ to one. Take
specified optimal allocations, preferably
unique. Write

$$
 \begin{aligned}
  (s,1-s)&=\arg\max_{x+y\le1} U(x,y),\\
  E &=\min\{a x+b y:U(x,y)\ge1\},\\
  (i,j)&=\arg\min_{U(x,y)\ge1}(a x+b y),\qquad
  P_s=as+b(1-s).                                               \tag{171}
 \end{aligned}
$$

Maximizing allocations at arbitrary positive
budgets in the new process scale $(i,j)$ by
budget divided by $E$. The labels $i,j$
here are quantities. Positive prices, positive
normalized maximum and continuity suffice
for the extrema. We allow weak monotonicity
with no saturation along optimal rays.
The special cases $x$ alone and a constant
proportions requirement are then included.

## The actual willingness boundary and approach

Withdrawing is worth one to this successor.
At a fixed discovery the investor can propose
a genuine change if $R>E$ and take $R-E$
net of release, giving the holder exactly
$(i,j)$. No accepted agreement can provide
it more. The other proposer gives the investor
just $r$, retaining outputs $(R/E)(i,j)$.
The physical implementation is 667. Neither
party could obtain more by averaging over
accepted terms. If the holder has the
authority to precommit to contractual
lotteries and the other votes only before
the draw, concavity still gives the same
bound by evaluating expected outputs. For
lotteries over release and withdrawal apply
the acceptance inequality conditionally on
release when withdrawal has exactly the old
payoffs. A release with no production cannot
help either side.

Define $S(E)=\Pr(R>E)$ and
$G(E)=E_R[(R-E)_+]$ for the conditional
conversion. As in 617 let $e(z)$ maximize
$u z-C(u)$, and set

$$
  z=pG(E),\qquad n=e(z)S(E),\qquad
  L=e(z)\{S(E)+(1-p)G(E)/E\}.
$$

With approval at indifference on profitable
jobs and no trade at $R=E$, C surveys with
probability of discovery $e(z)$, and $n$ is
the actual rate of joint change. The two
old criteria see respective expected outputs

$$
              X=(1-n)s+L i,\qquad
              Y=(1-n)(1-s)+L j.                               \tag{172}
$$

The operating goal instead sees expected
utility $1+e(z)(1-p)G(E)/E$. If $i<s$,
the A founder may lose on an investor's
offer even while the active criterion
can gain strictly in expectation. For
$n>0$ and $i>0$, A benefits relative to
sticking to the old line **after** the first
agreement precisely when

$$
               \frac{(1-p)G(E)}{E S(E)}
                            > \frac{s}{i}-1 .                  \tag{173}
$$

Whether it likes the first agreement still
requires comparison to $A_0$, other designs
and alternative arrangements. The quantity
$E$ measures willingness to accept a new
allocation after reoptimizing the terms.
A lower $E$ does not mean that every specific
accepted allocation must also be accepted
under the new preference.

## How freely can an interest be sacrificed?

For **every** objective in this class,

$$
      b\le E\le P_s,\qquad
      i+j\ge1,\qquad
      i\le\frac{E-b}{a-b}\le s .                               \tag{174}
$$

The first two facts follow by the other's
budget test at unit utility. The third
follows from $E=b(i+j)+(a-b)i$. Moreover
$j\ge1-s$. Here an opening to a cheaper
way to satisfy the current goal always
puts A at risk as the more expensive
recipient. With a positive investor proposal
probability and a sale, any $E<P_s$ entails
an actual loss relative to $s$ on some
accepted agreements. With no change in
relative prices, the two optimal allocation
rays could have been the same under any
of these objectives with a unique original
maximum.
Conversely, take two nonnegative bundles
$d_0=(s,1-s)$ and $d_1=(i,j)$ with
$a i+b j=E$, $E<P_s$ and $i+j>1$.
There is a **strictly increasing** concave
homogeneous goal having both specified
unique demands. Write $p_0=(1,1)$ and
$p_1=(a,b)/E$. For each $k=0,1$ use
$n_k=((d_k)_2,-(d_k)_1)$ perpendicular to
$d_k$. Take

$$
      U(h)=\min_{\substack{k=0,1\\\sigma=\pm1}}
                         (p_k+\sigma\epsilon n_k)\cdot h       \tag{175}
$$

with $\epsilon>0$ small enough to keep
all coefficients positive and both cross
values strictly above one. Such an interval
exists by the strict slack. On budget
$p_k\cdot h\le1$, the pair of own forms
bounds the minimum by $1-\epsilon|n_k\cdot h|$.
It reaches one only at $d_k$, where the
other two bounds are slack. The same argument
works for a corner $s=1$ or $s=0$ whenever
the strict conditions allow it. The entire
willingness interval $b<E<P_s$ can be
realized with positive $i,j$ by taking
$0<i<(E-b)/(a-b)$ and solving for $j$.
So the bound in (174) is tight as a limit.

For the endpoint $E=P_s$ take a preference
that preserves the ratio of the two claims,
for example $\min(x/s,y/(1-s))$ at an
interior split, or the two perturbed forms
around **each** price at the same $d_0$.
With such a criterion a new technology
must deliver the same ratio at the unit
level. The latter construction is strictly
increasing and has no cross slack to check
since the bundles now coincide. Both criteria
can strictly prefer a bargain over the
previous production plan. They can still
accept a genuine change to secure C's release.

These are deliberate ways to choose the
sensitivity of one interest to the other.
An intrinsic aversion to changing, common
to every technology, was unnecessary.
Costly protection could instead make some
allocations unavailable. We will compare a
protection on all approved bargains, including
unchanged methods, after locating how much
the founders can obtain without it.
