# Which continuing values can be sustained?

Continue with 721. A projection
of a **one-season curve** describes
all possible stationary continuing
values, even with repeated choice
of any new goal in the interval
of charges. It is enough to check
which parts of that curve can
respond to every possible inherited
charge. This includes states not
visited by the focal owner.

For each candidate $a(0)\le b\le B_*$
let

$$
  s_w=[(1-\beta)w-\beta c]_+,\qquad
  F_b(t)=t+\lambda[b-a(t)],\qquad L(t)=t+a(t).
$$

Form three sets of charges within
$[0,\bar W]$.

$$
\begin{aligned}
 \mathcal E_b&=\{w:L(s_w)\le b-c\},\\
 \mathcal Z_b&=\{w:w\le F_b(0),\ L(0)\ge b-c\},\\
 \mathcal K_b&=\{F_b(t):t\ge0,\ B(t)\le b,\ L(t)\ge b-c\}
                                      \cap[0,\bar W].
\end{aligned}                                                     \tag{297}
$$

Here $F_b$ need not be increasing.

**Coverage test.** Exactly the
following values $b$ occur as the
normalized best continuing product
of some stationary equilibrium:

$$
          [0,\bar W]=\mathcal E_b\cup\mathcal Z_b\cup\mathcal K_b.
                                                                    \tag{298}
$$

For each such $b$ any operating
$t_*$ with $B(t_*)=b$ can supply
the continuing standard. In
particular at least one such $t_*$
exists. The set of attainable $b$
is nonempty and compact. Nothing
here requires it to be an interval.
**Necessity.** Use (286) as in
721, with $\Pi=b/(1-\beta)$.
When an opening edit wins,
$V=\Pi-w-c$ and $t=s_w$. Its
margin over operating is exactly
$b-c-L(s_w)$, including when the
fallback is a solitary change.
Thus $w\in\mathcal E_b$.

Otherwise the owner keeps at the
opening. If $t=0$ the fallback is
$\beta\Pi-w$ and
$V=\beta\Pi-w+a(0)$. It dominates
the opening alternative exactly
when $a(0)\ge b-c$. For consistency
the fallback must be at least
$\beta V$, or $w\le F_b(0)$.
This is $\mathcal Z_b$.

If $t>0$, there is no end change
on a miss. A sale brings the best
continuation. The opening product
$P$ at this charge in normalized
units thus satisfies

$$
       P=rB(t)+\beta[(1-Q(t))P+Q(t)b].
$$

Since $P\le b$, $B(t)\le b$.
The utility equation gives
$V=a(t)/r$, $w=F_b(t)$ and a
gain $L(t)-(b-c)$ from keeping.
Hence $w\in\mathcal K_b$.

**Sufficiency.** By continuity
between zero and a product
maximizer there is $t_*$ with
$B(t_*)=b$. Use
$w_*=F_b(t_*)=t_*(1+\lambda Q(t_*))$,
which fits the menu and belongs
to $\mathcal K_b$. Its opening
retention is strict by $L(t_*)\ge b$.
Repeat this charge on every actual
change, specifying the new client
goal on a sale. At $t_*=0$ keep on
a miss if indifferent. Then after
an opening at this standard and
before it, the continuing product
is $b$.
For every other $w$ choose a
witness to (298), using the
corresponding decision and value
just calculated. On a zero
reservation use the better end
option, retaining on ties. Note
that all these operating decisions,
even the ones after an unexpected
decision to skip an early edit,
give $B(t)\le b$. For the last
claim on $\mathcal E_b$ use
$B(s_w)\le L(s_w)\le b-c$.
Consequently no target available
on a change can earn more than
$b$ in normalized expected product,
by conditioning on each season's
operating choice. The target that
supplies $b$ verifies the assumed
values and gives the best proposal
choices. A charge different from
$w_*$ can change alone to $w_*$.
At $w_*$ itself the required
actions were keeping and actual
client agreements. The verification
through the first change of 716
now applies.

The sets have closed graphs in
$(b,w)$ since in $\mathcal K_b$
it suffices to test $0\le t\le\bar W$.
Indeed $t>M$ implies $F_b(t)\ge t$.
One can select the first applicable
set and then the least witnessing
$t$ measurably, by projecting the
compact graph with $t$ restricted
by any upper cutoff. Fix the
specified choice at $w_*$. Compactness
of the admissible values follows
from closedness of the union at
each $w$ and intersection over
all $w$. Nonemptiness follows by
taking $b=B_*$ in 716.
