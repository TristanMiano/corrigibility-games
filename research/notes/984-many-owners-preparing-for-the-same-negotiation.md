# Many owners preparing for the same negotiation

Is the opposition in 951 a peculiarity of bargaining
in pairs? This extension separates the incentive to
join from the size of the **disagreement** the owners
may wish to create by joining. More owners can make
the latter grow surprisingly quickly.

## The operating choices

Use $m\ge2$ symmetric plants, one per independent
owner, with the public interest of owner $i$ valued
under its actual weight on the sum of all the orders,
and one fresh centered unit customer per appointment.
Use the quadratic work and common private units,
operating language and timing of 944 and 951. Initially
take finitely many dates, $n$ remaining and $T_n,S_n$
as in 842. At the opening, all may suppress the
individual preparatory changes jointly for price $k>0$.
A proposer with the right to negotiate this purchase
offers conditional private compensations against
the outcome of letting everyone prepare. On a tie
in the **aggregate** choose free preparation. When
they do prepare, choices are simultaneous. A public
lottery then gives exactly one authority $i$ the
proposal with probability $\theta_i$, $\sum_i\theta_i=1$.
As with two owners the proposal confers the power
to extract the available gain using binding payments.
The probabilities can represent exogenous precedence
or a chosen procedure before the present negotiation.
They are held fixed here.

The joint route requires all owners' assent. If any
vetoes it the operators depart on independent routes,
from this date selling with their actual prepared
objectives. A joint office instead pools current
work and revenue equally and permits signed balancing
payments and the same choices of current seller goals,
fallback and sale (see [983](983-representation-and-bargaining-power.md)).
On any approved sale use a single binding proposal
by a seller subject to vetoes of all the other
sellers and the visiting buyer. At each set of
veto decisions, let everyone assent when indifferent,
for example by sequential review of one offer.
A veto ends that proposal. Ordinary orders, unbound
execution, later separate appointments, personal
changes, costly protection and destructive attacks
remain. This is a common-stop versus separate-routes
comparison. Partial groups and later competition
to recruit another office need a further test.

Let $p_i$ be the opening preferences, $a_i$ the
bargaining preferences, $P=\sum p_i$ and $w=\sum a_i$.
For any list $z=(z_1,\ldots,z_m)$ define

$$
       Q(z)=\sum_i\|z_i\|^2+(m-2)\|\sum_i z_i\|^2 .
$$

The upper bound after preparation, individual reservation
and combined potential gain over separate operation are

$$
 \begin{aligned}
    H_n(w)&=\tfrac m2(T_n\|w\|^2+S_n),\\
    R_i(a)&=T_n(a_i\cdot w-\|a_i\|^2/2)+S_n/2,\\
    D_n(a)&=H_n(w)-\sum_i R_i(a)= T_n Q(a)/2 .                 \tag{585}
 \end{aligned}
$$

As in (450) each line can contribute half the square
of the effective cumulative target. The reservation
gives each selling owner its own-line optimum and the
value of all other lines under their own separate
sales. Those other lines have expected service
$T_n(w-a_i)$. Each customer can refuse any subset
of independent sales. There is no cross-response
between lines to a refusal in separate operation.

## Strategic preparations

Suppose the upper bound can always be attained on
renewing by choosing suitable future preferences,
with each plant's mean discounted service $T_n w$.
This will be proved for unequal proposal probabilities.
Then renewal gives $R_i+\theta_i D_n$ in expectation
before the draw. Owner $i$, still at $p_i$, adds
$mT_n(p_i-a_i)\cdot w$ when evaluating a prospective
preparation. Define

$$
     h_i=m-\theta_i,\qquad r_i=m-1-(m-2)\theta_i,\qquad
     D=1+\sum_i r_i/h_i .
$$

The simultaneous personal choices solve

$$
 \begin{aligned}
       h_i a_i+r_i w&=m p_i,\\
       w&=\sum_i\gamma_i p_i,\qquad
       \gamma_i=\frac{m}{D h_i}.
 \end{aligned}                                                 \tag{586}
$$

Indeed the own derivatives divided by $T_n$ are
$w$, $\theta_i((m-2)w+a_i)$ and
$m(p_i-a_i-w)$ respectively. Their sum gives the
first line, with Hessian $-(h_i+r_i)I$ strictly
negative. Sum after dividing by $h_i$ to get
the second line. The solution is still unique on
product balls large enough to contain it: dividing
each first-order condition by $r_i>0$ gives precisely
the constrained optimum conditions of minimizing

$$
    \tfrac12\|\sum_i a_i\|^2+
          \sum_i\left\{\frac{h_i}{2r_i}\|a_i\|^2
                              -\frac m{r_i}p_i\cdot a_i\right\}.
$$

This strictly convex function has the stated
interior optimizer. Pairwise best-response contraction
is unnecessary even with many parties.
Finally, the initial joint evaluation under $P$
is $H_n(w)+mT_n(P-w)\cdot w$. The joint loss
from these personal changes is therefore

$$
                H_n(P)-H_n(w)-mT_n(P-w)\cdot w
                      =\tfrac m2 T_n\|P-w\|^2.                 \tag{587}
$$

Consequently if the fee is available it is paid
strictly below this amount and declined at or above
it, using compensations on the difference and the
stated tie rule. These calculations all use the
criterion actually in force at each separate step.
