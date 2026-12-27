# Who would pay for more or less resistance?

Use the season in [617](617-the-offer-that-may-never-be-made.md).
First take the preference threshold to be the only early instrument
and use the two credible routes there. In the numerical case the
ordinary route can compete on actual job sizes. On a tie at $k=d$
select a change on profitable jobs. Below we identify when this
tie matters.

## A marginal test

Use an atomless distribution with upper endpoint $M$,
$S(k)>0$ up to that endpoint and a continuous density $f$ in
the interior. Define its hazard $h=f/S$ and mean excess
$m=G/S$ above $k$. These refer to technical possibilities
conditional on a find, **before** the worker acts.
Write $\epsilon(v)=v e'(v)/e(v)$ for the elasticity of
the selected search probability where positive. A saturated
search has elasticity zero. On $0<k<\min(d,M)$ write
$B(k)=e(pG(k))R(k)$ for the original product an owner can
expect if the new willingness setting is already installed.

**Threshold test.** At a differentiability point with search,

$$
 \frac{B'(k)}{e(pG(k))S(k)}
 =
 \underbrace{p}_{\text{extra product on worker offers}}
 -\underbrace{k h(k)}_{\text{loss of marginal jobs}}
 -\underbrace{\epsilon(pG(k))
                 \left(1-p+\frac{k}{m(k)}\right)}
                 _{\text{loss through reduced search}}.           \tag{4}
$$

Indeed $G'=-S$ and $R'=pS-k f$. The logarithmic
derivative of search in $k$ is $-\epsilon/m$. Substitute
$R=S[(1-p)m+k]$. A harder standard can extract a larger
share from those who approach. The other terms describe
losses at two different dates. More search need not mean
a better deal.

Suppose $h$ is nondecreasing, $e$ continuous, piecewise
smooth with finitely many pieces and $\epsilon$ nonincreasing
in $v$ on the positive region including one-sided limits.
Then $m$ is nonincreasing. Indeed
$m(k)=\int_0^\infty S(k+u)/S(k)\,du$ and the integrand
decreases weakly by integrating the hazard, taking it zero
beyond the endpoint. Thus the right side of (4) decreases
weakly in $k$, strictly between any two distinct interior
points starting with either loss coefficient positive.
The expression cannot be flat at zero since $p>0$.
Consequently $B$ rises then falls, allowing either side to
be empty and the peak to occur at a corner such as the end
of fully funded search. Once search falls to zero it cannot
recover before $d$. This proof uses no concavity of $B$.

For $e(pG(0))>0$, finite $M$, continuous survival,
$d>0$ and all choices through $M$ available, the positive
peak $B_*$ is attained at one $k_*$ up through
$\min(d,M)$. If $d<M$ the ordinary-only region gives at
most $B(d)$ by (2), with strict inequality if there is
positive search at $d$. The result uses the specified
selection at $d$ if the peak is there. With the opposite
selection a supremum at $d$ might not be attained. At a
peak strictly below $d$ no tie convention at $d$ matters.

**Voluntary initial choice.** For an inherited $K$ let
$t=\min(K,d)$. Then the original holder changes to $k_*$
precisely on the strict side

$$
       B_*> c + L(K),\qquad
       L(K)= K+(1-p)G(t)e(pG(t)).                                 \tag{5}
$$

Wait at equality. This is (3), including the cost of
modifying (1) itself. If $K=k_*$ then $B_*-L(K)$ is
$-K[1-e(pG(K))S(K)]\le0$. There is never a need to
install a copy of one's own criterion to collect its
premium. Where (5) holds, the direction of the initial
edit is determined by comparing $K$ with $k_*$. If
it fails the original holder can still agree to a
genuine production change later. For positive $K$ a
small improvement in product can be insufficient
even at zero physical expense.

## A family with a sharp divide

As an illustration let search of intensity $u\in[0,1]$
cost $A\alpha u^{1+1/\alpha}/(1+\alpha)$ for
$A>0,\alpha>0$. It is optimal to choose
$e(v)=\min(1,(v/A)^\alpha)$ by strict convexity.
Assume $A>pG(0)$ and $d\ge M$. Here the pure search
elasticity is constant. Under the same hazard condition
with bounded initial hazard, if

$$
                    p>\alpha/(1+\alpha),
$$

the peak is positive. A founder with $K=0$ buys this
resistance for $0<c<B_*-B(0)$. In fact **any** chosen
preparatory edit in this regime increases resistance.
For $K<M$,

$$
 L'(K)=1-(1-p)(1+\alpha)e(pG(K))S(K)>0 .
$$

Above $M$ the derivative is one. Since (5) fails at
$k_*$ it also fails everywhere to its right. The factor
$(1-p)(1+\alpha)$ governs how much surplus a waiting
owner loses when its inherited resistance rises.

At $p\le\alpha/(1+\alpha)$ the peak is zero in threshold
space. Any strict early edit relaxes resistance. The
right derivative of $L$ at zero is negative exactly if

$$
              (1-p)(1+\alpha)e(pG(0))>1 .                         \tag{6}
$$

Here $S(0)=1$. Since $eS$ strictly falls to zero, (6)
is necessary and sufficient for a nonempty strict
relaxation range at some positive price. More precisely,
if (6) holds, $L$ has a unique interior minimum and
$0<c<B(0)-\min L$ gives a single open interval of
initial $K$ satisfying (5). Both low and sufficiently
high $K$ wait. At $K=M$ the initial penalty alone covers
the greatest possible product gain. For uniform $X$ on
$[0,M]$, substitution in (4) yields

$$
       \frac{k_*}{M}=\frac{b}{1+2\alpha+b},
       \qquad b=\max\{0,p-\alpha(1-p)\}.
$$

This divide is for the specified search technology.
The worker's marginal cost of even starting a search
can alter the comparison.

## Identical equipment and the same inherited reluctance

Let $X$ be uniform on $[0,1]$. Consider

$$
 K=.10,\quad c=.01,\quad d=.65,\quad
 C(u)=.11u+.0098u^2,\quad 0\le u\le1.                             \tag{7}
$$

One source of this search technology is a unit length of
potential sites with one suitable point uniformly located
on it. Choose the extent of a survey before its results
are read. Cost per extra length increases linearly with
transport distance from the worker's base. One match can
carry a value independent of distance. The worker's sunk
expenditure buys access to an opportunity, never a promise
to accept it. The variable $p$ describes control over
the last proposal, independent of distance and value.
It could change with the order in which the parties have
access to the line. This comparison gives neither party
the unilateral power to choose $p$.

Write $I=.11,\ A=.0196,\ s=2(I+A)=.2592$.
The optimal probability of a find is the projection of
$(pG(k)-I)/A$ on $[0,1]$, with $G(k)=(1-k)^2/2$.
The search elasticity is $v/(v-I)$ in the interior,
at least $(I+A)/A>6$. Both sides have full knowledge
of the criterion that will answer the proposal.

If $p\le2I$ no search is financed. For $2I<p<1$ the
best setting for the founder **conditional on already
paying for a change** is

$$
               k_*=\max\{0,1-\sqrt{s/p}\}.                       \tag{8}
$$

To see this, at saturation $R$ increases up to
$p/(1+p)$. The saturation endpoint $1-\sqrt{s/p}$
when nonnegative is strictly below this level since
$p/(1+p)^2\le1/4<s$. At interior search probabilities
(4) is negative. For $p\le.8$ even $6(1-p)>p$.
For $p>.8$ the interior requires $k> .4$ and
$k/m(k)=2k/(1-k)>1$. The ordinary region cannot
induce positive effort because $G(.65)<.11$.
Every maximizer in (8) is strictly below .65.

The maximum product, and what the original holder can
get by waiting for the actual job, are therefore

$$
 \begin{aligned}
 B_* &=
 \begin{cases}
 (1-p)(p-2I)/(4A) & 2I<p\le s,\\
 y-y^2/2-s/2,\quad y=\sqrt{s/p} & s<p<1 ,
 \end{cases}\\
 W(.1)&=.405(1-p)\min\{1,\max\{0,(.405p-I)/A\}\}.
 \end{aligned}                                                    \tag{9}
$$

| Worker's proposal probability | Initial action | Search if waiting | Actual search | Later agreed change | Original utility increment |
| ---: | --- | ---: | ---: | ---: | ---: |
| .25 | Pay to relax to 0 | 0 | $75/98$ | $75/98$ | $225/784-.11$ |
| .32 | Keep .10 | 1 | 1 | .90 | .2754 |
| .72 | Pay to strengthen to .40 | 1 | 1 | .60 | .1804 |

At .25 no specific offer would ever have been made
without the preliminary edit. The worker's expected
profit at the chosen search is $.0098(75/98)^2>0$.
At .72 the worker still surveys the entire region but
the successor turns down low-surplus uses even though
they would have passed the former test. More exactly,
the worker will no longer propose such changes, or the
owner as proposer will pass. The observer might see
**no rejected offers** in either regime. The founding
criterion at .72 gets .1804 against .1134 if it waits.
Had it counted the later .40 again it would have
rejected a profitable way of changing its mind. The
later holder actually weighs the .40 when bargaining.

These are open regions. In fact put $D=B_*-.11-W(.1)$.
There are precisely three crossings:

1. $D$ is strictly increasing between $.22$ and $s$
   with signs negative then positive. Here $W=0$.
2. From $s$ to $.32$ the first term decreases strictly
   after the endpoint. $W$ stays zero until $p=I/.405$,
   then increases strictly since $.405+I-.81p>0$.
   At $.32$, $D=-.02$.
3. From $.32$ to 1, $D'=.405-y(1-y)/(2p)>0$ since
   $.405>1/(8\cdot.32)$. Its limit at 1 is positive.

Between the first two crossings the owner pays to
relax. Above the last crossing it pays to become more
resistant. Elsewhere it waits, including ties. The
direction follows from (8) and the initial .10.
No credit was given for being called an open or a
resistant operator. Both changes work by changing
the deal the worker can actually obtain. The exact
optimum can sit at a corner of the response, but the
preference for that *direction* over waiting has slack.
