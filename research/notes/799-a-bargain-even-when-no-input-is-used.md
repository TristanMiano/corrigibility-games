# A bargain even when no input is used

[790](790-a-bound-on-all-the-earlier-interests.md)
requires the supplier to cover its full release
cost whenever it hands over its tool. With a
continuous production choice it may be possible
to do better. An agreement can assign a little
capacity to a new use in return for a small **chance**
that the supplier must release an expensive input.
Can this make permanent dilution worthwhile over
a wider range?

## Joint choice of frequency and of interests

Allow a checked device to execute a public random
draw **after** agreement. It attaches the supplier's
tool with probability $y\in[0,1]$ and returns it
otherwise. The actual private cost is $h$ only on
attachment. Install the agreed goal or ordinary
instruction simultaneously with execution. Either
side can withdraw or attack before this step, and
can still attack afterward on the terms in 789.
Neither can cancel only the unfavorable realizations.
This extra authority would require putting the
tool and the instruction into the same release
device. For now let its running expense come from
the reserved control packs. A deterministic
alternative with the same mean geometry is to
offer a divisible input fraction $y$ giving
radius $1+y\Delta$ at private cost $yh$.
That is a particular conversion law. Dividing
**batches** linearly would give a different
radius.

The evidence, set of new goals and post-execution
control remain the same. The supplier values the
actual product of its color whether or not its
tool was used. An agreement can bind the controller
also on the return arm. The controller proposes,
including a proposed $y$. With next projected
bound $z$, set $B=1+\delta z$. At agreement
the expected length on past colors and the current
one together is at most $B+y\Delta$, by taking
expectations of available radii in (2). Participation
requires at least $yh$ on the current one. Thus
the sharp recursive bound is

$$
   G(z)=\max_{0\le y\le1}
     \sqrt{\big[(B+y\Delta)^2-y^2h^2\big]_+}.                  \tag{27}
$$

As before the positive part never selects an
infeasible winning bid, since $y=0$ gives $B$.
Allow arbitrary contingent policies including
different post-draw assignments and objectives.
Taking the expectation **before** the length
bound accounts for all of them. In particular
drawing $y$ or bargaining again before final
agreement does not beat the bound provided
the same participation constraint holds.

The derivative of the expression inside brackets
with respect to $y$ at zero is $2B\Delta>0$.
Some small trade is always worth doing at
finite $h$. The unique choice and value are

$$
 \begin{aligned}
 h^2\le\Delta(B+\Delta):\qquad
       &y=1,\qquad G(z)=\sqrt{(B+\Delta)^2-h^2},\\
 h^2>\Delta(B+\Delta):\qquad
       &y=\frac{B\Delta}{h^2-\Delta^2},\qquad
         G(z)=\frac{B h}{\sqrt{h^2-\Delta^2}} .
 \end{aligned}                                                 \tag{28}
$$

Indeed the square is quadratic, increasing
through $1$ in the first case, and strictly
concave with an interior maximum in the second.

## A unique proportional forecast

The two pieces in (28) have matching slopes
where they meet. As $z$ increases, any linear
piece comes first, followed by the strictly
concave square-root piece (second derivative
$-\delta^2 h^2/G^3$). Thus $G$ is increasing and
concave, with $G(T)>T$ and $G(RT)<RT$ for
$h>0$. It has **one** nonnegative fixed point
$K>T$. At that point
$0<G'(K)\le (K-G(0))/K<1$. Iteration from
any nonnegative finite value converges to it,
by monotonicity and the strict signs of $G(z)-z$
on the two sides. The same upper-bound argument
as in 790 applies to the largest attainable
service vector over all plans with this new
technology. Known last meetings with tails as
in 796 no longer yield different limiting
forecasts. The marginal effect of a bounded
terminal reserve on opening value goes to zero
as in 797.

For any current preference $p$, on agreement
install, on **both arms**,

$$
       q=a p+b e_j,\quad b=\frac{yh}{1+\delta K+y\Delta},
       \quad a=\sqrt{1-b^2}=\frac K{1+\delta K+y\Delta}.          \tag{29}
$$

The new holder uses the actual radius along
$q$. With continuation $Kq$ this gives exactly
$yh$ in expectation to the supplier. Withholding
instead gives it zero of this color. On release
the old evaluation gets $(R+\delta K)a$.
On return it gets $(1+\delta K)a$, strictly
less than if it had never bargained. The current
holder consents because **before** the draw it
expects $K>1+\delta K$. The supplier likewise
agrees based on expectation and is indifferent.
In the interior the release arm alone would
leave the supplier short, since
$y(R+\delta K)<1+\delta K+y\Delta$.

The installed holder chooses its own preferred
allocation on either arm and cannot profit by
a further unilateral change. All public
continuations, conversions, contests, truncation
and assent follow as in 791 with these choices.
The two expected outputs add along $q$ and
give $Kp$ on all previously introduced colors.
This proves attainment as a public equilibrium
for every starting $p$. Any other protocol with
the same expected participation and inputs obeys
(27), even with binding delegation throughout.
The approval of the original holder extends
to that comparison. As in (7), at every date
the new terminal goal has positive weight on
all earlier active interests and recedes from
each one exponentially. Here this occurs even
on a realized history of **no** attachments.
Without execution on both arms, neither (28)
nor that last conclusion need hold.

## The largest changes occur at an intermediate cost

Let $\widehat K$ be the unique positive solution of
$\widehat K^2=(R+\delta\widehat K)(1+\delta\widehat K)$
and $\widehat h^2=\Delta(R+\delta\widehat K)$.
This gives $\widehat K>T$, by evaluating at $T$
and at infinity. At $h=\widehat h$ the join in
(28) is a fixed point. For fixed $z$ the value
$G(z)$ strictly decreases with $h>0$ by using
the unique optimizer at the higher expense,
which is positive. The unique root therefore
decreases as well. It follows that

$$
 \begin{array}{lll}
 h\le\widehat h: &K=K_+,\quad y=1,&
                 b=h/(R+\delta K),\\
 h>\widehat h:   &K=1/(\sqrt{1-\Delta^2/h^2}-\delta),&
                 b=\Delta/h .
 \end{array}                                                    \tag{30}
$$

The first case has the upper root in (4) since
$G'(K)<1$ on that branch, so $P'(K)<0$.
The second follows by solving the linear branch
and substituting in (29). In both cases $a>\delta$,
since $G'(K)=\delta/a<1$. The new material share
$b^2$ rises strictly to the join and falls strictly
thereafter. The **number** of amendments stays at
one per meeting. A more expensive attachment
can demand a much bigger rotation when always
used, then so rarely be used that a smaller
rotation is enough.

At $h>\widehat h$ the original bound $K^*$ in
790 is strictly below $K$. Indeed the unique
interior optimizer strictly beats both pure
choices at $K$, and $F\le G$ everywhere. At
$h\le\widehat h$ the old optimum already
attains $K$, although its selection can depend
on expectations. For example at $\delta=1/2$,
$R=3$ and $h=10/3$, (30) gives
$b=3/5$, $a=4/5$, $K=10/3$, $y=3/4$.
The deterministic threshold in (4) is
$\sqrt{12}>10/3$. The original equilibrium
already trades, but with **more** dilution
than (29). At $h=4$ the original market with
these $\delta,R$ withholds. The new arrangement
trades and $b=1/2$.

If the controller alone can equip its traveling
instruments to execute such exchanges permanently
at one fixed private cost, and future sites accept
the public inspection, it will do so at cost below
$K-K^*$ even against the best old continuation,
and decline above that difference given selection
of that continuation. Draw the cost from the
initial private fund above the depot share.
This assumes the instrument can take power from
each site's reserved packs, the defense contest
is unchanged, and it cannot be acquired later
or rented more cheaply. Installation opens the
choice without imposing it, and every later
proposer uses the maximizing terms in (28).
At equality the initial purchase itself is
optional. A recurring cost or an input too
dangerous to put in joint custody can change
this answer.
