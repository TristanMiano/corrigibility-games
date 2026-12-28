# A lottery that a smooth stock holder wants

The lottery qualification of [816](816-continuation-after-an-inventory-error.md) is substantive. In [935](935-lotteries-after-an-irreversible-inventory-error.md)'s scalar subgame one can give a stock holder a strict reason to employ a lottery even though the deterministic agreement maximizes its expected amount of relevant inventory.

Use 815's numerical example:
$$
   \delta=1/20,\quad R=3,\quad a=3/5,\quad h=240/97,\quad
   M=300/97,\quad K=180/97,\quad E=3/19,\quad L=1/2,\quad U=1 .
$$
Here $U$ denotes the upper cutoff in (72), not the scalar utility function in 935. The first exchange occurs but the realized first allocation makes
$$
                   C_1/B_1=U-E+\delta K .                       \tag{432}
$$
This is between $0$ and $R$. Use a binding order assigning $(R-C_1/B_1)/b$ on the first new color alone, with $b=4/5$. This lies strictly between $h$ and $R$, so even that first supplier can approve the error-producing order. It need not be optimal for the original proposer. The second opening is in case 2 since this quantity exceeds $Uq=1/12$. Only term one can still matter. For remaining discounted service $Z$ along $p_1$ starting at the second opening,
$$
                    D_1/B_1=U+\delta(K-Z).
$$
At the deterministic equilibrium maximum $Z=K$ this gives zero target benefit. All smaller $Z$ give zero as well. Even the largest such **mean** therefore admits value zero on a deterministic path.

At the second agreement, take the first row of (431) with probability $1-h/M=1/5$ on $y=0$ and $4/5$ on $y=M$. Installation is respectively on $p_1$ and on the second buyer's color alone. Production follows each installed criterion, including the usual future static deals. The buyer receives exactly its required gross service on average and withdraws for zero. The first arm gives $Z=M>K$, hence $D_1/B_1<U$ and strictly positive benefit. The second arm can give zero benefit without eliminating the gain. A customer needing strict gain can instead have a small additional probability on the high-service arm.

This tests an off-path decision. It gives a strict counterexample to using the deterministic continuation as a general best response after error, leaving the on-path attainment and the deterministic equilibrium of 816 intact. It also illustrates why a bound on a supplier's expected service is the right restriction on the static buyer of inputs and why the same mean need not control the new preference's subsequent choice over risk.
