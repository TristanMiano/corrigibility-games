# Do parents need to expect stationary prices?

In [693](693-when-every-parent-pays-to-set-an-open-goal.md)
a parent's payment depends on its child's
career. The child will care about its own
placements too. What if each generation
correctly anticipates the next, but no
one has prescribed stationary prices?
We give both a uniqueness test and a way
for it to fail.

Use the same ordinary default and selective
fitting. Each parent can direct every
placement on the same terms regardless
of its own initial charges. Write $m_i$
for the floor during cohort $i$ and $C_i$
for **its members'** optimal expected value
per placement net of any payment. Use (228)
with the floor of their **children**:

$$
             C_i=\phi(m_{i+1}),\qquad
             \phi(m)=C_o+[K(m)-k]_+ .                          \tag{231}
$$

The fraction $z_{i+1}$ of those children
given the new standard is one for
$K(m_{i+1})>k$, zero for $K(m_{i+1})<k$,
and any fraction at equality. Every cohort
$i\ge1$ has prices

$$
                     m_i=F(C_i,z_i,m_i).                       \tag{232}
$$

Cohort zero can begin separately endowed.
Its placement choices depend only on the
price and career opportunities of cohort
one. Its own prices must still be consistent
with its actual starting composition.

## One possible value even with changing prices

Let $h(C)$ solve $m=F(C,1,m)$, using the
hypothetical fully directed outcome of
693. It is increasing and Lipschitz,
with constant

$$
           D=(1-\beta)(1-\chi)\omega/(1-.60\omega)
                       =.0272/.76 .
$$

Indeed $F$ is nonincreasing in $m$
and its derivative in $C$ at fixed
supplies is bounded by $D$. At any
given $C_i$, the consistency condition
has some solution. The argument for
693 compares prices at $z=0,1$ and
uses indifference between them. And

$$
               C_{i-1}=\phi(h(C_i))=:R(C_i).                  \tag{233}
$$

For if $K(h(C_i))>k$, lowering $z_i$
would weakly lower $m_i$, keeping strict
demand, so $z_i=1$. Otherwise full
installation cannot yield a strict gain,
and at every other possible solution
the net value must also be $C_o$.

For $\ell\ge L(.40)$ the map $R$ is
constant. Otherwise on the declining
part of $\phi$ the absolute slope is
bounded by $6.4\gamma$. Indeed by (65)
subtracting $\ell q$ weakens the negative
slope of $B$. On $[.40,.42]$ the latter
has minimum derivative at $.40+$ since

$$
       B''=1.72q'+(.14+.86m)q''>0
$$

using $q'\ge-14.23$ and
$q''=2.16(1-m)/.0196$. The initial right
derivative exceeds $-6.4$.
Thus if $6.4\gamma D<1$, in particular
for $\gamma\le4$, the only consistent
values are stationary. For compare any
two bounded infinite paths at any index
and apply (233) for $n$ more generations.
The difference is at most the bounded
range of values times $(6.4\gamma D)^n$.
A stationary solution exists by 693.
This conclusion does not assume that
a finite simulation has converged. It
also allows a quantitative error from
using an arbitrary feasible boundary
value $n$ generations out. Unless the
flat price tie in 693 holds, $m_i,z_i$
for all $i\ge1$ are then pinned down
as well. Initial participation in paid
direction can already yield those
outcomes for the first generation of
children. Endowing cohort zero entirely
with ordinary operators is one possible
consistent start.

## A two-generation cycle

Take instead

$$
      \theta=16,\quad\gamma=600,\quad\ell=0,\qquad
      k=600[B(.402)-a(d)].                                    \tag{234}
$$

These large stakes require actual
additional resources. For example
endow every parent with $910$ reserved
units covering six custom fittings and
the corresponding batch preparation
and signaling work. Reserve the same
retirement window for everyone and
let unused stock remain valuable. A
parent cannot obtain it in advance
or transfer it to an investing worker.
Child priority and raw charges have
to fit the corresponding ranges in 687.
These costs and priorities are a special
construction for testing the comparative
claim. A population with a small retirement
endowment cannot simply implement (234).
Put $C_L=C_o$ and
$C_H=C_o+600[.2904-B(.402)]$. Then
$32<C_L<32.01$ and $39.64<C_H<39.65$.
By direct substitution

$$
 \begin{aligned}
    F(C_L,1,.40)&<.396,\\
    F(C_H,0,.402)&<.40,\qquad
                     F(C_H,1,.402)>.410 .
 \end{aligned}
$$

The following path is therefore consistent.

* A generation valuing its own placements
  at $C_L$ is entirely directed at birth.
  Its price is $h(C_L)<.40$. Its workers
  invest fully and joint changes occur
  at rate $.60$. For its own parents,
  paying for this was strictly desirable,
  giving $C_H$ at each placement.
* A generation valuing placements at
  $C_H$ has $m=.402$ and the interior
  birth fraction $z$ at which
  $F(C_H,z,.402)=.402$. Here workers at
  the directed sites scale back search
  and ordinary sites also operate.
  Its own parents are indifferent, so
  their optimal placement value is $C_L$.

Alternate these generations, choosing
the same targets for all the paid slots
within each cohort. Each operator can
correctly anticipate the next generation
and is willing to choose what was assumed.
The mean change frequencies differ, even
though a stationary equilibrium remains
available in the **same** environment.
Thus the endogenous supply response in
this class can support either constant
or oscillating change frequencies, without
changing the physical opportunities between
generations. We have not derived selection
of the cycle or its stability under belief
revision.
