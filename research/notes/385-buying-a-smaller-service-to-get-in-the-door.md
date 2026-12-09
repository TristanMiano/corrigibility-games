# Buying a smaller service to get in the door

**E11, the entry boundary under fixed appointments.** In [384](384-when-a-poor-partner-cannot-promise-its-receipts.md) a human office with both test banks can afford a fully effective joint project once $b_H\ge7.8$. Suppose a project must be settled on its own terms before any further draw of the jobs to commission. The right first purchase is **five tests with a partial service**, even though both partners can run ten, can arrange full service and would then produce more. We obtain the exact onset of joint operation over all the pilot rules and direct alternatives of that example.

Write $b=b_H\le7$. The threshold is an infimum
\[
                  6.9622<b_*<6.9623.
\]
Below it every unblocked filing selects the peer operation with zero human increment. Above it within this range every unblocked filing gives all three a vote, and every one uses a genuine service preference directed towards H. The projected range of the human increment at seven is **from zero to between 0.212 and 0.214**. A joint government can give its human participant nothing beyond its baseline even after changing preferences specifically to make human service valuable. This statement is about **net expected increments**. The distribution is quite different, as shown below.

## The constraints that determine entry

For each conditional performance $0<z\le1$ put
\[
 \begin{split}
 \delta&=5/24,\quad p=1-\delta(1-z),\quad
 D=5-2z-z^2,\quad S=10z-z^2,\quad c=2+2z,\\
 k_n&=0.7+0.1n,\qquad
 X=\pi S-k_n-3.1,\qquad
 B=5+3.1+k_n-\pi D .                                                \tag{1}
 \end{split}
\]
Here $B$ denotes required early stock, not the gross service of twelve. The installation price in $k_n$ is the cheapest half unit. More expensive identical controls can only reduce $X$ and increase $B$. For the best internal peer order plus this additional job the total is $9+X$ and the human retained amount before subtracting $b$ is
\[
           m=5+\pi(12z-5)=B+X .
\]
Thus the largest available sum for the two peers is $\min(9+X,9+b-B)$. A profitable displacement of their closed filing needs $X>0$ and $B\le b$. At fixed $z$, a higher release probability $\pi$ helps both conditions. The supplier must privately want to provide precisely the quoted probability. The [grade incentives](380-when-even-a-good-order-can-fail-its-pilot.md) apply also when genuine performance always passes and the target is interior.

Keep the direct exchange, both government choices, either orientation of the peer order, and all available pilot rules. The following reductions leave the consequential alternatives.

- A mixed filing or customer service has total below nine, even before funding. A joint filing with no working mixed pilot earns at most 8.9. A joint filing with **two** mixed orders and at least one working pilot has peer sum at most $1-3.1-1.1+3+b\le6.8$. This credits the second with as much as three in excess of its funding floor before subtracting stock. A second pilot would give less by (3) of 384. The inputs for both orders must be advanced before receiving either output.
- Thus an improvement requires one peer order and one mixed pilot. Upgrading any inferior internal job can add its increased value to the peer budget without raising H's binding need. Fewer than four trials cannot buy positive service by [371](371-the-same-order-through-two-interfaces.md). For each of four through ten, consider any acceptance rule with that many authorized trials, including early decisions charged for the reservation. With $j=1,2$ define
\[
 \begin{split}
 G_{n,j}&=D(j-n\delta(1-z))+pc(1-z),\\
 H_{n,j}&=D\sum_{l=0}^{j-1}(j-l)\binom nl p^{n-l}(1-p)^l .
 \end{split}
\]
A necessary slope test is
\[
       n\delta D\ge pc,\qquad \pi G_{n,j}\le H_{n,j}.               \tag{2}
\]
Indeed the score for $l$ failures is $(n\delta(1-z)-l)/(p(1-z))$. The accepted mean score must be at least $c/D$. Rearrange the resulting inequality by subtracting the score at $j$ failures. The most the positive terms can contribute is obtained by accepting every count with $l<j$. At $z=1$, the first test is the endpoint condition in 370 and the other bounds just say $\pi\le1$.

A supplier could also randomize among tied best responses at a given gate. This cannot lower the entry price. In every positive best response the required stock $B$ is $5+3.1+f+nh$ minus the **same** maximal supplier earnings $\pi D-k$. This is also the calculation for a tied fake, using zero appointment expense and the common reserved input of five when the mixture can release. A mixture with $X>0$ therefore has a positive-service component with at least that $X$ and the same $B$. At the attaining optimum the strict comparisons below remove any ambiguity.

## Exact certificate and the winning gate

The [rational check](../../experiments/r0010_credit.py) proves the following polynomial inequalities. They are a finite arithmetic part of this proof. No grid of possible cutoffs is assumed.

1. At every $z\in[0,1]$ for $n=4,6,7,8,9,10$ either the first test of (2) fails or a $j$ with positive $G_{n,j}$ gives $X\le0$ or $B>7$ after setting $\pi=H_{n,j}/G_{n,j}$. At five trials this same statement holds outside $[0.64,0.71]$.
2. For five trials on that last interval let $G=G_{5,1}$, $H=H_{5,1}$. Then $G>0$ and both functions $X(z), B(z)$ in (1) evaluated at $\pi=H/G$ are strictly increasing. For the smaller interval $[0.64,0.675]$ the following fraction is strictly between zero and one,
\[
             \xi=\frac{p(5\delta D-pc)}{5\delta G}.
\]
The gate accepts all five favorable results and accepts four with probability $\xi$. It attains $\pi=H/G$, since $p^5+5p^4(1-p)\xi=p^5D/G$. It satisfies the derivative equality. Its advantage $\pi D-5[(1-\delta)^5+5\delta(1-\delta)^4\xi]-1/2$ over the costless fake is strictly positive throughout the smaller interval.
3. The unique zero $z_0$ of $X(z)$ lies between 0.64668 and 0.64669. Put $b_*=B(z_0)$. The solution of $B(z_7)=7$ lies between 0.6732 and 0.6733. Substitution of the rational endpoints and monotonicity give the stated bounds on $b_*$ and $X(z_7)$.

To reproduce these checks, run python experiments/r0010_credit.py. The script multiplies by the stated positive denominators, uses $f'g-fg'$ for derivative signs of $f/g$, and bounds each resulting polynomial on a closed interval by its Bernstein coefficients. To see that check directly, put $z=l+(r-l)t$ and expand in powers $t^i$. For degree $d$, each $t^i$ equals the binomial weighted average of $\binom ji/\binom di$ at $j=0,\ldots,d$, by the factorial moments of a binomial or by expanding $(t+(1-t))^{d-i}$. Therefore a sign shared by all the coefficients is sufficient everywhere. For disjunctions bisect a rational interval until one full conjunction of signs holds on it. The script certifies the first comparison in 26 subintervals and the derivative and execution comparisons in two. It halts with an error on an unresolved interval. The second set of comparisons in the script serves [386](386-the-price-of-an-advance-before-the-assignment.md).

By the log-concavity argument of 380, on the smaller interval the stated gate uniquely induces its target over every positive cutoff. Together with the strict comparison against withholding, the supplier actually chooses the change. The new supplier values each unit of this human service at $(2+2z)/12$ and serves precisely the local costs up to $2+2z$. The ordinary controller can provide the same cutoff, but would cost 0.3 more. In the present stock range it cannot meet both (1) tests. In particular the exact comparison covers the entire untested continuum of less ambitious proposals, including arbitrary randomization across the test outcomes. It does not give the founders the power to randomize among different initial obligations after collecting unconditional consent.

## Which agreements remain unblocked?

For $b_*<b\le7$, define $z_b$ by $B(z_b)=b$ and $z_L$ by $B(z_L)+X(z_L)=b$. These two equations have unique roots with $z_0<z_L<z_b\le z_7$. The unblocked **projection onto human increments** is exactly
\[
   \left\{\, y=B(z)+X(z)-b:\ z_L\le z\le z_b\,\right\}=[0,X(z_b)] . \tag{3}
\]
To prove it, the best available $X$ at a given $z$ is that of the displayed gate. Both total and the available peer ceiling $9+b-B$ strictly improve over any smaller $\pi$, inferior peer job or higher internal price with the same signals. Those inferior plans are blocked when a competing $X>0$ can fund the required division. The gate at $z_L$ makes the entire $9+X(z_L)>9$ available to the peers and displaces every smaller total. For $z>z_L$ the total rises with $z$ while the most the peers can keep falls strictly. Any filing below this peer ceiling but still paying at least nine is blocked by raising $z$ a little and keeping the peers whole. At $z_b$ the ceiling is nine. A filing on the ceiling for $z\in[z_L,z_b]$ therefore escapes every larger-total joint deviation. The interval is traced continuously since $B+X$ is strictly increasing.

It remains to find a division that withstands **mixed pair departures**. Give the peers equal shares of the sum, each at least 4.5. A mixed pair with $X\le0$ has at most $1+3.1=4.1$ in total. With $X>0$ but $B>7$ the single peer can keep at most $1+3.1+b-B<4.1$ after financing H. Otherwise its whole pair earns at most $4.1+X(z_7)<4.314$. Other direct mixed and guest offers earn less. Thus no mixed departure can match even its peer's award. For $b<b_*$ the same estimates and the first comparison in (1) leave only closed government, which can pay each peer 4.5. At $b=b_*$ a break-even joint addition at $z_0$ is possible alongside the closed outcome. All these comparisons are on the original rankings at filing and the actual subsequent decisions, with the specified consent and peace conventions.

## The shortfall behind the mean

At any point of (3) H receives exactly its funding floor. In (2) of 366 that forces zero extra site allotment and exactly the peak inventory after transfers. The office pays the certain fixed bill, retains five if the gate declines, gives up those five if it releases, and receives twelve only on actual service. With the $0.16$ site entitlement, the human receipts are
\[
 \begin{array}{c|ccc}
   \text{amount} &5.16&0.16&12.16\\
   \text{probability}&1-\pi&\pi(1-z)&\pi z .
 \end{array}
\]
The event of falling below one unit has probability $\pi(1-z)$, even in the favorable case of an honestly installed service preference. At $b=7$ and $z=z_7$, this is about 0.235. The office can see the grades correctly and still face this loss. Its current linear goal accepts that exposure when the mean rises. A party with a survival priority, a reserve requirement or access to insurance can choose differently. No representative has yet been shown willing to make such a trade for the actual human population.
