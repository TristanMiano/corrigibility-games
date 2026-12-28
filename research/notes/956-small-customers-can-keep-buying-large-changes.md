# Small customers can keep buying large changes

In [856](856-small-demands-and-the-value-of-the-last-step.md) the demand of every
customer was smaller than half the minimum
spacing of feasible goals. **Every** solution
of (235) then retained the operative weight.
The proof used the linear ordering of
scalar interests. Does it still work with
several kinds of scarce product? An
attractive thought is that if it never
pays to take a last step away from a
frozen goal, a small demand can hardly
pay for switching back and forth. Here
is a counterexample even with six goals
and otherwise the same opportunities.

## Six certified goals

Use the vector version of (235) from
[858](858-endogenous-permanent-division-with-balanced-arrivals.md) with three divisions
on the continuing line. At each write,
one of six inspected programs can be
selected. Put
$$
      v_j=(\cos(j\pi/3),\sin(j\pi/3)),\qquad
      w_j=(v_j,(-1)^j/2),\quad j\in\mathbb Z/6 .
$$
Think of two sets of distribution targets
coupled to alternate stances on one more
enduring issue by a restricted certification
table. A customer values only the first
two, with demand uniform over

$$
                  u_j=\tfrac23(v_{j+1}-v_j,0).                 \tag{490}
$$

All agree on the technology, information
and the real consequences of the goals.
A preference for the third issue has not
been dropped by virtue of any customer's
indifference to it. This issue is active
on **every** production date, including
in the public service evaluated by every
earlier controller. A larger table or a
separate choice for that issue is a
material enlargement. The coupling here
is constructed, as for limited menus in
858, and could motivate paying for an
alternative program.

Use $\delta=19/20$. The visitors have
mean zero and norm $2/3$, strictly less
than half the minimum spacing $\sqrt2$
of the table. Indeed the three distances
to other goals up to symmetry are
$\sqrt2,\sqrt3,\sqrt5$. Let the adjustment
ball include radius two, thus every
order $w_j+u$ is available independently
of the chosen next goal. Use quadratic
cost and ample payment and depot reserves
as in 858. A frozen solution at **every**
goal is strict against any next revision.
With future values $J_f(w)=T(\|w\|^2+
\mathbb E\|u\|^2)/2$, $V_f(w)=Tw$,
the continuation maximizer at $w+u$
is the closest goal, by completing
the square. That is always $w$.
Every agreement still trades the current
allocation, paid at $\|u\|^2$.

## Another solution with strict recurring revisions

From $w_j$ move to $w_{j+1}$ when the
visitor wants $u_j$, to $w_{j-1}$ when it
wants $-u_{j-1}$, and stay at $w_j$
otherwise. Both neighboring requests are
among (490). Write $q=1/3$ for the total
probability of moving. In (235) solve
the service recursion at this choice.
When a move occurs, expected $v$ is
$v_j/2$ and the third component reverses
exactly. Thus

$$
   V(w_j)=(L v_j, H(-1)^j/2),\qquad
   L=\frac1{1-\delta(1-q/2)}=\frac{24}5,\qquad
   H=\frac1{1-\delta(1-2q)}=\frac{60}{41}.                     \tag{491}
$$

The true net private values are constant
across $j$ by the rotations with a flip
of the third issue, which preserve all
inner products, payments and work expenses
on these strategies. Thus the continuation
comparison reduces to maximizing
$(w_j+u)\cdot V(w_i)$ over all $i$.

Moving to either neighbor is better
than staying exactly if

$$
       u\cdot(v_i-v_j,0)>
                 \tfrac12+\frac{H}{2L}=\frac{107}{164}.        \tag{492}
$$

The left side is $2/3$ when the visitor
points exactly toward that neighbor
and at most $1/3$ otherwise. The strict
gap $2/3-107/164=7/492$ is positive.
Any other distinct goal has first-two
distance at least $\sqrt3>2(2/3)$, so
the first-two part strictly loses to
retention, and the third cannot improve.
This proves all the prescribed choices
strictly. Proposals charge the participation
payment of (235) with the actual (491).
For example on either change $s=4/9+
\delta(2/3)L$. The customer has the same
long interest in future allocations as
under the other solution and can decline.
It accepts at its reservation. For the
controller the chosen next goal strictly
beats every alternative current order
with a different future criterion, and
(236) rules out any unilateral gain at
a private review. In particular the
coexistence is not created by mixing at
indifferent **goal choices**.

The agreement rate is one, the revision
rate $1/3$ almost surely, and all six
goals are visited infinitely often on
the active solution. At each date the
conditional probability of moving is
the same $1/3$, and a block of six
successive clockwise moves has positive
probability from every position. These
blocks can be tried repeatedly. In
particular a goal exactly opposite the
founder's is reached infinitely often.
The conditional chance of a step does
not shrink with the number of changes.
In the active solution each opening
goal also strictly prefers the **whole
market** to permanent retention with
ordinary orders. By stationarity and
(235), the gain in $J$ over the frozen
value is

$$
             \delta T q L\left(\tfrac23-\tfrac{107}{164}\right).
                                                                    \tag{493}
$$

Use the continuation at the same goal
as comparator, which contributes $J$
in expectation by centering. On each
move the extra value is exactly (492)'s
margin times $L$.

All the incentive inequalities between
retaining and changing in either solution
are strict. The same matrix argument as
in 858 preserves them under sufficiently
small perturbations of the table, costs
through $\delta$, and the finitely many
demands and probabilities subject to
centering. The third issue need not be
of exactly zero interest to every visitor.
Current orders still need to implement
the continuously changed totals under
such perturbations. This supports strict
retention as well as strict recurrence,
not a general selection claim.
