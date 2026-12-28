# A finite number of places to sell change

The support condition in
[876](876-a-price-for-installing-the-new-interest.md) has a
consequence independent of the
market's particular price formula.
For any $w_l>w_j$,

$$
     D(l,j)+D(j,l)=(w_l-w_j)(V_l-V_j)\ge0.                       \tag{306}
$$

In particular the service slopes are
nondecreasing even when the operating
weights can change at many future
meetings. For the adjacent lattice
edge $\{j,j+1\}$ supporting a paid
move in **either** direction, including
at indifference, (305)–(306) give
$V_{j+1}-V_j\ge k/(\delta b)$.
Since $|V_j|\le NT$ for a fixed
maximum absolute assignment $N$, the
number of such edges in the entire
stationary market is at most

$$
                    \left\lfloor\frac{2NT\delta b}{k}
                                                \right\rfloor. \tag{307}
$$

Indeed summing any finite collection
of those differences telescopes to
at most the available range. This
works also as a necessary condition
on any state where a paid switch to
a different, possibly distant, goal
is preferred to the unchanged
continuation and the same order is
available. No distant continuation
gives more joint value than the
neighbor at the actual joint weight.
Its positive fee must be justified
at that same edge even if the
neighbor is not installed. A hidden
reward for reaching a particular
code, a role change shifting reservation
or greater current production under
a new goal would require its own
term in the comparison.

## What can actually happen over time?

With the adjacent selection of 876
the operative weight starting anywhere
is confined to a finite component.
In fact every move is across one
of the finitely many edges in (307).
For a stationary Markov selection
the path eventually reaches a closed
communicating class almost surely.
For completeness, collapse mutually
reachable states of the finite directed
graph of positive transition probabilities.
From any remaining component a finite
path reaches a terminal one. The
minimum probability of following
one such path from each nonterminal
starting state is positive. Taking
blocks of length the maximum path
length gives a geometric upper bound
on nonentry. In a terminal class the
same argument with any chosen target
gives infinitely many visits almost
surely. Thus the actual limit behavior
is eventual retention or continued
visits along a finite set of revisable
edges. Unbounded cumulative drift
of the kind in 874 is impossible
under this **joint** set of assumptions,
regardless of the stock for writing
larger weights. At any state outside
the edge endpoints even the distant
paid move is unaffordable. At an endpoint
a distant tie could change the path,
so the component statement uses
the adjacent selection explicitly.

## A test beyond a particular register

The argument only needs the following
comparison, which also makes sense
for vectors. Write $V(w)$ for expected
service from an opening and $J(w)$
for the holder's own net value.
Assume a later actual controller can
privately preserve its current weight
instead of changing, with future terms
evaluated on the actual goals.
When every holding weight can at
a free review choose any $z$ and
retention is supported, we have
$J(w)\ge J(z)+(w-z)\cdot V(z)$.
At a meeting where any joint change
to $z$ leaves the same present order
available under the old criterion
and costs an additional $k$,

$$
       k\le \delta u\cdot[V(z)-V(w)]
         \le\delta\|u\|\|V(z)-V(w)\|                           \tag{307a}
$$

is necessary for a maximizing sale.
Indeed the customer's additional
willingness to pay for later service
is at most the middle term while the
current controller would prefer the
old continuation without a sale.
This argument uses the controller's
ability to extract the service gain
on a matched ordinary order, or joint
optimization when private transfers
can split it. It need not hold with
different bargaining rents or a
technology that ties today's order
to the new preference. It is worth
testing the vector extension since
many issues can supply many more
directions in which to move even
when changes in service must
remain large.
