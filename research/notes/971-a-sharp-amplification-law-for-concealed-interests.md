# A sharp amplification law for concealed interests

How large can the variance of successive preference changes
be when the customers have almost predictable interests?
[970](970-ironing-and-the-size-of-a-hidden-update.md) gave a sharp lower comparison.
The upper comparison under the same physical assumptions
turns out to have a **different exponent**.

## An upper bound with no regularity of the demand law

Use arbitrary finite signed laws on $[-b,b]$, $b>0$, and
the installed weights of (541) after the pooling of 970.
Write $s^2=\operatorname{Var}u$, $\tau^2=\operatorname{Var}\lambda$.
These variances refer to reaching the next review, with
the same prior signal and full revelation only at proposal
in the first comparison. Then

$$
     \tau\le s+\sqrt{s^2+b(3b s^2)^{1/3}}.                     \tag{551}
$$

In particular, if $s^2/b^2\to0$ along any such sequence
with positive variances, then

$$
      \limsup\frac{\tau^2/b^2}{(s^2/b^2)^{1/3}}\le 3^{1/3}.    \tag{552}
$$

The constant and power in (552) are sharp. For $s=0$
the single true demand is already its own virtual weight,
so both variances vanish.

For proof reflect signs to have $\mathbb E u\ge0$. Put
$\mu=\mathbb E u_+$, $m=\mathbb E\lambda_+$ and
$g=\mu-m\ge0$, where $a_+=[a]_+$ here. Let $A(q)$ be the
nonincreasing quantile of $u_+$ on $0<q<1$, with zero
on the remaining nonpositive mass. From (549) each positive
level satisfies $P_i a_i\le m$. Thus $q A(q)\le m$.
The inequality expresses a real revenue constraint. An
extremely small mean sale cannot be reconciled with a
concentrated demand far above it across most of the market.

If $\mu>0$, use that taking positive parts is a contraction
and that variance equals half the expected squared difference
of independent copies. Then

$$
 \begin{aligned}
  s^2 &\ge\operatorname{Var}u_+
      \ge \int_{m/\mu}^1(\mu-m/q)^2\,dq\\
      &\ge \int_{m/\mu}^1(\mu q-m)^2\,dq
       =\frac{g^3}{3\mu}.
 \end{aligned}                                                  \tag{553}
$$

Hence $g\le (3b s^2)^{1/3}$, also true at zero mean
positive demand. For $u>0$, the difference $u-\lambda$
lies in $[0,b]$ with its positive-tail mean contribution
equal to $g$. For $u<0$, $|u-\lambda|\le|u|\le|u-\mathbb E u|$.
It follows that $\mathbb E(u-\lambda)^2\le b g+s^2$.
The triangle inequality after centering proves (551),
and division gives (552). No upper restriction on the
number of possible values was used.

## Almost a single demand

Normalize $b=1$. For small $0<\epsilon<1$ give the type
one probability $1-\epsilon$. Below it put $h$ atoms of
mass $\epsilon/h$ each, with values $a_i=(1-\epsilon)/P_i$
at the tail probabilities $P_i=1-(i-1)\epsilon/h$ for
$i=1,\ldots,h$. These values range from $1-\epsilon$
to just below one. Each level has the same $P_i a_i$,
so (547) gives every lower level zero virtual value.
The high level has virtual value one. Thus
$\tau^2=\epsilon(1-\epsilon)$. The variance of the true
demand is

$$
 \begin{aligned}
 s^2&=\mathbb E(1-u)^2-(\mathbb E(1-u))^2,\\
 \mathbb E(1-u)^2
    &=\epsilon^3\,\frac1h\sum_{j=1}^h
                     \frac{(j/h)^2}{(1-\epsilon+\epsilon j/h)^2},
       \qquad \mathbb E(1-u)\le\epsilon^2 .
 \end{aligned}                                                  \tag{554}
$$

Use $j=h-i+1$ in the first sum. As $\epsilon\downarrow0$
and $h\to\infty$ the average tends to $1/3$ by the elementary
sum of squares and uniform convergence of the denominators.
Thus $s^2\sim\epsilon^3/3$ and the ratio in (552) tends to
$3^{1/3}$. Two types alone ($h=1$) already attain the
exponent. The upper type pays $T_l$ and receives the
full amendment. The lower ones pay nothing and receive
none. Even though their needs are all within $\epsilon$
of each other, offering a substantive concession to the
lower types would make it too profitable for the higher
one to imitate them. This is an instance of the equal
revenue distribution truncated and discretized here to
test a claim about enduring goals.

At the low types the preferred virtual quantity is zero
and a costly order or continuing change loses strictly in
the menu optimization. The holder facing a particular
excluded buyer with its type fully revealed would have a
different incentive. That distinction motivates checking
renegotiation and concealment directly.
