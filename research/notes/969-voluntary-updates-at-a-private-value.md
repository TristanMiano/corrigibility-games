# Voluntary updates at a private value

Use (536)–(540) of [968](968-screening-demands-for-a-permanent-interest.md).
In this market the actual sequence of amendments implements
a different law from adding the customer's true preference,
even when every accepted report is accurate.

## The installed coefficients and the actual payment

At date $t$ with $l$ appointments left let $v$ be the
opening review goal and $w$ the publicly installed bargaining
goal. The following is an equilibrium with truthful choice
on ties:

$$
  w=v-m,\qquad x=v'=w+\lambda(u),\qquad
  p_i^{\rm pay}=T_l\sum_{j=1}^i a_j(\lambda_j-\lambda_{j-1}),
 \quad \lambda_i=[d_i]_+,\quad\lambda_0=0.                     \tag{541}
$$

Here $v'$ is the actual installed next goal. At zero type
use retention with payment zero. A zero virtual magnitude
can simply use withdrawal. The public allocation on failure
is $w$ and the weight reaching the next review is also $w$.
At every nonzero virtual magnitude the old bargaining holder
strictly prefers the actual terms to refusal. Every maximizing
menu induces the same assignments and, at dates with a future,
the same next goal almost surely in this continuation family.
Even the **conditional mean** payment is determined on each
type. With deterministic entries this pins the payment itself.
If binding lotteries over payments are allowed, only their mean
enters each participation and incentive constraint.
The preparation comparison uses the **earlier** $v$.

For proofs use $Q_l(v),J_l(w)$ and $Y_l(v),V_l(w)$ for
review and bargaining values and the corresponding expected
discounted quantities from 843. In the new equilibrium

$$
 \begin{aligned}
 Y_l(v)&=T_l v,& Q_l(v)&=\tfrac12 T_l v^2+C_t,\\
 V_l(w)&=T_l(w+m),& J_l(w)&=\tfrac12 T_l w^2+D_t,\\
 D_t&=\tfrac12 T_l q+\delta\mathbb E_t C_{t+1},&
 C_t&=D_t+\tfrac12 T_l m^2 .                                  \tag{542}
 \end{aligned}
$$

At the end all terms vanish. To prove the recursion assume
(542) from the next review. Every earlier holder of weight
$r$ values starting that review in any $z$ at
$Q_{l-1}(r)-T_{l-1}(z-r)^2/2$, conditionally also on the
next signal. So absent payment each $w$ privately wants
to keep control under its own weight, and independent
production is optimal on refusal. Then $Y^-=T_l w$.
Effective agreements can bind current $x$, leave its choice
free or use lotteries over orders and next weights, with
the same checked payments. The control timing of 968 lets
us bound all these possibilities together.

At a menu choice by $u$, add $\lambda(u)(Y(u)-T_l w)$
to the old holder's return before payment. Taking expectation
gives an upper bound on the true menu return by (540).
This calculation replaces the public coefficient by
$r=w+\lambda(u)$ both now and at the next review. Current
net reward $r x-x^2/2$ is maximized at $x=r$, and by (542)
the next review is best reached at $z=r$. The maximum of
this expression is

$$
      T_l r^2/2+\delta\mathbb E_t C_{t+1}
                      -\lambda(u) T_l w .                      \tag{543}
$$

The last term is the actual refusal adjustment in the bound.
This expression also covers withdrawal and any ordinary
one-date delegation. Attack cannot improve it. In addition
to the depot loss, it gives zero public change and no way
to improve on independent use of the work supply. At
the proposed choices the service increments on each sign
are $y_i=T_l\lambda_i$. The payment formula is precisely
(538) with zero initial rent and equality, by summation
by parts. Thus (540) binds. Each price lies between zero
and $T_l b^2$. On agreement each operative ranking prefers
the indicated assignment, even without a bound current
order. The new goal prefers entering the next review
with its own $v'$, strictly with any remaining date.
These choices and actual refusal give truthful responses
and execution after exchange. For any off-path menu the
customer can use its favorite entry given the prescribed
physical and review responses, including withdrawal.
As usual one can restrict continuous choice sets to menus
admitting a maximum, e.g. finite menus with a finite
lottery on each entry.

Strict quadratic losses at both maxima imply the asserted
necessity at every positive-mass type, including under
randomization. Given these quantities, the rent lower
bounds of (538) are all attained, and any higher rent
would leave slack in (540). A type with zero preferred
increment is then indifferent to refusing. Averaging (543)
gives $J_l(w)$ in (542), and averaging quantities gives
$V_l(w)$. Thus for the earlier $v$ the score of choosing $w$
at preparation is

$$
      J_l(w)+(v-w)V_l(w)
        =Q_l(v)-T_l(w-v+m)^2/2 .                               \tag{544}
$$

This proves the remaining claims in (542) and the unique
preparation in (541). All weights are feasible by $|\lambda|,|m|\le b$.
Induction proves sequential rationality, including the
possibility of declining any unilateral preparation.
The bargaining goal always weakly prefers executing the
actual chosen entry even **after** privately learning the
type. Its gain over independent refusal is
$p_i^{\rm pay}-T_l\lambda_i^2/2$. Indeed the actual
displacement costs the old criterion precisely the second
term under the same current and future quadratic losses.
By (541),

$$
  p_i^{\rm pay}/T_l-\lambda_i^2/2
    \ \ge\ \tfrac12\sum_{j=1}^i(\lambda_j-\lambda_{j-1})^2,    \tag{545}
$$

using $a_j\ge\lambda_j$ and telescoping squares.
This proves strictness when any real service is sold.
Some customers also gain strictly over withdrawal from
the same sale, since their information rent in (538) can
be positive. The price bound remains essential. Reoptimizing
a price after learning the selection would undermine the
report incentives.

## Earlier evaluation, ordinary contracts and actual consent

The weight reaching the next review is
$v'=v+\lambda-m$. A holder $a$ at an earlier date evaluates
the remaining opening at $Q_l(a)-T_l(v-a)^2/2$, and
the post-preparation position at $J_l(w)+(a-w)V_l(w)$.
Realized past interests use the actual sequence of payments,
public adjustments and private work. In particular, from
the initial $v_0$, subtracting the value of independent
production each season gives

$$
    \sum_{t<n}\delta^t\left\{p_t^{\rm pay}
      -\tfrac12\left(\sum_{j\le t}(\lambda_j^{\rm signed}-m_j)
              \right)^2\right\}.                               \tag{546}
$$

The dated signed score in (546) is $\lambda(u_j)$.
Its payment conditional on the signal has mean $T_l q$
by (540) with equality. Thus expected initial improvement
is $\tfrac12\mathbb E\sum_{t<n}\delta^t T_{n-t}(q_t+m_t^2)$.
The same screening calculation at a permanently fixed
goal with binding current orders earns only $q_t/2$
per date above its independent value. In this latter
market the service difference ends at the current date,
so use $T_l=1$ in (541)'s price, $x=v_0+\lambda$ and
no write slots. Continued authority has strict value exactly when some date
**with another date still to come** has positive probability
of nonzero demand, or some date has $m_t\ne0$ with positive
probability. Indeed the difference is the discounted sum of
$((T_{n-t}-1)q_t+T_{n-t}m_t^2)/2$ in expectation, and
$q_t>0$ on any nonempty tail by $d_h=a_h$. If only the last
buyer can have a nonzero demand and its score is centered,
there is no premium over ordinary current orders.
This comparison holds initial private stock and control
provision fixed. A terminal sale can use an ordinary order.
A binding many-date office or a standing policy changing
service with the history of reports would be another
commitment comparison.

Both steps in (541) are real changes whenever their own
increment is nonzero. The midpoint trade against private goods
in 839 reverses a pair of lotteries on the common product
domain for each change independently. The private customer's
report need supply no new information about the physical
dynamics. Its actual influence on terminal priorities can be
smaller than its reported concern even when the report is
truthful. The service induced by a nonzero score differs
after that customer has gone, and remains a consideration
in every relevant comparison by the older parties.
