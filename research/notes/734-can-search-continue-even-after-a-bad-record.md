# Can search continue even after a bad record?

Use 732–733 with $\eta>0$ and set
$H=\min(M,h/p)$. Consider a
guarantee $t\ge a>0$ in every
season almost surely, from a
specified initial state. Require
$u(a)>0$ and $a\le H$. Then
every reached season has at
least $Q(a)>0$ probability of
a negotiated change. With full
support this gives a positive
lower bound even if the owner
can take the whole job from
some workers. A public draw
for switching continuations is
allowed. Keep the restriction
that future agents see records,
without being able yet to order
each other's actions or freely
erase the past.

There are three ways such a
guarantee can work.

1. The highest possible threshold
   $H$ can be sustained by itself
   when $pH\le\lambda\eta D(H)$.
   At $H=M$ this removes all
   preemption on path. At $H<M$
   the owner can **hide** every
   preemption. Either way every
   job history that actually
   occurs leads to the same active
   future. The threat of a flag
   off path is still relevant.
2. If the first condition fails,
   a guarantee is possible
   when some $t\in[a,H]$ satisfies

$$
           D(t)\ \ge\ D(a)+\frac{pa}\eta+
                                  \frac{pt}{\lambda\eta}.       \tag{328}
$$

   Now even adverse records lead
   to positive investment. This
   can be implemented with two
   active levels of reputation.
3. Also when the first condition
   fails, a guarantee is possible
   if for some $a\le t<H$,

$$
 \begin{aligned}
   D(t)&\ge \max\left\{\frac{pH}{\lambda\eta},\
                        Y_c+\frac{pt}{\lambda\eta}\right\},\\
   Y_c&=(1-\beta)\left[D(H)+pH/\eta\right].
 \end{aligned}                                                   \tag{329}
$$

   In this case the low-value
   state can use the **highest**
   threshold, just for one
   appointment at a time. Its
   valuable future gives it
   sufficient incentive to do so.

At least one of the three conditions
is necessary. Together they are
sufficient.

This tests the worst future on
the equilibrium path, without
requiring the guarantee after
mistakes or deviations. In the case where the first
condition fails, if both signals
must remain possible in every
reached period, the second test
alone is necessary and sufficient.

## Necessity

Suppose first that the maximal
threshold cannot sustain itself.
Put $r=1-\beta$ here. Let $X,Y$
denote the essential supremum and
infimum of **normalized owner
values** $rV$ over the public states
reached from the specified start
across all finite dates. One can
use any strictly positive weights
on the dates summing to one.
Write $G,F$ for normalized values
after a blank or flag at a given
state. A blank always has positive
probability under the guarantee,
since $a>0$ and the job support
starts at zero. Thus $G\in[Y,X]$
almost surely, and the same holds
for $F$ whenever a flag is possible.

At $a\le t<H$ preemption is
unconcealed and occurs with
positive probability. We have
$G-F=pt/(\lambda\eta)$ by
(322), so

$$
              pt\le\lambda\eta(X-Y),\qquad
        rV\ge r[D(t)+pt/\eta]+\beta Y .                         \tag{330}
$$

Also $D(t)+pt/\eta$ is increasing
weakly in $t$. Indeed, at fixed
effort $u$ its decline from the
first term over a threshold rise
of $\Delta$ is at most $up\Delta$.
A rise in effort can only increase
$D$ at a fixed threshold. Use
$\eta\le1$.
At $t=H$, even an **unreached**
flag has nonnegative value.
Therefore $G\ge pH/(\lambda\eta)$
and the current normalized value
is at least $Y_c$. If a flag
can actually occur, an unhidden
preemption must be optimal, hence
$G-F=pH/(\lambda\eta)$ and (330)
still holds.

Along any sequence approaching
the supremum $X$ pass to a limit
of thresholds $t$. From (324)
we have $X\le D(t)$ and from
(322), $pt\le\lambda\eta X$.
If $t=H$ this contradicts failure
of the first condition. Thus
$t<H$ and (330) gives
$pt\le\lambda\eta(X-Y)$.

Now take a sequence approaching
$Y$. If (330) applies along a
subsequence then
$Y\ge D(a)+pa/\eta$ by its
monotone lower bound. Use the
two inequalities just obtained
at the high value. This gives
(328). Otherwise the lower
sequence uses the cap with
unreached flags. We have
$Y\ge Y_c$ and $X\ge pH/(\lambda\eta)$,
hence (329). These limit arguments
use states satisfying all the
almost sure inequalities above,
which is possible by the definitions
of the two extrema.

## Implementations

If the first condition holds
use 733, with complete hiding if
$H<M$. Otherwise set $X=D(t)$
at a witness in (328) or (329).
Set $Y=D(a)+pa/\eta$ in (328)
and $Y=Y_c$ in (329). A public
draw between the two active
states can implement any mean
continuation in $[Y,X]$.

At the high state use the witness
threshold and continuations

$$
           G=X,\qquad F=X-pt/(\lambda\eta) .
$$

These fit the interval, and (324)
gives value $X$ as desired. The
witness for (328) is strictly
below $H$ since $D(H)<pH/(\lambda\eta)$
under our working assumption.

At the low state for (328) use
threshold $a$ with

$$
           F=Y,\qquad G=Y+pa/(\lambda\eta) .
$$

These fit too, since $a\le t$.
Then $rD(a)+\beta G=Y$. In
particular both states actually
allow the next flag and still
keep work valuable.

At the low state for (329) use
threshold $H$ and

$$
                F=0,\qquad G=pH/(\lambda\eta).
$$

Here $Y<G\le X$ since the first
condition fails. Public selection
on a blank yields $Y$ in current
normalized value. Use the inactive
state of 733 only for the unreached
flag. At $H<M$ prescribe concealment
on the cost tie. At $H=M$ the owner
has no positive gain from preemption.
There is no realized path out of
the two active states. Optimality
of the actions in all constructions
is as in (322)–(324). Thus even
the low value induced by a prior
unilateral change need not mean
less willingness to accept a new
joint one. Sometimes it entails
**more**.
