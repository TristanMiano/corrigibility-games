# How small a price can recover deterministic incentives?

Take the smooth objective in [937](937-smooth-stock-and-the-work-to-verify-a-lottery.md) with $\tau=\lambda\delta^2$ for fixed $0<\lambda<1$, normalized there so the first target is worth one. Fix $R,a$ with $Ra>1$, and $0<L<U<\Delta$. Vary $\delta$ toward zero and choose $h$ as in 815, so (72) holds for small enough $\delta$. Assume real-valued orders and the one-stage simultaneous fee technology of 937. We locate the **order** of the smallest fee that leaves those particular deterministic strategies best responses, including in subgames. It is $\Theta(\delta^2)$.

## Case 1 errors

Present date $t=n-1\ge1$. For every term $j\ge n$ in (73) the deterministic plan attains (74). Even the best physical realization of a lottery can increase its scalar score beyond (74) only by $\delta^j a^{-j}(RT-K)$, using physical capacity instead of continued participation after site $j$. In units of $B_j$ this is $\delta(RT-K)$. The slope bound on $\psi$ is $15/[8(U-L)]$. Thus the overall gain in units of today's private stock is at most
$$
       \frac{15\delta(RT-K)}{8(U-L)}
              \frac{(\tau/\delta)^t}{1-\tau}=O(\delta^2).
$$
Date zero with the uninjured state has no profitable deviation.

## Case 2 errors

Let $j$ denote the index of the last possibly sensitive term, with $t\ge j\ge1$. Let $Z$ denote current and remaining service in units discounted from today on $p_j$, and $Y$ similarly on the new buyer's color. On each deterministic arm after release,
$$
  Z^2+Y^2\le M^2,\qquad
  \mathbb E Y\ge h,\qquad
  \mathbb E(Z-K)^2\le 2K(K-\mathbb E Z).                        \tag{434}
$$
Indeed from the next site, the deterministic continuation of 816 gives length at most $K$ on earlier interests, including at either possible goal. Use $M^2=K^2+h^2$ and subtract the support plane at $(K,h)$ to get the last inequality. This uses pure release and deterministic subsequent behavior. It bounds a single deviation at any continuation history.

Write $\varphi$ for the clipped quintic of 815 with cutoffs zero and one. The term apart from its weight is $\varphi(x-\ell(Z-K))$, where $x$ is the normalized deficit at deterministic agreement and $\ell=\delta^{t-j+1}/(U-L)$. Put $b=\ell RT$, at most $1/4$ for small $\delta$. If $x\le1/4$, the relevant arguments never exceed $1/2$, where the function is concave. There is no gain by Jensen and (434). If $x\ge1$, the gain is at most $10 b^3$, since $\varphi(1-v)\le10v^3$ for $v\ge0$.

In the remaining range let $v=1-x$. Then $|\varphi'(x)|\ge(30/16)v^2$ and the positive second derivative anywhere between the original and perturbed arguments is at most $60(v+b)$. Taylor's upper bound with (434) shows the expected gain is at most
$$
     \ell(K-\mathbb E Z)\left[-(30/16)v^2+60K\ell(v+b)\right] .
$$
This is nonpositive when $v\ge64b$. Otherwise the entire perturbed score is at most $10(65b)^3$. The total gain in present private units in all cases is therefore at most a constant times
$$
        \tau^{j-1}\delta^{-t}\delta^{3(t-j+1)}
                   =\lambda^{j-1}\delta^{2(t-j)+j+1}
                   \ \le\ \delta^2.                             \tag{435}
$$

These one-decision bounds are uniform. They suffice after arbitrary errors and against longer deviations by the same verification as 937. They improve the small-discount order there. The constants were chosen for an inequality proof, not for numerical design.

## A lower bound from a real subgame

As in 936 choose a date-zero order with error $C_1/B_1=U-E+\delta K$. Since this tends to $U\in(0,\Delta)$ the assignment is feasible and the next opening is in case 2. If the first buyer would reject this deterministic order, use it on a small arm of a lottery whose other arm gives the entire present assignment along that buyer's color. There is strict service slack because $h\to R\sqrt{1-a^2}<R$. Thus the error can arise after buyer assent in the available game. Its preceding holder need not wish to choose that error.

At date one the prescribed continuation gives zero public score. The lottery of 936 gives at least
$$
  \frac{1-h/M}{\delta}\,
         \varphi\left(1-\frac{\delta(M-K)}{U-L}\right)
$$
in date-one private units before fees. Since $h/M=\sqrt{1-a^2}<1$, $M-K\to R(1-a)>0$ and $\varphi(1-v)/v^3\to10$, this is bounded below by a positive constant times $\delta^2$. Hence smaller-order fees cannot support the deterministic response everywhere. This lower bound concerns those responses. Other equilibria at cheaper or free lotteries remain possible.
