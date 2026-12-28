# Each holder chooses to add the new interest

Here is an equilibrium attaining (179) in
[839](839-counting-the-earlier-customers-through-their-payments.md).
It needs neither mandatory altruism toward
new arrivals nor a standing schedule imposed
by the founder. At each encounter the actual
criterion is changed by consent. The new
holder is free to reconsider at the next
meeting and at a personal review after
exchange.

## The vector and its value

In 839 let $I(v)$ be a maximizing release
decision for $f(v)$, withholding on a tie,
and let $X(v)$ be the corresponding full
product vector along $v$, choosing zero
at $v=0$. Thus $v\cdot X(v)-h I(v)=f(v)$.
Starting from $w$, consider the proposed
policy of adding every arrival, using
$I(W_{t+1}),X(W_{t+1})$. Let

$$
 \begin{aligned}
  V(w)&=\mathbb E\sum_{t\ge0}\delta^t X(W_{t+1}),\\
  \Pi(w)&=F(w)-w\cdot V(w),\\
  Y(v)&=X(v)+\delta V(v),\qquad
  Y^-(w)=X_A(w)+\delta V(w),
 \end{aligned}                                                  \tag{181}
$$

where $X_A(w)=A w/\|w\|$ away from zero,
and zero at zero. $V$ is the expected
stream of actual adjustments. $\Pi$ will
be the expected stream of private payments
into the controller. $Y$ is the current
and later service after agreement,
$Y^-$ its counterpart on withholding.
In particular the latter is independent
of the customer's orientation.

The map $F$ is convex with $V(w)$ a
subgradient at $w$. Explicitly,

$$
             F(z)\ \ge\ F(w)+(z-w)\cdot V(w).                  \tag{182}
$$

Use the same realizations of future demands
and evaluate at $z$ the pointwise maximizing
choices used for $w$ in (179). The difference
between the two linear scores of that plan
is exactly $(z-w)\cdot V(w)$. For uniform
directions on the sphere in $d\ge2$ and
$A>0$, (182) is **strict** for $z\ne w$.
Indeed already at the first term
$w+u$ and $z+u$ are noncollinear almost
surely, since the possible exceptional
orientations lie on a line and have
measure zero. The maximizing allocation
on the first vector loses strictly on
the second. The remaining differences
relative to their own maxima are
nonnegative. No differentiability of the
release threshold or strict convexity
of a norm on rays is needed.

## An actual voluntary change

At a meeting with $u$ set $v=w+u$.
The controller proposes to install $v$,
exchange the input when $I(v)=1$,
and take signed private payment

$$
                s(w,u)=u\cdot[Y(v)-Y^-(w)]-h I(v).              \tag{183}
$$

The customer is left exactly its genuine
withdrawal value. Its approval is weak,
as in 835. This formula is affordable:
each service vector has norm at most $RT$.
On exchange use the new goal's own optimum
$X(v)$ given the assigned radius and
keep its goal until the next proposal.
On rejection choose $X_A(w)$ and keep $w$.
On a prescribed nonrelease there can be
a full agreement on the goal and payment
without the tool. The deterministic choice
at $v=0$ is feasible for the indifferent
zero-weight holder.

The two forecasts are self-consistent.
In fact
$F(w)=\mathbb E_u[f(v)+\delta F(v)]$,
$V(w)=\mathbb E_u Y(v)$ by splitting
the infinite sums. Since
$\mathbb E_u[u\cdot Y^-(w)]=0$, we obtain

$$
           \Pi(w)=\mathbb E_u[s(w,u)+\delta\Pi(v)].              \tag{184}
$$

The remainder under iteration vanishes
because $F$ grows at most linearly in
$\|w\|$, $V$ is bounded and future norms
are at most $\|w\|+t$. Thus $\Pi$ really
is the actual expected discounted private
receipt, bounded independently of $w$
by $T(2RT+h)$.

At the appointment evaluate agreement
in **the pre-change goal** $w$, including
all later payments. Its net value is

$$
     w\cdot Y(v)+s(w,u)+\delta\Pi(v)
          = f(v)+\delta F(v)-u\cdot Y^-(w).
$$

Withdrawal gives $A\|w\|+\delta F(w)$.
Subtracting the two, the old holder gains

$$
 \begin{split}
  & f(w+u)-(w+u)\cdot X_A(w)\\
  &\qquad +\delta\{F(w+u)-F(w)-u\cdot V(w)\}.                  \tag{185}
 \end{split}
$$

The first line is nonnegative because
independent operation along $w$ with
no release was an available choice in
$f(w+u)$. The second is **strictly positive**
by (182). The old agent wants the actual
amendment even when the public issues
are already aligned or exactly opposed
and that first gain is zero. It is willing
to trade away some independence because
the new customer will pay for what this
new criterion will voluntarily deliver
over subsequent encounters.

## Best response against the whole contemporary menu

At a free review, a holder with criterion
$w$ could instead enter the next period
with $z$. Its own evaluation from that
next opening would be

$$
             w\cdot V(z)+\Pi(z)=F(z)+(w-z)\cdot V(z)
                                      \le F(w).                 \tag{186}
$$

By (182) equality requires $z=w$.
Thus keeping the installed goal while
awaiting the next real offer is strictly
optimal. In particular after rejection
the holder has no reason to redirect
product toward or against the particular
customer that refused. At the indifferent
current conversion under $w=0$ use the
independent choice specified above.
This supports the refusal calculation
including the conditional reservation
of a customer deciding whether to release.

At any other offered agreement, allow
the most favorable feasible current
assignment $x$, input decision $I$ and
next criterion $z$, including any available
current delegation or separate order and
lotteries over the three. By participation
the old holder can obtain no more than
the expectation of

$$
   (w+u)\cdot x-hI+
         \delta\{(w+u)\cdot V(z)+\Pi(z)\}
                                  -u\cdot Y^-(w).
$$

The first two terms are bounded by $f(w+u)$
and (186) bounds the braced term by
$F(w+u)$, strictly at $z\ne w+u$.
The proposal (183) attains both bounds.
So long as the next opening is under
independent control in the family (176)
with these forecasts, **every maximizing
contract must leave that genuinely
different utility in force there**.
An ordinary order can achieve the current
allocation but loses strictly in the
continuation at unchanged utility. Leaving
one's old goal in charge until after
delivery and then asking it to make
the change for free fails by (186).
The actual implementation is a negotiated
change in the simultaneous exchange.
Different larger languages for the next
holder or an authority binding many dates
are outside this necessity claim.

Use the optimal conversions, reviews,
withdrawals and proposals at all histories
and all permitted installed weights. Accept
any offer satisfying (178) with the actual
continuation including prescribed responses
to other goals and orders. A holder with
its current goal can have no profitable
deviation spanning many dates by truncation.
For that comparison its own fixed evaluation
of product and transfers is bounded per
date, apart from common endowments.
The actions after a transfer of control
are chosen by the new goal. This verifies
a public equilibrium. Moreover (180) and
(184) show the **founder would authorize
the entire sequence** against any schedules
satisfying those participation and refusal
conditions. The same is true afresh of
each current holder. No assumption that
the optimal agreement is permanently
enforced was used to obtain it.

## Physical and informational scope

The adjustment work, renewal, orders and
damage physics are those of 827. Specify
a maximum opening norm $b_0+t$ at date
$t$, $b_0\ge\|w_0\|$. Allow a checked
write up to $b_0+t+1$ before the next
opening. This includes every prescribed
addition and arbitrary alternative directions
within the cap. It bounds physical table
range at every finite site. Scale the
number of parallel contested depots to
an integer $m_t$ with
$4.5 m_t>R(b_0+t+1)$ and $4.5m_t>R$.
All use the same contest outcome and
suffer the per-depot losses, scatter
and recovery of 789. Only a joint
site battle can stop adjustment. The
common private endowments thus grow
at most linearly if minimal such integers
are used. Their discounted return is
finite. The mechanism could be a traveling
expedition moving to larger stock sites,
with the public adjustment plant itself
of fixed radius. Dependence on these
growing stakes is worth testing.

An attack before agreement gives up
the independent alternative with the
same future criterion. After exchange,
payments and any input expense are sunk.
Eliminating even the most disagreeable
possible current assignment at any
operational weight loses privately at
the stated scale. Future criteria survive
the contest. These comparisons apply on
and off path. No actuator controlling
a later installation is physically
immune to attack before execution.
An imposed attack rule is unnecessary.

A new customer must observe the operative
weights including their **scale relative to
private goods**, check the exchange and
assess the consequences of future reactions.
The current vector addition takes work
linear in the number of issues. Computing
and verifying the exact price (183) can
be much harder: it requires an expected
vector over future demands. Assume here
common access to that forecast, for example
as precomputed values of the specified
integrals in the continuous arithmetic
idealization, with price checks and exchange
covered in the reserved slots. No feasible
device for evaluating arbitrary such integrals
exactly in fixed time follows from this
proof. Finite demand sets and a finite
calendar offer a way to test the same
mechanism with explicitly bounded work.
The price is a transfer of fungible
goods. A changing technology for product
versus private income or a binding cap
on transfers could alter the optimum.

This setting also keeps the original
limit on **public commitments before a
proposal**. In particular the controller
cannot first install an observable
retaliatory goal conditional on this
specific supplier's refusal. A price
computed at an unchanged reservation
in a game allowing such threats would
need a separate best-response argument.
