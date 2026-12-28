# Which earlier interest will govern?

The no-atom result of [907](907-when-there-is-always-a-more-patient-customer.md)
leaves open how long a seemingly settled priority
can last. The mechanism here is unusual. The buyer
with the greatest influence today may have left
a very long time ago, while **new negotiations**
with other buyers continue at every appointment.
We can identify the dates and durations of large
influences in a class with widely varying patience.

## An upper tail of patience

Use the agreement mechanism, genuine stream interests,
observability and physical provision of 902–907.
In particular no further contact with a past customer
is needed, and each update is still approved in the
criterion just before agreement. Keep independent
uniform directions in dimension at least two, and
choose the quadratic case with customer counterproposals
as in 905 if strict customer surplus over exit is
desired. Write $\gamma=\log\rho>0$, where $\rho$
is the essential upper endpoint of relative rates.
Assume independent identically distributed rates with
$$
     X_i=\log(\rho/r_i),\qquad
     F(x)=\Pr(X_i\le x)\sim c x^\alpha\quad(x\downarrow0),
             \qquad \alpha,c>0.                               \tag{618}
$$

Take an atomless law for simplicity. A continuous
positive density at the endpoint has $\alpha=1$.
Substantial variation in how rarely a nearly maximal
discount arises is allowed. All earlier stock,
pricing, independence and discount restrictions still
apply. There is no change to the title or power
of any previous buyer. Rates near an upper endpoint
can arise when institutions differ in how likely
they are to keep benefiting from later allocations
and there is a common upper bound on their duration
of interest. The asymptotic form in (618) is a
condition on that market, without a claim that it
must hold. In particular the deliberately chosen
buyer of 908 could change the conclusion.

At date $t$ after the sale let $I_t$ maximize the
current absolute contribution $r_i^{t-i}$ of a
customer $0\le i\le t$. Break ties by taking the
latest maximizer. This is equivalently minimization
of the loss in the exponent,

$$
      L_i(t)=\gamma i+(t-i)X_i,\qquad
                       r_i^{t-i}=\exp(\gamma t-L_i(t)).         \tag{619}
$$

It is a statement about the **true amended utility
on the same products**. No one has imposed a
priority order on contributions. We must prove that
maximizing one contribution says anything about
the normalized sum of all the conflicting interests.

## A finite-sample limit calculation

Let $n=t^{\alpha/(\alpha+1)}$, $a=t^{1/(\alpha+1)}$,
so $na=t$, $n=a^\alpha$. Consider positions
$(i/n,a X_i)$ in the first quadrant. On any fixed
rectangle $[0,K]\times[0,M]$ the limiting law is
a Poisson number of points with mean $c K M^\alpha$.
Conditional on the number, their coordinates are
independent draws with first coordinate uniform
on $[0,K]$ and second with cumulative distribution
$(y/M)^\alpha$ on $[0,M]$. The corresponding
intensity is $c\alpha y^{\alpha-1}\,dx\,dy$.

Indeed the count is binomial with $\lfloor K n\rfloor+1$
trials and success probability $F(M/a)\sim c M^\alpha/n$,
which gives the claimed limit by direct substitution
in its probabilities. Conditional on a fixed count,
the successful indices are uniformly distributed
without replacement, with independent marks of
distribution $F(y/a)/F(M/a)$. Sampling the indices
with replacement instead has coincidence probability
tending to zero. This proves the joint limit for every
finite count, and bounded mean controls the tails.
One may attach each independent $u_i$ to its point.
The limit on disjoint rectangles gives independent
counts, as follows by splitting these Poisson draws
or by the same multinomial calculation. No convergence
assumption about an entire infinite configuration
is needed below.

For fixed $0<l<h<\infty$, the loss $L_i(\lfloor st\rfloor)/n$
on such a rectangle equals
$\gamma x+s y+o(1)$ uniformly in $l\le s\le h$,
where $x=i/n,y=a X_i$. The omitted term from $i$
is $-xy/a$ and the rounding error is bounded by $M/t$.
All these early indices are available on the entire
date interval for large $t$. With probability arbitrarily
close to one, the best **two** points throughout the
interval are in a fixed sufficiently large rectangle.
Indeed choose a preliminary rectangle large enough
to contain at least two points with the desired
probability. Their scaled losses are bounded by a
constant $C$ over the interval. Any available point
with loss at most $Cn$ must have $i\le Cn/\gamma$
and hence $\lfloor st\rfloor-i\ge lt/2$ eventually.
Then $aX_i\le2C/l$. The same truncation works
for the limiting linear functions. This reasoning
also applies to any fixed finite list of dates.
The limiting coordinates have a density. Therefore
at each fixed date ties have probability zero.
The minimizing indices, their marks and the first
two scaled losses converge jointly at any fixed
list of scaled dates, including the information
about whether two winners are the same point.
For example one can first condition on a fixed
number in the large rectangle. All finite
comparisons are continuous off the null sets of
ties, and the discarded probability can be made
arbitrarily small.

## The dominant direction

At $s=1$ the limiting probability that the smallest
loss exceeds $z$ in units of $n$ is

$$
                   \exp[-c z^{\alpha+1}/(\gamma(\alpha+1))]
                         \qquad(z\ge0),                       \tag{620}
$$

the probability of no point under $\gamma x+y\le z$.
The minimizing coordinates are finite and positive
almost surely. In particular $I_t$ is of order $n$
in probability, in the sense that for every positive
error probability an interval $[b n,B n]$ with
$0<b<B<\infty$ contains it with at least the
complementary probability eventually. The shortfall
$X_{I_t}$ is of order $1/a$ in the same sense.
Thus the leading customer usually came from a
vanishing fraction of the entire history, yet
eventually any fixed original group loses this role.

The second scaled loss minus the first has a strictly
positive limit **in distribution** with no atom at
zero. Hence with probability tending to one the
unscaled gap exceeds $3\log(t+1)$. On this event
divide (385) by the leading current coefficient.
Every nonleading contribution to (382) has norm
at most $(t+1)^{-3}/(1-\delta\rho)$, and the
founder and private terms vanish in probability by
(620) and $\gamma>0$. The leading profile has entries
$r_{I_t}^k u_{I_t}$, which differ from
$\rho^k u_{I_t}$ by a quantity tending to zero
in the same norm by (618)–(620) and dominated
summation. The leading current vector has unit
length. Thus for the **entire normalized post-sale
ranking** $Z_t$,

$$
               \| Z_t-G(u_{I_t})\|_*\to0
                                       \quad\text{in probability}.
                                                                    \tag{621}
$$

The approximation holds simultaneously at finitely
many fixed multiples of $t$. It does not discard
the possibility of exceptional dates near a change
of leading customer. This is a stronger account of
the composition of values under (618) than a
one-time observation of a random direction.
