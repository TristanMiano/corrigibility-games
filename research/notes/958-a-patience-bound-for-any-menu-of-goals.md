# A patience bound for any menu of goals

The factor of one half in the scalar
retention result of [856](856-small-demands-and-the-value-of-the-last-step.md)
can be violated by an arbitrarily large
factor in [957](957-no-positive-relative-demand-floor-in-four-issues.md). Can we
still find a threshold valid for every
number and configuration of goals?
Yes, provided we keep track of patience.

## Every stationary solution, including transient choices

Use the vector version of (235). Let
the minimum distance between distinct
weights in the finite menu be $h>0$,
let the demand norm be bounded by $B$,
write $m_2=\mathbb E\|u\|^2$ and put
$R=\sqrt{\delta T m_2}$. If

$$
                          h>2(B+R),                             \tag{498}
$$

then every solution retains every goal.
Ordinary orders and payments still operate.
The result applies to ties, lotteries over
choices, and changes proposed even at a
state that would never be revisited.
This is a statement within the stationary
forecast class of 856.

To prove it, first bound the entire
schedule from any starting valuation $v$,
whether $v$ is in the menu or not.
The customer participation bound (180)
with quadratic work gives

$$
        J(z)+(v-z)\cdot V(z)
          \ \le\ \tfrac12(T\|v\|^2+T^2 m_2)
                                 \qquad(z\in G).               \tag{499}
$$

Indeed the same schedule from $z$
has the same actual product and private
flows when evaluated under $v$. At
date $t$ maximize on $v+\sum_{j\le t}u_j$
even ignoring the physical output bound.
Take expectations of squared norms using
independent centered demands. The
withdrawal terms vanish in expectation
because the continuation on refusal
does not depend on the current demand.
Thus (499) needs neither a feasible
unbounded weight nor realization of
unbounded output at the site.

Define $y_z=V(z)/T-z$ and
$g_z=J(z)/T-(\|z\|^2+m_2)/2$.
By (235), $g_z\ge0$ since $z$ itself
is an available continuation and
$\mathbb E u=0$. Taking $v=z+y_z$
in (499) gives

$$
               2g_z+\|y_z\|^2\le R^2 .                         \tag{500}
$$

For any desired $v$ subtract the
right side of (499) from the continuation
score and divide by $T$. The result is
$$
   -\tfrac12\|v-z-y_z\|^2
             +g_z+\tfrac12\|y_z\|^2-\tfrac12 R^2 .
$$
At $v=w+u$ and $z=w$ the score after
this subtraction is at least
$-\tfrac12(\|u\|+R)^2$, using $g_w\ge0$
and $\|y_w\|\le R$. At a distinct
candidate $z$ it is at most
$-\tfrac12(h-\|u\|-R)_+^2$ by (500)
and the triangle inequality. Under
(498) this loses strictly. This proves
retention and indeed rules out any
individual jump farther than
$2(\|u\|+R)$ at the current draw.
The support size of **other** demands
enters through their second moment.
Making strong future buyers rare can
reduce the largest credible present
jump, even when the present buyer's
own demand is unchanged.

## A stronger necessary condition for continual change

Suppose a closed communicating class of
the stationary chain contains at least
two states. Take its invariant probability.
Write $w$ for a random weight from it
and $z$ for its actual successor. The
probability $p$ that they differ is
positive. Under the same assumptions as
before, necessarily

$$
           \frac{B}{h}\ \ge\
             \frac1{1+\sqrt{(1+\delta)/(1-\delta)}}.           \tag{501}
$$

Hence below (501) the chain eventually
stops almost surely, at every start.
Indeed a finite stationary chain outside
the union of closed classes has a positive
probability of entering one within a bounded
number of steps, uniformly over the
finitely many starting states. Iterate
to obtain almost sure entry. This still
permits different absorbing locations if
(498) fails.

For proof let $d(w)=V(w)-\mathbb E[V(z)\mid w]$
and put
$A^2=\mathbb E\|V(z)-V(w)\|^2$,
$C^2=\mathbb E\|d(w)\|^2$.
By (236) applied in both directions
$A>0$. The maximizing condition at $w+u$
uses retaining $w$ as a comparator, so

$$
      J(w)-J(z)-(w-z)\cdot V(z)
                          \le u\cdot(V(z)-V(w)).
$$

Average. By invariance the left mean
is $\mathbb E[w\cdot d(w)]$. By (235)
$w=(1-\delta)V(w)+\delta d(w)$, while
$\mathbb E[V(w)\cdot d(w)]=A^2/2$,
again by invariance. The right mean is
at most $B\sqrt p A$ by Cauchy–Schwarz
on changed steps. Also by applying the
triangle inequality for root mean square
norm to the change of $w$ in this very
representation,

$$
       \frac{1-\delta}{2}A^2+\delta C^2
              \le B\sqrt p A,\qquad
       h\sqrt p\le(1-\delta)A+2\delta C .                      \tag{502}
$$

Together these imply, for $x=C/A$,

$$
    \frac{B}{h}\ge
       \frac{(1-\delta)/2+\delta x^2}
            {1-\delta+2\delta x}.
$$

This expression is minimized at the
positive root of
$\delta x^2+(1-\delta)x=(1-\delta)/2$.
Its value there equals the root itself,
namely (501). This calculation concerns
the field of actual public service and
the transitions induced by the offers.
It requires no reversibility of the chain.

Both (498) with $m_2\le B^2$ and (501)
locate necessary relative strengths of
order $1/\sqrt T$ for large $T$.
They do not coincide exactly and they
do not improve the scalar conclusion
of 856. The next construction tests
whether that order can be improved
**uniformly** over issue and menu counts.
