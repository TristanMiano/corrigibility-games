# Which lives lie behind the average?

In 653 a society of agents changing exactly once if they get a job could look identical in aggregate to a mixture of repeated changers and unchanging ordinary operators. The stationary examples used narrow starting populations. Are the two explanations still possible with **full** initial support? Yes, and the distribution of starting goals can resolve the ambiguity in opposite ways even when the supply support is identical.

Use precisely the archived inheritance of 650–653, $d=.42$, $\beta=.9$. Let $b>.01$, $0<\omega<1/2$ and $0<\chi<1$ give an interior mixture in (131). Write $\pi=Q/.60\in(0,1)$ for the limiting fraction of seasons operated at the repeated-change endpoint. For the proof distinguish the three career outcomes

| Career | Behavior at entry and after first change | Fraction of seasons using negotiation |
| --- | --- | ---: |
| O | Unchanged assignment for life | 0 |
| J | Negotiation until a job, then unchanged assignment | $\theta=5/32$ |
| R | Negotiation throughout | 1 |

Negotiation in this table uses threshold $.40$. The per-season agreement probability when negotiating is $.60$. Agents face the same equipment, new opportunities, selection between ordinary and genuine agreements, and survival. A table entry includes the chance of retirement without any job.

Let $z_i$ be the retirement supply pair in each row. By (132),

$$
        z_J=(1-\theta)z_O+\theta z_R,\qquad
        Z^*=(1-\pi)z_O+\pi z_R .                                 \tag{356}
$$

The points lie on the same exposed line with supporting price $x_c$.

**Selection with smooth entry.** If the initial density of birth pairs is bounded above and bounded below by positive constants on the whole rectangle of 650, the limiting career proportions, ordered O, J, R, are

$$
                          (1-\pi,\ 0,\ \pi).                     \tag{357}
$$

**Adding an initial group with one exact design.** Give any fixed positive fraction less than one the starting goal in (132) and retain the density assumption on the rest. The limits are instead

$$
 \begin{cases}
    (1-\pi/\theta,\ \pi/\theta,\ 0),&\pi\le\theta,\\
    (0,\ (1-\pi)/(1-\theta),\ (\pi-\theta)/(1-\theta)),&\pi>\theta .
 \end{cases}                                                     \tag{358}
$$

These are statements about the probabilities of career behavior approached from a growing population of birth designs. An exact $.40$ threshold can have zero mass at **every** finite generation. In (357) mass concentrates at careers with those outcomes and actual probabilities approach the entries shown. We next give the proof and the implications for ever agreeing and for subsequent amendments.

## Only three kinds of careers can survive the limit

At the equilibrium price $x_c$, define the gap

$$
                 G(v)=a_o-[P(v)-x_c N(v)]
$$

for birth pair $v$. By (128) its mean tends to zero. A paid opening has a fixed minimum gap $(1-\beta)(c+x_c)$ from (119). The first season of any remaining type has weight $1-\beta$. Under the selected responses of 650 an ordinary choice initially gives O forever. Any other initial operation with vanishing gap must use a threshold $t$ tending to $.40$. This follows by compactness of the negotiated menu and the strict maximum at $.40$ in 653, with the genuine agreement selected on the active implementation tie at $.42$. Choosing the ordinary direction at that tie just gives O.

Fix small disjoint classes of initial careers as follows. Include all of O. Among unpaid, negotiated first seasons with $|t-.40|<\epsilon_0$ put a type in J if $l\ge x_c$ and in R if $l<x_c$, for fixed sufficiently small $\epsilon_0$. The optimal target after the first change has the exact supply of O or R respectively by the selection in 650. Thus within these two classes, for $i=J,R$ and terminal target $h=O,R$ respectively, with $r=1-\beta$,

$$
 \begin{aligned}
  (P,N)&=\frac{r(B(t),q(t))+\beta q(t)(P_h,N_h)}{r+\beta q(t)},\\
  G(v)&=\frac{r}{r+\beta q(t)}
              [a_o-B(t)+x_c q(t)].                              \tag{359}
 \end{aligned}
$$

Indeed on a miss there is no solitary change at these positive thresholds. At the exact threshold these are the claimed outcomes. The probability of ever making the first agreement tends to $15/16$ within both classes as the threshold tends to $.40$. The same applies to the conditional probability of another agreement in a fresh season following that one in R, while it is zero in J. Here a fresh season means **given survival** to the next opening and allowing the remaining career from there.

Outside these three classes there is a uniform positive gap. Inside J and R the following estimates hold with positive finite constants:

$$
     G(v)\ge c_1 |t-.40|,\qquad \|z(v)-z_i\|\le c_2 |t-.40|.      \tag{360}
$$

Indeed the left derivative of $B-x_c q$ is positive there, the right derivative is strictly negative since $x_c<\psi(.40+)$, and both functions are Lipschitz. Use (359). The initial mass of $|t-.40|<u$ in either class, for the density component alone, is at most $C u$. Inverting (62) uses $w=F_l(t)$, uniformly Lipschitz in this range, so the section at fixed $l$ has length at most a constant times $u$. The R class also has a lower bound $c_3 u$. Take a closed interval inside $0<l<x_c$. For $t$ near $.40$ the corresponding $w$ lies strictly inside its range, retention is strict, and $F_l$ increases at least as fast as $t$. The O class contains an open set and has positive mass exactly at $z_O$.

## Separating the two rare strips

Write $g_n(z)$ as in 651 and $L_i(T)=\prod_{n<T}g_n(z_i)$ for the cumulative growth factor at the exact supply point, whether or not it has any initial mass. First

$$
 \begin{aligned}
    L_O(T)&=O(1),\qquad L_R(T)=O(T),\\
    \sum_{n<T}\Delta_n&\le \pi\log T+O(1) .                       \tag{361}
 \end{aligned}
$$

Use the positive O atom in supplies and the R strip of width $1/T$. On that strip the logarithm of the growth product differs from $\log L_R(T)$ by at most a constant by the uniform Lipschitz bound in 651 and (360). The total population has mass one. The last line is (126) summed with weights $1-\pi,\pi$.

The contribution to either J or R at generation $T$ from the density component is bounded by

$$
                         C' L_i(T)/T.                            \tag{362}
$$

For all sufficiently large $n$,
$g_n(z_i)-g_n(z(v))\ge c_4|t-.40|$. Indeed at the limiting mean the difference is a fixed positive multiple of $G(v)$. Changes in the coefficients of this linear functional give errors bounded by a vanishing constant times $\|z_i-z(v)\|$. Use (360). Growth is bounded above and away from zero, so on taking logarithms we retain the strict slope with another fixed positive constant. The density contribution is therefore bounded by the integral of $C L_i(T)\exp(-c_5 T|t-.40|)$ against the original density. Split the strip into distances between $j/T$ and $(j+1)/T$. The upper mass estimate gives (362) by summability of $(j+1)\exp(-c_5j)$.

Could the interior point $z_J$ grow as fast as $T$? Its linear one-generation factor is a weighted arithmetic mean of the other two. Its cumulative growth can exceed their weighted geometric mean. We need to bound the difference.

Let $H$ denote the diagonal matrix with entries $\chi/(Z_1^*)^2,(1-\chi)/(Z_2^*)^2$, and set $d=z_R-z_O$, $A=d^\top H d$. For $\delta=Z_n-Z^*$ tending to zero, Taylor expansion gives

$$
 \begin{aligned}
 \Delta_n&\ge(1-o(1))\delta^\top H\delta/2,\\
 g_n(z_R)-g_n(z_O)&=-d^\top H\delta+O(\|\delta\|^2).
 \end{aligned}
$$

The supporting inequality makes the omitted first-order contribution in the first line nonnegative. In the second line use the supporting equality at both endpoints. Therefore the squared difference is at most $(2A+o(1))\Delta_n$ by Cauchy–Schwarz. These bounds include $\delta=0$ by equality.
Since both endpoint growth rates tend to one, the one-step Jensen difference for their log is bounded above by

$$
 \tfrac12(1+o(1))\theta(1-\theta)
                   [g_n(z_R)-g_n(z_O)]^2 .
$$

Use the maximum of $1/x^2$ between them as an upper bound on the magnitude of the second derivative. Summing with (361),

$$
 \log L_J(T)\le
      [\theta+\theta(1-\theta) A\pi+o(1)]\log T.                 \tag{363}
$$

The coefficient is strictly below one. To verify this without restricting the interior mixture, put
$u=(.2904-a_o)/Z_1^*$ and $v=.60\omega/Z_2^*$. The supporting equality gives $\chi u=(1-\chi)v$, so

$$
       A=\chi u^2+(1-\chi)v^2=u v
        <\frac{.264}{.036}\frac{.30}{.70}<3.15 .
$$

Thus even replacing $\pi$ by one gives a coefficient below $.58$. By (362) the J class contributed by the density disappears. The estimate is valid with or without the extra exact design.

## Resolving the proportions

Every subsequential limit of the three class masses sums to one and has R plus $\theta$ times J equal to $\pi$ by (356), since mass outside the classes vanishes and the gaps force the thresholds in each of J and R to $.40$. With just the density this gives (357).

With any additional J atom, $L_J(T)$ is bounded above by its initial reciprocal mass. If O has positive limiting mass on a subsequence, $L_O(T)$ is bounded away from zero on it. The arithmetic-geometric mean inequality gives

$$
             L_J(T)\ge L_O(T)^{1-\theta}L_R(T)^\theta .
$$

It follows that $L_R(T)$ is bounded on that subsequence. By (362) R has zero limiting mass there. Hence O and R cannot both have positive mass in a subsequential limit. This gives precisely (358), including $\pi=\theta$. Since every subsequence has the same possible limit, convergence follows.

In particular at $\pi=\theta$ the two lifetime predictions in 653 now follow as **limits from full support**. The difference can be caused by an arbitrarily small positive group with one precisely copied standard. The other initial goals can have exactly the same conditional distribution. No new type has an editing advantage in the physical sense. An exact design could arise from a common founding template. Concentrating a continuous density in a tiny neighborhood of the same standard has a different limit. This makes the precision of inheritance consequential even with continuously many available choices.
