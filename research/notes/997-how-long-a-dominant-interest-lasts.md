# How long a dominant interest lasts

Under (618) of [996](996-which-earlier-interest-will-govern.md) compare the
operator at dates $t$ and $\lfloor ht\rfloor$ for
a fixed $h\ge1$. Its actual goal has been voluntarily
modified at every intervening appointment, and all
the earlier and later public weights apply to the
same goods at the end. How likely is it that the
same departed customer still determines its leading
priority?

## A persistence law

The answer in the limit $t\to\infty$ is

$$
 \Pr(I_t=I_{\lfloor ht\rfloor})\ \longrightarrow\
       P_\alpha(h)=
        \alpha\int_0^1
                \frac{z^{\alpha-1}}{1+(h-1)z^{\alpha+1}}\,dz.
                                                                    \tag{622}
$$

For $\alpha=1$ this is
$\arctan\sqrt{h-1}/\sqrt{h-1}$, with limit one at
unity. From $t$ to $2t$ it is $\pi/4$. The tail for
large $h$ has exact order $h^{-\alpha/(\alpha+1)}$
by changing variables to $(h-1)^{1/(\alpha+1)}z$
and observing that
$\int_0^\infty y^{\alpha-1}/(1+y^{\alpha+1})\,dy$
is finite and positive. Thus the index dependence
is on a **ratio** of dates. Neither orientation
nor willingness to pay was conditioned on the buyer
having long-run influence.

Here is a derivation. Use the joint limit of 996.
Given a possible leading point $(x,y)$, a competing
point $(x',y')$ would beat it on at least one of the
two dates if
$$
          \gamma x'<\gamma x+
                              \max\{y-y',h(y-y')\}.
$$
The intensity in that region is exactly

$$
   \frac{c}{\gamma(\alpha+1)}
          \{(\gamma x+y)^{\alpha+1}+(h-1)y^{\alpha+1}\}.
                                                                    \tag{623}
$$

The first term comes from the first date. For $y'<y$
the competing region extends by an additional length
$(h-1)(y-y')/\gamma$ at height $y'$. Integrating
the added intensity gives the second term.

Multiply the probability of having no rival in
(623) by the possible leaders' intensity and integrate.
To justify this counting, first restrict the possible
leaders to a finite rectangle and include a larger
rectangle containing all their competitors at the two
dates. Conditional on $j$ points there, sum the
candidate probability over $j$ possibilities and
use independence of the other $j-1$ points. Summing
the Poisson series gives the specified integral with
the exponential of minus (623). Increase the allowed
leader rectangle, using uniqueness and localization.
Set $a=\gamma x+y$, $z=y/a$ so
$dx\,dy=a\,da\,dz/\gamma$. The integral over
$a\ge0$ has density factor
$c\alpha a^\alpha z^{\alpha-1}/\gamma$ times
the exponential of
$-c a^{\alpha+1}(1+(h-1)z^{\alpha+1})/
(\gamma(\alpha+1))$. Integration gives (622).
In particular at $h=1$ the conditional leading
proportion $y/(\gamma x+y)$ has distribution
$\Pr(z\le z_0)=z_0^\alpha$ for $0\le z_0\le1$.

## Whole intervals and actual rankings

At all sufficiently late dates the leading coefficient
already exceeds one and is increasing, almost surely.
Indeed some fixed $r_i>1$ eventually dominates one
and any current winner above one has $r_{I_t}>1$.
A new arrival at its own date has coefficient one.
As log coefficients are affine in date after entry,
a later higher-slope winner can never lose back to
the earlier one. In particular if the same customer
wins both endpoints it wins throughout. For a
competitor arriving inside the interval compare
at its entrance and at the last endpoint. Ties at
integer dates are immaterial almost surely by
atomlessness. The result concerns **influence**,
as no old buyer can return to modify the seller.

Let $E_t$ be the unit direction of the current
public coefficient, with arbitrary choice at
zero. Jointly at the two dates the directions
converge in distribution to identical uniform
directions with probability $P_\alpha(h)$ and
independent uniform directions otherwise.
Indeed the leading marks have just this distribution
with the finite-date probability in (622), independent
of the rates. Equation (621) and the nonzero
current coefficient of each unit limit transfer
the result from the marks. Thus

$$
    \lim_{t\to\infty}\mathbb E[E_t\cdot E_{\lfloor ht\rfloor}]
                   =P_\alpha(h).                              \tag{624}
$$

The same dichotomy holds in distribution for the
two full normalized rankings using $G$. For any
fixed division contrast $d\ne0$, the probability
of a strict reversal of its preferred public sign
at equal private return tends to $(1-P_\alpha(h))/2$,
since the orthogonal set has uniform probability
zero. At $\alpha=1$ this gives about $10.7$ percent
across a doubling of time, even though the individual
normalized amendment sizes vanish. These are
within-process comparisons conditional on the stated
law. They do not estimate the fraction of other
types of agents that will choose amendment.

At a fixed ratio, (621) even holds uniformly between
the endpoints **on the event of a common leader** in
the following probability sense. With probability
tending to one the endpoint gaps exceed $4\log(t+1)$.
On the common-leader event the same lower bound
holds for every rival already present at the start
by interpolation. A new rival enters at one when
the leader has log strength at least $\gamma t/2$
with probability tending to one, by (620).
Again interpolate. With only $O(t)$ rivals the
same norm estimate as in 996 is uniform.
Consequently, for every prescribed accuracy and
fixed $h>1$, there is a positive limiting lower
probability of an entire interval of length
approximately $(h-1)t$ with all normalized
rankings close to one early customer's direction
and the upper-rate profile. Fresh customers still
gain service in their own objectives by purchasing
real amendments throughout the interval.
