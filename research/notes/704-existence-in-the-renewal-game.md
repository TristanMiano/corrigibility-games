# Do equilibria exist under the patient-owner test?

We need an existence result for (255)
to have force. Here we prove two. One
uses any finite grid of charge pairs.
The other permits every pair in the
continuous rectangle as well as a
public choice of how to break ties.
We keep **every** renewal decision at
the actual appointments in either game.
Then we show how to run the gap argument
even on arbitrarily fine finite grids with
no new tie instrument.

Take $d=M$ and $q(0)=1$, as in 703's
numerical comparison, with the regular
worker and demand functions of 627–628.
Allow public random selection among tied
continuation targets as soon as an agreement
or a solitary change takes place. On a
genuine sale the client's required share
is secured in every draw. The lottery
over subsequent choices does not bind
any later operating decision. At $t=0$
one has a sale almost surely. This
last condition simplifies treatment of
indifference on a solitary change.

## A finite set of standards

Index any nonempty finite set of
pairs by $i$. Keep both $w_i$ and $l_i$
nonnegative and $c>0$. We use
normalized expected pairs

$$
               A_i=(P_i,N_i),\qquad E_i=(P_i^+,N_i^+)
$$

of product and change count as in 650.
$A_i$ is at a fresh opening. $E_i$
is **after** the opening with standard
$i$ operative. It excludes any preceding
expense or change. A proposal for a
future season can select an $A$ state,
a change before the survey an $E$ state.
Write $r=1-\beta$, $[P,N]_l=P-lN$
and use the supports

$$
     S_i=\max_j[A_j]_{l_i},\qquad H_i=\max_j[E_j]_{l_i}.
$$

To find consistent continuations we
temporarily even allow targeting the
same standard on a counted solitary
change. We must check that no such
fictitious choice is used. Given
candidate pairs, determine the
**unnormalized** current value by

$$
 \begin{aligned}
     D_i&=\max(\beta V_i,\ \beta S_i/r-w_i),\\
     t_i&=w_i+D_i-\beta S_i/r,\\
     V_i&=\max\{H_i/r-w_i-c,\ D_i+a(t_i)\}.                     \tag{256}
 \end{aligned}
$$

This is the decreasing-crossing equation
of (59). For the same reason it has a
unique continuous solution as the
candidate pairs and charge parameters
change. The same closing logic gives
sale rate $q_i=q(t_i)$ and mean seasonal
product $B_i=B(t_i)$. For $t_i>0$ there
is no solitary adjustment on failure.
For $t_i=0$ there is no failure on
the expected operating path.
For each $i$ choose $Y_i$ in the convex
hull of all $A_j$ achieving $S_i$ and
$Z_i$ in the hull of all $E_j$ achieving
$H_i$. Define a correspondence of
**new candidate** pairs

$$
\begin{aligned}
   E_i^{\rm new}&=r(B_i,q_i)
                   +\beta[(1-q_i)A_i+q_iY_i],\\
   A_i^{\rm new}&=p_i[Z_i+r(-c,1)]+(1-p_i)E_i .                \tag{257}
\end{aligned}
$$

Here $p_i$ is the probability of a
preliminary change in (256). It must be
one if the first entry in the maximum
strictly wins, zero if it loses and can
vary from zero to one on a tie. Notice
the **old** $E_i$ on the right of the
second line. This makes the two output
choices independent conditional on the
candidate data.

Use the product of the following boxes
over all pairs:

$$
   A_i\in[-c,M]\times[0,2],\qquad
   E_i\in[-\beta c,M]\times[0,1+\beta].
$$

These bounds are preserved since $B_i$
is nonnegative and at most $M$, and
$q_i\le1$. The possible outputs are
nonempty, compact and convex. For the
second line of (257) at a tie one just
takes the hull with the extra point
$E_i$. The graph is closed by the
continuity of (256) and the fact that
a positive weight on a strictly losing
option cannot appear in a limit of
optimal mixtures. Thus this finite
correspondence has a fixed point.
Here is the elementary fixed-point step
for completeness. Enclose the box in a
simplex, evaluate the correspondence at
each point's coordinatewise projection
back into the box and take its values
in the box. In a triangulation of the
simplex choose one image at each vertex.
If no vertex is fixed, label it by a
barycentric coordinate at which it
strictly exceeds its chosen image. Such
a coordinate exists since the coordinates
sum to one and must be positive at the
vertex. There is a small simplex with
all labels. Indeed, in dimension zero
the count is odd. In dimension $n$ count
incidences of small simplices with
facets labeled exactly $0,\ldots,n-1$.
Interior facets contribute twice, and
on the boundary only the face opposite
vertex $n$ can have these labels, an odd
number there by induction. Each small
simplex with all labels contributes one.
Every other contributes zero or two.
This proves the count.

Use successive barycentric subdivisions
for vanishing mesh. Two barycenters of
nested faces are at most $n/(n+1)$ times
the previous diameter apart by splitting
the larger average into the smaller one
and the remaining vertices. On a convergent
subsequence the vertices of fully labeled
simplices tend to the same point. To ensure
that the coordinate comparisons hold for
a **single** image at the limit, use the
continuous piecewise affine interpolation
of the chosen vertex images on each mesh.
Apply the preceding labeling argument on
arbitrarily fine subdivisions to that
single continuous map first. Its limit
satisfies every coordinate comparison
weakly and hence equality. Thus that
interpolation has a fixed point. Now let
the original meshes shrink. The fixed
points are convex combinations of images
at vertices tending to a common point
along a subsequence. The vertices, images
and weights admit convergent subsequences,
and closed graph and convex values imply
that this point belongs to its image.
It is in the box and so is fixed for
the original correspondence.

## Are these the actual values?

Start with the formal process in (257),
counting the indicated changes. Its
unique pairs of normalized discounted
totals are the fixed-point pairs. Indeed
the second line uses only this opening
and a post-opening value, and after that
one season elapses in the first line.
For fixed policies any difference of
two bounded solutions is at most the
supremum of differences in $E$ at an
opening and at most $\beta$ times that
same supremum after an opening. The
argument also works on a continuum of
states for measurable policies.

Let $d_i,d_i^+$ be the expected discounted
indicator of the first change from each
start, excluding any past changes. They
are in $[0,1]$, with

$$
      d_i=p_i+(1-p_i)d_i^+,\qquad
      d_i^+=q_i+(1-q_i)\beta d_i .
$$

While the currently named client is
already settled, the actual unnormalized
values to the current holder are

$$
      V_i=[A_i]_{l_i}/r-(w_i-l_i)d_i,\qquad
      V_i^+=[E_i]_{l_i}/r-(w_i-l_i)d_i^+.                       \tag{258}
$$

To verify that the first really equals
(256), evaluate the first-change
recursion under the selected actions.
At opening the value is
$p_i(H_i/r-w_i-c)+(1-p_i)V_i^+$.
After opening it is

$$
       B_i+q_i(\beta S_i/r-w_i)
                     +(1-q_i)\beta V_i .
$$

Using (256) this is $D_i+a(t_i)$ since
$B_i=a(t_i)+t_i q_i$ and either
$D_i=\beta V_i$ or $q_i=1$. This
one-season recursion has a unique
bounded solution as before. This proves
(258) and the operative value identities.
Consider a candidate solitary target $j$
with the **same** charges as $i$. This
also covers duplicate public records of
the same pair if available. Its $V,V^+$
equal those of $i$ since (256) depends
only on those charges and their support
values. By (258)

$$
    [E_j]_{l_i}/r-w_i-c\le V_i^+-c,\qquad
    \beta[A_j]_{l_i}/r-w_i\le\beta V_i.
$$

Thus it is never an optimal opening
change and can be ignored in the fallback.
At a zero-threshold refusal use a real
optimal change if strictly preferred,
and otherwise keep. No non-genuine
change is needed or counted. A sale
really installs a different client
interest even with the same two charges.
The maximizing targets used in the
proof can be realized by mixing proposed
assignments only among individually
optimal choices. Each proposal has
the same reservation and rent. The
standard current and successor tests
and the truncation proof of 631 now
apply, including at states off the
equilibrium path.

This extends the finite-memory reasoning
of [029](029-evaluator-memory-and-reinitialization.md)
to continuous job sizes, effort and
share offers in this particular game,
using the actual offer and investment
responses. We have not used a result for
finite actions as if it applied directly
to continuous choices.
