# A successor with zero aversion to its first change

There is a way to strengthen [708](708-when-all-stationary-equilibria-reach-the-bound.md).
At the shortest available horizon, suppose a predecessor
could get its preferred rate by asking a successor to adopt
**zero** initial resistance. Must a continuation as good as
this be available even when equilibria could select different
promises about what happens after the next change?

## A weak inequality suffices throughout

Use 708, including the optional public marks, the continuous
rectangle, $\bar L\ge M$, $\bar W>M$, $c>0$, and the version
allowing ordinary assignments for $0<d\le M$. Suppose the
worker response gives a continuous nonincreasing $q$ and $a$
as in 627, $b_0>a(d)$ and some product maximizer $s_0>0$.
Use $\delta$ for the minimum available discount,
$r=1-\delta$, $\lambda=\delta/r$.
For every $l$ with $b_l>a(d)$ assume only that **some**
maximizing threshold $s$ satisfies

$$
             0\le w_l=s+\lambda(s-l)q(s)\le\bar W.             \tag{401}
$$

Take such a positive $s_0$ at $l=0$.
Then the continuing bounds (57) are achieved in every
stationary equilibrium in this class, simultaneously for
all the old evaluations as in 708. No uniform slack is needed,
even if a whole interval has equality at zero.

**Proof.** The opening and post-opening supports $S(l),H(l)$
at discount $\delta$ still satisfy (266), the mark comparison
and the ordinary lower bound $S(l)\ge a(d)$. At $l=0$ we have
$S(0)=b_0$ by the positive trial of 708. If $b_l=a(d)$ the
ordinary target suffices. Take $b_l>a(d)$ and write
$g=b_l-S(l)$. It suffices to rule out

$$
                            0<g<c .                            \tag{402}
$$

Indeed $g$ is continuous on the whole interval of charges and
starts at zero. The trial at $s$ from (267) is
$w'=w_l-\lambda g$. Here $s>0$ since a maximizing zero at
$l>0$ with $b_l>a(d)$ would have $q(0)>0$ and violate (401).
If $w'>0$, the proof in 708 applies directly, including a
trial just below $d$ when $s=d$. This contradicts (402).

Let $w'\le0$. The function $u+\lambda[S(l)-a(u)]$ increases
strictly, is nonpositive at $s$ and positive at $d$.
Choose its unique root $t\in[s,d)$ and try $(0,l,\delta)$.
The forecast at this zero first charge is now **at least**
the desired reservation. We have

$$
 \begin{aligned}
    a(t)&=S(l)+t/\lambda,\\
    f_l(t)-S(l)&=t/\lambda+(t-l)q(t)>0 .                        \tag{403}
 \end{aligned}
$$

The second line is positive at $t=s$ since $f_l(s)=b_l$.
For $t>s$ and $t<l$ its right side strictly increases from
the value $w_l/\lambda\ge0$ at $s$, by monotonicity of $q$.
For $t\ge l$ positivity follows from $t>0$.

At $V=a(t)/r$ the fallback is to keep and the threshold is $t$.
A preliminary change gains at most

$$
      H(l)/r-c-V\le b_l-a(t)-c=g-t/\lambda-c<0.                 \tag{404}
$$

Here the first inequality would only weaken if we replaced
$\delta S(l)$ by $\delta a(t)$ in (266).
Thus this is the actual crossing. At a sale its continuation
attains $S(l)$ by the positive-surplus proposal argument. On
a miss the holder strictly keeps. As in 708 its normalized
continuing score $P'$ at $l$ must satisfy

$$
       P'=r f_l(t)+\delta[(1-q(t))P'+q(t)S(l)].
$$

By (403) this implies $P'>S(l)$, a contradiction. The result
follows by continuity and the change of evaluating discount
argument of 708.

## Consequence for actual changes

Take the uniform jobs in [709](709-a-sharp-cutoff-for-the-shortest-available-horizon.md).
With $\delta=87125/93362$ **every** stationary equilibrium
supports all those continuing scores. The scalar test (401)
is exactly tight at $l=\psi(.40+)$, yet expectations of a
slightly worse next agreement cannot sustain a worse
continuation. The owner can already name a successor with
first charge zero, and workers still respond to the actual
reservation in (403). For $0<l<r(t_0)$ in the notation of
633, the unique maximizing threshold requires the corresponding
positive rate of real negotiated changes, with no extra edits.
In particular the first successor can preserve *positive*
resistance to actual terms even when its installed aversion
to one change is zero.

Above the cutoff simultaneous attainment fails by (269).
That necessity concerns the uniform example. For a different
job technology (401) is a sufficient test. It need not
characterize every way a successor could implement the same
operating outcome using a different continuing charge.
