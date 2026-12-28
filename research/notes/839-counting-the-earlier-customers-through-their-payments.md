# Counting the earlier customers through their payments

The tightening limits in
[836](836-a-portfolio-of-future-revision-limits.md)
store the date and use the angle between
two **current** directions. They constrain
later holders. What if the parties can
instead change how intensely those holders
care about the allocation itself relative
to private consumption, and can carry
forward information about every earlier
encounter? First compute the maximum
attainable by any plan with an important
restriction on refusal. This will tell us
what goals to try to install.

## Public interests have intensities

Use the continuing adjustment plant of
827 and the independent payments of 835.
At an opening write $w\in\mathbb R^d$ for
the incumbent's vector. Its remaining
terminal utility is

$$
             \mathbb E\sum_{t\ge0}\delta^t
                           (w\cdot x_t+d_t).                    \tag{176}
$$

We start the time index afresh at the
opening being evaluated. As before $x_t$
is the change from equal public allocation.
Physical private product $d_t$ includes
transfers at par. Every prospective
installation is evaluated with the **old**
$w$ in (176) on the resulting history.
Each new customer at date $t$ values all
public allocations from then on with a
vector $u_t$, gives unit weight to its own
private product, and has one interaction.
New directions are initially independent
and uniform on the sphere, $d\ge2$.
Zero mean is more important than uniformity
for the first bound.

The controller can now install $w$ of
variable norm. This is a real extension
of the earlier utility family. On a
division with two physical products give
weights $(b_i+w_i)/2,(b_i-w_i)/2$ where
$b_i\ge|w_i|$ is fixed for that objective.
With the same background distribution
these give nonnegative preferences and
(176) up to constants. Any two distinct
vectors reverse rankings on the common
domain, **including** two positive multiples
of one direction. Choose a sufficiently
small difference $v$ in public adjustments
pointing along $w-w'$, and a difference
in private goods
$-\langle(w+w')/2,v\rangle$. These are
feasible around interior allocations.
The two evaluations give equal and opposite
nonzero differences. A common positive
rescaling of the entire utility cannot
do this. When comparing earlier public
orientations alone we will normalize the
nonzero vectors separately.

At a date, with $I_t=0,1$ indicating tool
release, the radius is $A+\Delta I_t$,
where $\Delta=R-A$. The input costs its
customer $h I_t$. With the independent
payment channel the customer can also
purchase service alone. Write $s_t$ for
the signed private payment **to** the
controller from that customer. Give each
enough product for sums through $2RT+h$
in either direction. As in 835 the
controller also gets fixed private stocks
and its peaceful depot share. These do
not depend on the agreement. Private
product left in the controller's store
in subsequent seasons is valued equally
by earlier and later holders. The visitor
has no share of those later transfers.

## The outside option must not depend on what the customer wants

Let $X_t^-$ denote the expected vector
of public product from this opening on,
discounted to date $t$, **if that customer
declines**. It can depend on all history
before the meeting, including past transfers,
preferences and shocks. Assume that this
refusal continuation cannot be changed
in response to the customer's direction,
or more generally that

$$
                       \mathbb E[u_t\cdot X_t^-]=0               \tag{177}
$$

conditional on the earlier history. A
sufficient condition is a centered fresh
draw and an independent refusal plan.
This does not require the customer to
get zero on refusal. On many histories
it will get a service it strongly wants.
The restriction is appropriate when the
current holder can simply operate without
the customer and has no reason, or means
of commitment, to retaliate against the
specific orientation that declined its
terms. We will verify that interest rather
than infer it from mere access to withdrawal.
An enforceable threat after observing
$u_t$ can invalidate this argument.

Whatever the contract form, expected
participation requires, conditional on
the information at assent including the
customer's own direction,

$$
 \mathbb E[s_t+hI_t]\ \le\
   \mathbb E\left[u_t\cdot\sum_{j\ge t}\delta^{j-t}x_j\right]
                           -u_t\cdot X_t^- .                   \tag{178}
$$

Use the actual continuation including
future changes. For rejection $s_t=I_t=0$
and its public service equals the reservation
in expectation. This covers binding lotteries
over tool use even when no resource expense
needs to be covered separately on each arm.
Take **all** payments out of actual resources,
no third-party source of rebates to the
controller, no payment contingent on refusal
and no transferable future liability other
than the specified continuing service.
The commitment comparison below includes
arbitrary schedules subject to these
conditions. In particular introducing more
memory or installing contingent utilities
does not itself relax (178).

## A plan bound for every incumbent

Let $W_0=w$, $W_{t+1}=W_t+u_t$, and put

$$
  f(v)=\max_{I\in\{0,1\},\,\|x\|\le A+\Delta I}
                 \{v\cdot x-hI\}
       =A\|v\|+[\Delta\|v\|-h]_+ .
$$

Then the maximum possible value in (176),
above constant private endowments, is at most

$$
             F(w)=\mathbb E\sum_{t\ge0}\delta^t f(W_{t+1}).
                                                                  \tag{179}
$$

To see this, add (178) with discount
weights to the initial public evaluation.
The outside terms vanish by (177).
Exchange the order of the two sums:
each $x_t$ now carries exactly the prior
weight $w$ and all the terms $u_i$
for $i\le t$. In formulas,

$$
 \mathbb E\sum_{t\ge0}\delta^t(w\cdot x_t+s_t)
       \ \le\ \mathbb E\sum_{t\ge0}\delta^t
                     (W_{t+1}\cdot x_t-hI_t)
       \ \le\ F(w).                                             \tag{180}
$$

The exchange is legitimate since $\|u_i\|=1$,
$\|x_t\|\le R$ and
$\sum_t(t+1)\delta^t<\infty$.
The bound counts a visitor even on a
refusal: adding its actual expected service
minus its reservation there contributes
zero to the first comparison, just as
required. No person inherits an obligation
just by definition of $W$. For now those
vectors appear only because customers pay
for what happens long after they have lost
control of their tools.

Equality requires maximizing the joint
expression on the right **at every date**
almost surely and leaving no unpaid
participation slack in expectation.
Thus except for ties, even an agent with
full future authority must use direction
$W_{t+1}/\|W_{t+1}\|$, release iff
$\Delta\|W_{t+1}\|>h$, and distribute
the actual adjustment along that direction
at full radius. These requirements on
production do not yet say how to get
consent, or whether any agent would
voluntarily install a new preference.
