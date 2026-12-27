# A loss that persists on finite menus

Take the example in 703. Keep the
same choices of jobs, charges per
change, discount and numerical ceiling.
We will prove the loss with **no
additional labels**, for every finite
menu satisfying a simple coverage
requirement. We also give a stronger
numerical loss for the game in 705.

## A readily available benchmark even without the exact standard

Require $(0,0)$ and first charges with
$l=0$ throughout $[0,16]$ up to mesh
$\eta\le.0001$, meaning every point can
be rounded **down** within $\eta$.
Give every real operating holder
$w\ge0$, $l\in[0,1]$. The menu can
contain as many other such pairs as
desired, respecting $w\le16$. Use any
stationary equilibrium as in 704.
For the example of a predecessor with
$x=\psi(.41)$ one can include the
exact charge $l=x$ too.

Let $P$ again be the supremum of
unnormalized physical product at opening.
As in 703, write $b=(1-\beta)P$.
We have $a(0)\le b\le B_*$ by the
available zero charges. Round the trial
$w'=.40+49[b-a(.40)]$ down to $w$.
Inverting $F_b(t)=t+49[b-a(t)]$ gives

$$
           w=F_b(t),\qquad .40-\eta\le t\le .40 .
$$

Indeed the function increases at least
one for one. The trial with this $t$
keeps at the opening. Equation (253)
bounds any gain by $B_*-t-a(t)-c<0$.
Hence as in that proof the trial achieves
normalized product at least $B(t)$, so

$$
         0\le B_*-b\le.032\eta+.86\eta^2
                                      <.00000321 .               \tag{259}
$$

On any such best product path let $N$
be the normalized number of changes.
There is no end change without sale
on a positive probability, since
$q(0)=1$. Hence

$$
       N\le .60+(B_*-b)(1/.032+1/c).                            \tag{260}
$$

For $t\le.40$ the extra sale probability
above $.60$ is $.40-t$, at most
$(B_*-B(t))/.032$ by (64).
There is no increase otherwise.
Opening changes directly cost $c$.
Sum the bounds with normalized discounts.
Thus for every $0\le l\le.447$ the state
of highest product provides a continuing
score at least

$$
                     f_l(.40)-.0002.                            \tag{261}
$$

This benchmark can always be specified
at a genuine new agreement since the
operating client will change.
In fact we can use $.000021$ in (261).
On the short interval below $.40$,
$F_b'(t)=1+49(.28)(1-t)\ge9.232$.
Thus $.40-t\le\eta/9.232$ and (259)
with this smaller distance gives
$B_*-b<.00000035$. Substituting in
(260) and multiplying the excess by
at most $.447$ proves the sharper claim.

## A stronger restriction on repeated willingness

Return to $x=\psi(.41)$ as a desired rate
of charging for future changes. Consider
any season operating at $t\le.416$. Since

$$
          .416+49[b_{.4465}-a(.416)]<0
$$

with $b_{.4465}=.2904-.60(.4465)$,
the holder must have $l<.4465$ as in
703. A sale requires its selected future
to score at least $f_l(.40)-.000021$.
But $b_{.4477}=f_{.4477}(.40)$ by (65).
Subtract the upper bound on the very
same continuation at $.4477$ from this
lower bound at $l$. Its normalized count
satisfies

$$
        N\ge.60-\frac{.000021}{.4477-l}\ge.5825 .
$$

Consequently its score at $x$ is at most

$$
        b_{.4477}-(x-.4477)(.5825)<.0127 .                      \tag{262}
$$

Yet $b_x=f_x(.41)>.01347$. Such a sale
locks in an expected loss of more than
$.00077$ on the subsequent continuation.
For the continuous version use the exact
benchmark (253), giving the stronger
count bound $.60$.
To avoid charging the same loss twice,
stop at the first sale on such a threshold.
Let $D$ be the expected normalized
discounted mass of seasons **after** this
sale. Let $U$ be the mass before or at
that sale operating at $t\le.416$, and
$W$ the remaining mass before stopping.
Use zero for the mass after a sale that
never happens. Since $q(.416)>.38$,

$$
              D+U+W=1,\qquad D\ge49(.38)U .
$$

Indeed each such visit in season $j$
has weight $(1-\beta)\beta^j$ and on
its sale the subsequent seasons have
weight $\beta^{j+1}$. On $W$, the
conditional single-season gap is
at least $b_x-f_x(.416)>.00037$
by the decreasing part in (65). On
$U$ we use the nonnegative single-season
gap. We condition on the operating choice
**before** the job draw, including both
sale and no-sale cases. Applying (262)
to the remaining $D$ gives a total gap
of at least

$$
                .00037W+.00077D\ge .00037 .                    \tag{263}
$$

This is over two percent of the best
unrestricted continuing score. It holds
in every stationary equilibrium of the
stated finite menus, which are nonempty
in equilibria by 704, and in the
continuous public version of 705.
The result permits convergence of the
menus to the entire rectangle. The
bound concerns the old holder's
valuation of future work and the
number of changes combined. A low
score can come from too many changes
as well as too few.
