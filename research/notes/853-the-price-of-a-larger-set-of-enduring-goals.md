# The price of a larger set of enduring goals

Finite capacity in [852](852-bounded-intensities-reflection-and-ordinary-orders.md)
offers a way to price the ability to
accumulate stronger priorities, with
all holders using the same equipment.
A larger register also increases the
potential for later displacement. What
does the current holder want after
accounting for that possibility?

## Solving the two boundary problems

Write $J_M,V_M$ for (218)–(220),
and use the unrestricted values from
(190) in the infinite limit,

$$
  V_\infty(w)=T w,\qquad
  J_\infty(w)=\tfrac12(T w^2+T^2).
$$

As a value bound $J_\infty$ need not
be available with a particular fixed
$N$. It bounds every finite register
by (180) with quadratic productive
expense, or by the computation below.
Set $a>0$ by $\cosh a=1/\delta$,
$b=M+1/2$. Then for $|w|\le M$,

$$
 \begin{aligned}
  d_M(w)&=V_\infty(w)-V_M(w)
     =\frac{T\sinh(aw)}{2\sinh(a/2)\cosh(ab)},\\
  L_M(w)&=J_\infty(w)-J_M(w)
     =\frac{\delta T^2}2
         \frac{\cosh(a/2)\cosh(aw)}{\cosh(ab)}.                 \tag{223}
 \end{aligned}
$$

Indeed both differences satisfy
$2\cosh(a) f(w)=f(w+1)+f(w-1)$
in the interior. By symmetry $d_M$
is odd and $L_M$ even. Thus the
solutions are multiples of $\sinh(aw)$
and $\cosh(aw)$ respectively by the
two characteristic roots $e^{\pm a}$.
For $M\ge1$ introduce a fictitious
point at $M+1$ continuing this equation.
The recursion for $V_M$ requires the
extended service there to equal $V_M(M)$,
hence $d_M(M+1)-d_M(M)=T$.
This gives the first line. For $J_M$
the required fictitious value by (220)
is $J_M(M)+V_M(M)$ because the new
interest goes beyond the permitted
weight by one. Thus

$$
     L_M(M+1)-L_M(M)
           =T(M+1/2)-V_M(M)=T/2+d_M(M).
$$

Substitution gives
$T/2+d_M(M)=(T/2)\coth(a/2)\tanh(ab)$.
Divide by $2\sinh(a/2)\sinh(ab)$,
the corresponding difference of coshes,
and use $2\sinh^2(a/2)=1/(\delta T)$
to obtain (223). For $M=0,w=0$
take the current-order-only route.
Then $V_0=0$ and $J_0=T/2$, as also
given by (223).

## Voluntary authority with a finite work budget

Suppose a holder of $w$ at departure
can choose once among a fixed utility,
a register of any integer range
$M\ge|w|$ through $B\le N-1$,
and any already available alternatives
of 848 that fit this physical budget.
To isolate the range choice take only
current delegation and the registers
for now. The frozen device can still
process all current orders and payments
with the same checked channel.
The frozen value $J_f(w)=T(w^2+1)/2$
uses the same payment calculation as
842. The gain from range $M$ before its
hardware charge is

$$
      J_M(w)-J_f(w)
        =\frac{\delta T^2}2
           \left[1-\frac{\cosh(a/2)\cosh(aw)}
                          {\cosh(a(M+1/2))}\right].              \tag{224}
$$

For every $M\ge1$ this is **strictly**
positive even at $|w|=M$. Use monotonicity
of cosh on nonnegative arguments and
the strictly positive product of sinhes
in the addition formula at $M>0$.
Every expansion $M\to M'>M$ improves
the chooser's prior value by
$L_M(w)-L_{M'}(w)>0$, largest in absolute
terms near the prior range boundary.
The gain comes from the stronger
continuing service that can be sold.
For $w>0$ expected overall public
adjustment along the original interest
also rises with capacity by (223),
though it stays below $Tw$ for finite
$M$. At $w<0$ the signs reverse. For
fixed $w$ the loss falls exponentially
in the range at fixed discount.

A device can use one verified setting
per unit of absolute weight, requiring
two additional signed contacts for
each extra unit of range, as well as
the payment table in 852. If the fixed
supply and private budget cover a
selected charge $c(M)$, the holder
chooses a register over freezing
strictly when some (224) exceeds the
**premium** over frozen equipment,
and picks the highest net surplus
among those choices. All date-specific
costs apart from that price are included
in the common control and production
budget. Missed appointments, different
payments when less precise apparatus
is installed or freely changeable
future ranges require new calculations.
When the entire adjustment resource
and ability to fight are growing as
well one must also keep (217) feasible
and the combat comparison favorable.

Even with a linear premium $\gamma M$
for $w=0$, it can pay to expand a lot
or stop altogether while a small
trial expansion loses. For example
at $\delta=9/10$, $T=10$, the equation
$\cosh((j+1/2)a)/\cosh(a/2)$ starts
at $1$, then $2/\delta-1=11/9$, then
$(2/\delta)(11/9)-1=139/81$ by the
same recurrence. Hence $M=1$ yields
$90/11$, and $M=2$ yields $2610/139$.
At $\gamma=9$ the first is below
price and the second above $18$.
This exact instance can use $B=2$,
$N\ge3$ and the finite reserves of
852 with the additional equipment
stock. Because the comparisons are
strict they persist for sufficiently
small parameter and price perturbations
with enough resolution. The agent
can rationally buy freedom for many
later changes when paying even for
one step of durable flexibility looks
unattractive.

An estimate of the resource scale
comes from (223). With $w$ fixed and
$\delta\uparrow1$, $a\sim\sqrt{2/T}$
by the power series of cosh. To secure
a fraction $\xi\in(0,1)$ of the gain
of unrestricted powers over the frozen
orders, the least admissible range is

$$
 \max\!\left(|w|,\
  \left\lceil\frac1a\operatorname{arcosh}
      \left(\frac{\cosh(a/2)\cosh(aw)}{1-\xi}\right)-\frac12
                                                  \right\rceil\right).
                                                                    \tag{225}
$$

It grows as
$\sqrt{T/2}\operatorname{arcosh}(1/(1-\xi))$.
This benchmark scales $N$ and private
stocks with the compared capacity and
discount. Holding $N$ fixed first puts
a ceiling on the available fraction
against this growing benchmark. For a
given finite $M$, expansion of (224)
instead gives a gain asymptotic to
$T[M(M+1)-w^2]/2$ for $M\ge1$.
Thus expensive long-horizon claims
and limited persistent storage interact
even in this one-issue market.
