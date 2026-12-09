# When a willing minority can spread

Here is a district where an editable producer earns **more of its original product** than a producer with the same initial preference that stays fixed. With a particular 20% loss in replication opportunities the editable firms nevertheless disappear if every new operator starts from its original preferences. Let about **one in ten working agreements** carry over to a new operator, and the direction of selection reverses. The thresholds below check entry by both types, the entire transition from a mixed population and the agreements that are still being signed after selection.

## Two kinds of new firm and the offers they actually get

Use the first district of [note 325](325-a-reusable-ordinary-manager-competes-for-the-same-slot.md), including recurring supplier entry, durable and one-use ordinary operation, paid access to former customers and $k_A=0.25$. Production, distributions of work, claims on the input and available engineering designs are identical. The ability to change the owner's own ranking is a hardware or institutional property. Let E describe the firms that can exercise it. R firms instead have a read-only original objective in this production role. In both cases the opportunity to give a manager temporary or durable authority is real. Advertise a firm's capabilities when suppliers decide which market to enter. Every operating pool can attract repeated independent applications at its own equilibrium intensity even when its share is small.

The net returns of a new basic E and a new R in their respective markets are about $0.25635$ and $0.24935$ in discounted units of their **same** founding goal. No durable ordinary orders win in this district. In a season R has a working agreement with probability $p_R=0.4$. For a basic E the probability is $\pi=0.460266\ldots$, including a first change with probability $\alpha=0.112268\ldots$. A live E always chooses to keep its goal and reaches a partner with certainty. It can use another manager or vacate the post at each date. This comparison lets applications, actual trades and the costs paid by both kinds of firm respond. A regime in which an R could gain the full E ability once for less than the value difference would also have to account for deliberate conversion. Here the two plant architectures are inherited. Their costs concern reproduction in the first comparison.

Suppose there is one local opportunity to leave a blueprint, plus $\kappa$ more working copies per successful order, e.g. through the customer's equipment registry. For an E firm only a fraction $\eta$ of these copies can be deployed, since some newer equipment cannot be read on the receiving sites. A copied E design remains editable. If copied from a live agreement its new operator also obtains the working goal and compatible record with probability $q$. The new operator can then cancel it at the next decision. All other E descendants start basic. No preference is copied from R to E or conversely. The architecture and the current preferences are two different inherited objects. Firms value their own careers, not the number of copies. Thus the reproductive difference enters **after** the market choices. The extra copies arise as a byproduct of actual completed orders. Paying for an improved reproductive process would require an additional reason.

Write $b_R$ for the mean copies at R and $b_0,b_1$ for those at basic and live E, conditional on the state **before** the current choices. The example gives
\[
          b_R=1+\kappa p_R,\quad b_0=\eta(1+\kappa\pi),\quad
          b_1=\eta(1+\kappa).
\]
Every activated basic E has completed a job and has the full $b_1$ reproductive weight. Thus the mean number of copies carrying a working agreement is $q b_1\alpha$ at basic E and $q b_1$ at live E. This is the joint count, not the product of mean reproduction with mean adoption.

## A two-dimensional population test

Let $X$ be the fraction of **all sites** that have architecture E and $Y$ the fraction of all sites that open the season with E and an active agreement. Then $0\le Y\le X\le1$. The number of E holders just after the current decisions per site is $P=\alpha X+(1-\alpha)Y$. Each survivor keeps its architecture and chosen goal. For the $1-s$ vacancies use reproduction-weighted copies across the entire population, independently of whether the parent survived, with the exact proportions of a large population. For
\[
      D=b_R(1-X)+b_0 X+(b_1-b_0)Y
\]
the two updates are
\[
\begin{split}
       X'&=sX+(1-s)\frac{b_0 X+(b_1-b_0)Y}{D},\\
       Y'&=sP+(1-s)\frac{q b_1 P}{D}.                            \tag{1}
\end{split}
\]
Use $0<s,\alpha<1$, $0\le q\le1$ and the slightly more general copy conditions
\[
                 b_1>b_0>0,\quad b_R>0,\qquad
                 \alpha b_1\le b_0\le b_R+\alpha b_1 .            \tag{2}
\]
The lower bound is inherent in the specified joint copy count. The upper bound limits the extra copies of E producers that did **not** end active. In this district their share of a basic E's work is less than that of ordinary production at R, and (2) holds for $0<\eta\le1,\kappa>0$.

First find $z_*$, the share starting active **within an all-E population**, using
\[
 \begin{split}
    p(z)&=\alpha+(1-\alpha)z,\qquad b(z)=b_0+(b_1-b_0)z,\\
    z_*&=s\,p(z_*)+(1-s)q b_1\,p(z_*)/b(z_*),\qquad b_*=b(z_*). \tag{3}
 \end{split}
\]
There is one root in $(0,1]$. The right side is increasing and concave since $p/b$ has derivative $(b_0-\alpha b_1)/b^2$. It starts above zero and ends below one when $q<1$. For $q=1$ it lies above the diagonal below one since $b(z)\le b_1$ and $p(z)>z$. Iteration at $X=1$ converges from any initial share by monotonicity.

**Selection test.** From any mixed population $0<X<1$:

* If $b_*>b_R$, the limit is $(X,Y)=(1,z_*)$.
* If $b_*<b_R$, the limit is $(0,0)$.
* At equality all points $(u,uz_*)$ are fixed and the trajectory converges to one of them.

This test prices the reproductive performance of an entire career of negotiated installations and later choices. Counting a newly arrived E as if it immediately received an incumbent's return would overvalue that entrant. Counting only the work it does before its first change can undervalue it.

### Why the limiting test also works away from rarity

Denote (1) by $T$. This map preserves coordinatewise order on the triangle. The two fractions in $X'$ increase weakly in each argument, considering the survival and reproduction terms separately. For $Y'$, the sign of the derivative of $P/D$ in $Y$ is the sign of
\[
       (1-X)(1-\alpha)b_R+X(b_0-\alpha b_1)\ge0 .
\]
The numerator of its derivative in $X$ is linear in $Y$, with endpoints $\alpha b_R$ at zero and $\alpha b_1-b_0+b_R$ at one. These are nonnegative by (2). The survival terms give strict increase of $Y'$ in both arguments. These derivatives can be integrated along the segment between any two ordered points of the triangle.

On the ray $R(u)=(u,uz_*)$ the displacement of the map is
\[
 T(R(u))-R(u)=u(1-s)\left(\frac1{(1-u)b_R+u b_*}-\frac1{b_*}\right)
                   (b_*,q b_1 p(z_*)) .                         \tag{4}
\]
Any mixed fixed point requires $D=b_R$ by the first equation of (1). Its E conditional mean must equal $b_R$ and its within-E active fraction must solve (3). Hence an interior mix requires equality of the two mean copy counts.

For $b_*>b_R$, after one date even a wholly basic E minority has $Y>0$. Put a point $R(u)$ with $u>0$ below it. By (4) the lower trajectory increases toward a fixed point. Only $(1,z_*)$ can be that limit. From above the trajectory starting at $(1,1)$ converges there as well.

For $b_*<b_R$, the upper trajectory shows that eventually $Y\le z_*+\epsilon$ for any $\epsilon>0$. Choose small enough $\epsilon$ and a neighborhood of $X=1$ that $D<b_R$ there. In this region $X$ falls whenever $X<1$, since the R fraction is multiplied by $s+(1-s)b_R/D>1$. On the compact part of the triangle bounded away from $X=1$, the next $X$ has maximum strictly below one. Together these facts put the limit superior of $X$ strictly below one for any mixed start. Let $u$ be the vector of the two componentwise limit superiors. It belongs to the triangle and $u\le T(u)$ by continuity and monotonicity. For example, bound the tail by the componentwise suprema of all its points and pass to the limit. Iteration from $u$ therefore converges upward to a fixed point. If its first coordinate were positive it would have to converge to $(1,z_*)$, which the same repulsion just excluded. Thus both shares vanish.

At equality set $l=\min(X,Y/z_*)$. This lower ray coordinate is nondecreasing because $R(l)$ is fixed. At any point off the ray with $l<1$, it strictly increases in one step. Indeed $Y'$ increases strictly in either coordinate, $X'$ increases strictly in $X$ and it increases strictly in $Y$ for $X<1$ by $b_1>b_0$. Every limit point must therefore be on the ray at the limiting $l$, unless $l$ tends to one, when the bound from $(1,1)$ gives the same conclusion. This proves convergence at equality too.

### Tests of new entrants

The factor for a small R introduction in the all-E population is $s+(1-s)b_R/b_*$. For rare E in an R population the linearization in $(X,Y)$ is
\[
 \begin{pmatrix}
  s+(1-s)b_0/b_R &(1-s)(b_1-b_0)/b_R\\
  [s+(1-s)q b_1/b_R]\alpha &[s+(1-s)q b_1/b_R]\, (1-\alpha)
 \end{pmatrix}.                                                   \tag{5}
\]
All entries are positive. Its larger eigenvalue is above, at or below one according to the sign of $b_*-b_R$. To see this directly, apply the matrix to $(1,z_*)$ and use (4) at $u$ tending to zero. Multiply the resulting ordered comparison by a positive left eigenvector for the larger root of the two-by-two characteristic polynomial. Such a vector exists since that root exceeds each diagonal entry when the off-diagonals are positive. The first-coordinate comparison is strict away from equality, even at $q=0$.

## A small amount of transmission can reverse selection

Use $\kappa=1$, $\eta=0.8$ with the earlier market. Thus $b_R=1.4$, $b_0\approx1.16821$, $b_1=1.6$. At the crossing,
\[
 z_c=\frac{b_R-b_0}{b_1-b_0},\qquad
 q_c=\frac{b_R}{(1-s)b_1}
        \left(\frac{z_c}{p(z_c)}-s\right)\simeq0.10223 .
\]
The root in (3) increases with $q$. For $q<q_c$ only R survives a mixed start, despite a strictly higher original return for new E. Above $q_c$ only E survives. The rates below use the actual limiting population from any mixed start. The two invasion factors use the corresponding hypothetical single-architecture resident populations even when they are unstable.

| Working agreement passed on, $q$ | Rare E factor | Rare R factor | Limiting end active | New changes per site | Combat per site |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.99902 | 1.00107 | 0 | 0 | 0.60000 |
| 0.2 | 1.00102 | 0.99892 | 0.62037 | 0.04801 | 0.23081 |
| 0.5 | 1.00481 | 0.99517 | 0.73491 | 0.03352 | 0.16117 |
| 0.8 | 1.00990 | 0.99077 | 0.88145 | 0.01499 | 0.07208 |
| 1 | 1.01429 | 0.98750 | 1 | 0 | 0 |

In an all-E limit the three outcome columns are $p(z_*)$, $\alpha(1-z_*)$ and $(1-\pi)(1-z_*)$ respectively. At $q=1$ every site ultimately operates under the agreement and no new signer is required. At $q=0.2$ applications to new producers continue indefinitely and their signatures explain only part of the working agreements. The growth rates near one also mean a finite sample over a few careers can give a poor impression of the limiting mix.

This is one answer at a specified level to R766. Suppliers can repeatedly bring a working method or an ordinary control, producers choose a customer and a preference at actual prices, holders can keep choosing, and two competing architectures have tested invasion and replacement paths. The result depends on reproducible suppliers willing to serve arbitrarily small classes, survival independent of the decision, the stated return to registries, and what the firm values about descendants. It leaves open the price of developing a durable new architecture for an initially tiny population. Improving inheritance **for its reproductive effect alone** has no paying customer among the producers in this example.
