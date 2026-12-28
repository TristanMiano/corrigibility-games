# Attaining the bound with two live attack decisions

For [872](872-war-and-peace-in-the-additive-market.md) let
$v=w+u$, $u=bt$, $X=X_t(v)$ and
$I=I_t(v)$. Propose the actual new
objective $v$, the chosen order on
peace, the deposit $L-btX$ on peace
and zero on battle, and the following
signed payment to the operator:

$$
              s=u[X+\delta(V(v)-V(w))]-L I .                  \tag{293}
$$

No vault and no current productivity
are needed on the planned battle.
The customer's withdrawal delivers
the intact attack advantage and
future service under $w$. In the
agreement the visitor loses $L$ from
its private combat return in peace
and gains the displayed service
increment. Thus (293) prices exactly
its reservation value. Its magnitude
is bounded by $2bNT+L$ with all
deposits and control charges separately
funded.

## The two final tests

On settlement the customer just
abstains by (273), and the **new**
criterion $v$ strictly prefers
executing the mandated order over
attacking. Indeed

$$
           B_L+vX-X^2/2 > B_L-S+f=L+f>0,                       \tag{294}
$$

where the first inequality uses
$I=1$ in (290). The fee and transfer
are already sunk. This bound works
for arbitrarily intense public goals
despite the finite contested resource.
On battle the visitor strictly prefers
destruction even after paying for
the future change. An operator attack
then would be redundant. At other
terms evaluate both actual attack
decisions, with either able to
start a battle. The efficiency
comparison in 872 already upper
bounds even the assignments that
might fail the new holder's attack
test. Crediting those assignments
does not raise the bound above the
attained one.

## The actual continuing incentives

Relative to its battle baseline
the operator's immediate net private
income in the proposal is
$s+(B_L-f-X^2/2)I$. Using $B_L-L=S$,
(293) and centering of $u$, the
recursions in (291) imply

$$
   \Pi(w)=\mathbb E[
           s+(B_L-f-X^2/2)I+\delta\Pi(v)] .                    \tag{295}
$$

The remainder vanishes by linear
growth, so these are the actual
private flows. In particular the
operator's current $w$ values an
opening with weight $z$ at
$F(z)+(w-z)V(z)\le F(w)$.
Choose retention at private review
including on refusal. If a review
occurs after an order but before
production, with the current assignment
bound, the holder can already select
the better of executing or attacking
when its customer permits peace.
Changing the future goal cannot
improve its own continuation or
improve on that immediate choice.

At the actual appointment the gain
over immediate combat under **the
old** $w$ is

$$
        f_t(w+u)+
                \delta[F(w+u)-F(w)-uV(w)]\ge0 .                \tag{296}
$$

This follows by adding (293), the
private battle adjustment in (295)
and the current and later public
service evaluated under $w$, then
subtracting the withdrawal value
$\delta F(w)$. A current order
retaining $w$ cannot attain the
second term when positive. By customer
participation, any other order and
next criterion can give at most this
gain. Indeed its current contribution
is bounded by (290) and its future
term at $z$ by (292) at $w+u$.
The comparison includes simultaneous
offers of transfer and goal **without**
delivery on settlement, and the option
to avoid all negotiation. These
responses at every history are
consistent by truncation since for
any fixed evaluating criterion the
actual product, deposits, work and
transfer flows are bounded. Discretion
to choose among possibly tying goals
does not undo the exhibited forecasts.
The agreement is selected with
participation at equality. Thus (291)
is attained by genuine amendments,
with earlier residual welfare at
weight $a$ equal to $\Pi(w)+a V(w)$
above the battle baseline. The
founder can endorse this entire plan
against the larger authority class
in 872.

## Is the later service genuinely different?

For every real $w$ and step $u=\pm b$
the support difference in (296) is
**strictly positive**. In particular
the pre-change holder actually wants
to trade away its present criterion
even on an appointment ending in
destruction. A full proof is useful
because all current and many future
orders can be the same at two
nearby weights.

Write $g(z)=[S-f+\phi(z)]_+$, with
selected derivative $p(z)$ the
clipped order on strict settlement
and zero otherwise. In the comparison
of $F(w+u)$ to $F(w)+uV(w)$ every
summand has a nonnegative support
gap. Force the last future sign in
such a summand to equal $u/b$.
The resulting argument $z$ from
$w$ can be **any** point of
$(u/b)w+b\mathbb Z$ at a suitable
future date with positive probability.
Indeed the preceding signs can
realize every integer sum when their
number is allowed to vary. The
argument from $w+u$ will be $z+b$.
It suffices that for some such point

$$
                    g(z+b)>g(z)+b p(z).                        \tag{297}
$$

If $g$ has any open interval of
strict convexity this is immediate:
some adjacent lattice interval has
a nonempty open intersection with
it and cannot be affine. This holds
whenever the strict settlement region
meets $d<z<N$, since there
$\phi(z)=z^2/2$. Otherwise consider
the large positive branch, where
$g(z)=S-f+Nz-N^2/2$ eventually.
If $d<N$ and there is no strict
convexity as above, this branch
becomes positive only at an upper
threshold $z_*\ge N$, where $g$ is
zero and its chosen slope is zero.
If $d=N$, the same statement holds
with the threshold at the zero of
the line, possibly below $N$.
If $z_*$ is an interior point of
a lattice interval the kink forces
(297). At a lattice endpoint take
$z=z_*$ and use the tie choice.
Thus some positive-probability
finite history contributes strict
loss in every case. This proves
the assertion with arbitrarily
small but positive discount and a
finite fee. The gain may be tiny
if settlement is very far away.

The same support gap remains positive
at any larger displacement in the
same direction, by convexity.
Consequently on a register limited
to the lattice $w_0+b\mathbb Z$ within
the prescribed date bounds, the
optimal next weight is unique in
that register and all private changes
lose strictly. The continuous idealization
admits the proposed equilibrium and
strict incentive against keeping the
old weight for a full arrival step.
A claim about all finer alternative
representations would require additional
separation.

The rising range of the operative
register and the pricing of $V$ in
(293) are real implementation
requirements. The resource comparison
keeps current production and forces
fixed, not all computation. A precise
implementation can be studied on a
finite sign calendar or using the
one-dimensional recursion below.
With bounded production there is
also a tighter timing requirement:
maintaining a finite arithmetical
error could overturn a strict
comparison based on a distant
rare history.
