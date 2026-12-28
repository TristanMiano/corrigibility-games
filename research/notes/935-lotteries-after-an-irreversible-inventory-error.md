# Lotteries after an irreversible inventory error

The deterministic proof in [816](816-continuation-after-an-inventory-error.md) uses a bound on mean service in an objective nonlinear in service. A lottery might beat that application. We can solve the continuation **after the first transition to case 2** even when execution lotteries are binding. This is also a test of eventual retention of a smooth stock criterion.

At a case 2 opening only one term of the inventory ranking (73) may be sensitive to further production, by (71)–(72). It depends only on a fixed earlier direction $p=p_{k-1}$ from then on. Every new color lies outside its support. More generally let the permanent criterion here be any bounded, nondecreasing, uniformly continuous function $U$ of the discounted product in this direction, plus the usual private depot income. Use common discount $\delta$ **inside** this inventory index. At a new opening $t$ with accumulated index $z$ the remaining assessment of physical production is
$$
        U\left(z+\sum_{j\ge t}\delta^j p\cdot x_j\right).
$$
Time can start afresh at the first such opening by absorbing constants into $U$. Let $d_t=\delta^t$, $M=R+\delta K$, and use the active pure-release solution with $h<M$ and $K=\sqrt{M^2-h^2}>T$. Other than the current standing criterion, the available goals are the static linear stream goals of 791, with that repeated equilibrium. Free private review and full-radius current orders are available. Keep 816's withdrawal and physical attack options. A fresh buyer can commit to releasing its input **before** a lottery over current orders and installations. No lottery over release and nonrelease is added here.

## Two useful ways of paying a supplier

For a proposed value function $V_{t+1}$ of the continuing stock criterion define the following curves of pairs $(y,\text{value to the pre-change stock holder})$:
$$
 \begin{array}{ll}
    0\le y\le M:
       &(y,\,U(z+d_t\sqrt{M^2-y^2})),\\
    0\le y\le R:
       &(y,\,V_{t+1}(z+d_t\sqrt{R^2-y^2})) .
 \end{array}                                                      \tag{431}
$$
Here $y$ is total service to the supplier in today's units. In the first row install a static goal along $\sqrt{1-y^2/M^2}\,p+(y/M)e_j$. Production today and the deterministic remaining projection $K$ on that goal give exactly the two amounts inside $U$ and the supplier's measurement. In the second row issue today's order with analogous division of radius $R$, keep the stock goal and expect **no** subsequent service to that supplier. The latter prescription is possible since the stock holder values only $p$ and can direct every new payment along $p$ and the then-new supplier's color. We verify this below.

Define $V_t(z)$ as the maximum of $V_{t+1}(z+d_t)$, corresponding to independent operation, and the highest second coordinate in the convex hull of (431) with first coordinate at least $h$. The hull represents contractual lotteries. Since the curves are nonincreasing in $y$, use equality at $h$ without losing value. Any desired frontier point is available using at most two arms. Indeed feasible pairs have a compact convex hull and a supporting line at a highest point over $h$, which is interior to $[0,M]$. The extreme points of its supporting segment lie on the original curves. Equivalently this takes the least concave majorant of the offered values at the required payment.

## The recursive values exist

For a cutoff $N$ set $V_N=U$ and apply these operations backwards. The recursion is monotone in its continuation and nonexpansive in the sup norm. It preserves monotonicity and the uniform modulus of continuity in $z$ because plans feasible in (431) are independent of $z$ and each first-row value has the same modulus. For any longer cutoff the value there at $N$ lies between $U(z)$ and $U(z+d_N RT)$. This follows by induction since $M\le RT$ and $R+\delta RT=RT$. Thus the values converge uniformly at every date and solve the stated recursion with the same bounds. This is the unique solution between those bounds by nonexpansion. No discounting of terminal *utility* has been substituted for discounting of the physical inventory.

Select maximizing offers, using the prescribed planar splits on each arm and withholding on any selected refusal. Choices can be taken measurably. For instance describe a lottery by its two rows, two normalized payments and probability in a fixed compact parameter set satisfying the closed participation condition. The maximizer graph is closed by continuity of the objective and value. Cover the parameter set by finitely many closed cells of successively shrinking diameters with nested refinements. Select the first child with a maximizer, a Borel test by compactness of parameters. The limit gives a maximizing selection. Keep the standing goal on any free continuation review. Once a static criterion is entered, use 791. In particular before a new draw the continuation value in the standing criterion is at least $U(z+d_t K)$ since the first row with $y=h$ gives that value. No solitary rewrite can improve the continuation after refusal or a sunk current order, because any next static holder can give at most that old projection. At free conversion, $p$ itself is a current optimum on the stock criterion by monotonicity.

No future on-path action while in this scalar region revisits an earlier supplier's color outside $p$, either on a continuing stock arm or after a later static installation. Thus even actual service, not only its mean, is zero in that coordinate. A different current agreement ending at a static criterion has a deterministic continuation given its realized new goal. The two-coordinate length bound makes its value no higher than the first row at the same $y$. If the same stock criterion remains in charge, monotonicity gives the second-row bound. These bounds also cover separate current orders and unbound conversion given actual responses. Buyer assent on its true release constraint is optimal. The standing policy realizes its recursive value by the vanishing tail modulus above. This same estimate permits truncating deviations while in control. An attack cannot improve own inventory over current assignment with the same next authority, and loses private product. The static holder's alternative options still satisfy the upper bound of 790. This proves the scalar continuation in the enlarged game, including after further assignment errors.

The construction uses verified lotteries and access to the continuation comparison, with exact calculation a potentially strong extra requirement. It does not yet solve what offers are made **before** the first irreversible error when a supplier's very color may still appear in a sensitive term of (73).
