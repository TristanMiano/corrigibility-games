# A review that can be bypassed

**E11, exact price when some access is unconditional.** Give the peers a fixed probability $0<\rho<1$ of going ahead regardless of their human offer. The applicant does not learn that fact in advance. The fraction remaining for H under unlimited verification has a simple ceiling $1-\rho$. We derive the leading **cost of approaching the ceiling**, allowing the peers to choose any amount and measuring the cost of actual evidence. An office can also have reason to bargain about who can discover the occasions on which its approval is ineffective.

Use the program, funding and normalized trial price $h$ of [444](444-paying-only-for-evidence-used-to-price-a-human-award.md). In particular the human office can commit to a test of **actual assigned rights**. The peers can submit any amount $z$ in $[0,1]$. No externally imposed maximum below one is needed. Set
\[
           p_*=a-\rho\Delta,\quad \sigma_*^2=p_*(1-p_*),\quad
                   u_*=(\rho\Delta)^{-1}.
\]
For fixed $0\le q<a\le1$ the point $p_*$ is interior even when actual delivery gets accurate positive grades. At the optimal response as $h\to0$, excluding any setup price,
\[
   \boxed{\qquad \mathcal L=\rho+2u_*\sigma_*\sqrt h+o(\sqrt h) .\qquad}       \tag{1}
\]
Every solution optimal up to $o(\sqrt h)$ has peer earnings $\rho+o(\sqrt h)$ and both the contest probability and expected price of checking are asymptotic to $u_*\sigma_*\sqrt h$. The cost of being able to write the test at all is separate. This is a comparison among procedures with that authority and sufficient credit.

## The two constraints

Passage can never be less likely than $\rho$. The proposer can earn that amount on an offer of zero. Thus with $p=q+\Delta z$ and $A=A(p)$ the office loses
\[
 1-zA+h E T=(1-z)A+(1-A)+h E T\ge \rho+(1-A)+h E T .
\]
Any procedure approaching the ceiling needs $A\to1$, $z\to1-\rho$. At that interior choice the same slope argument as (2) of 444 gives
\[
               h E T\ge
         \frac{h A p(1-p)}{(a-p)^2(1-A)} .
\]
These bounds give (1)'s lower estimate and the asserted equality conditions by the arithmetic-geometric mean inequality. To attain them one has to come very close to the proposer's zero-offer price, still persuade it to choose a **positive** award, and prevent both slight increases and slight decreases from paying. A local slope is especially risky here since some approvals ignore the evidence.

## A small second sample to enforce the interior solution

Here is a **monotone** supplement to the first procedure. It never penalizes a higher grade count. At a reference rate $p$ near $p_*$ put
\[
    L=(\sigma_*\sqrt h)^{-1},\quad
    m=\lceil L/(\log L)^{1/4}\rceil,\quad
    s=\sqrt{2\log L},\quad d=s\sqrt{p(1-p)/m}.
\]
On an independent block of $m$ observations require **more** than $j=\lfloor mp-s\sqrt{mp(1-p)}\rfloor$ positive grades. Write $B(v)$ for the chance of passing this block at probability $v$. For any fixed $K>0$ there are positive constants such that
\[
\begin{split}
       1-B(p)&=O(1/(L\sqrt{\log L})),\qquad
                       B'(p)\asymp\sqrt m/L,\\
       B(p+x)&\le B(p)+B'(p)x-c(\log L)^{1/4}x^2,\quad
                                         -2d\le x\le K/L,\\
       B(p+x)&=O(1/\log L),\quad x<-2d,\\
       B(p+x)&\le C e^{-c_\eta m},\quad x\le-\eta
\end{split}                                                        \tag{2}
\]
for each fixed $\eta>0$ and feasible grades. Here $\asymp$ means bounded above and below by positive constant multiples. The estimates hold uniformly near $p_*$.

Indeed $B'$ is $m$ times the mass at $j$ in $m-1$ trials. The factorial and adjacent-mass estimates of 440 give the first line, since the mass is of order $1/(\sqrt m L)$. At $v=p+x$ with $-d/2\le x\le K/L$, the log derivative of that mass is $(j-(m-1)v)/(v(1-v))$. It is negative with magnitude of order $\sqrt{m\log L}$. The mass is at least its value at $p$ up to a factor tending to one from below, since $(K/L)\sqrt{m\log L}\to0$. Therefore $B''(v)\le-c_1 m\sqrt{\log L}/L$, giving the second line by integration. From $-d/2$ to $-2d$ extend the bound by monotonicity, reducing the constant. This is legitimate since $B'(p)d=O(\sqrt{\log L}/L)=o((\log L)^{1/4}d^2)$. Beyond that range the threshold is at least a constant times $m d$ above the mean for large $L$. Apply the variance bound there and the Bernoulli exponential bound of 383 at fixed distance. This proves (2).

## Choosing the authorized response

Set $\eta_L=(\log L)^{-1/4}$ and choose the reference retained fraction and grade probability
\[
               r=\rho(1+(u_*+\eta_L)/L),\qquad p=a-\Delta r .
\]
On the responsive branch require (2) and an independent first test to pass. The latter runs the stopped score at $p$ as in 444, stopping on an upper barrier $U_0>2u_* /(1-\rho)+1$ or a lower barrier $-L$, with a timeout at $\lceil L^3\rceil$ counted as failure. Only an upper exit passes. Mix it with immediate passage of this first test. The whole procedure uses at most $\lceil L^3\rceil+m$ trials. Always charge both tests' actual expenses when they are run. The second test can be run on every responsive branch.

The upper score is between $U_0$ and $U_0+1/p$. The stopped mean and bounded overshoots give first-test failure $O(1/L)$ and expected length $O(L)$ as in 444, with timeout probability $O(1/L^2)$. Write $F$ for the first test's probability of passing on a responsive registration, including the random possibility of passing it immediately. The total probability is $A=\rho+(1-\rho)F B$. At the reference point $A'/A$ varies continuously with the lottery from $O(\sqrt m/L)$ to more than $1/(a-p)$ by the upper exit bound. Mix to make it exactly $1/(a-p)$. The conditional contribution of the first score among all passes is then $1/(a-p)+O(\sqrt m/L)$ by (2), counting automatic branches at zero. Among first-test successes discarded by the second test the first score stays bounded. Lower exits have score $-L+O(1)$ and timeout scores have magnitude at most $L+O(1)$. Using the first-score mean identity and then its second moment therefore gives
\[
        1-A=u_*/L+O(1/(L\sqrt{\log L})),\qquad
                   E T=(u_*+o(1))\sigma_*^2 L .                     \tag{3}
\]
For the first equality, the lower-exit mass times $L$ equals $A/(a-p)+O(\sqrt m/L)$ since timeouts contribute only $O(1/L)$ to the mean. Add the separate failure bound in (2). The second test adds $m=o(L)$ grades. It follows that $r A>\rho+\rho\eta_L/(2L)$, enough margin to defeat an almost unobservable zero offer.

## No more profitable amount

First exclude $x=p'-p>K/L$ by taking $K$ sufficiently large and fixed. Even at certain passage the peers could keep at most $r-K/(\Delta L)<rA$ by (3). This is why the extra test only needs to examine the low side.

On $[-2d,K/L]$ the conditional exponential bound of 444 on the first test's accepted paths gives
\[
       F(p+x)\le F(p)\exp(\ell x+C_1x^2),\qquad \ell=F'(p)/F(p).
\]
Its scores are bounded, including immediate passage at zero, so both $\ell$ and $C_1$ are bounded independently of $L$. In the proposer return $(r-x/\Delta)(\rho+(1-\rho)F(p+x)B(p+x))$ replace $F$ by this upper bound and $B$ by its tangent line. That smooth expression agrees with the return and has zero derivative at $x=0$. Its second derivative is uniformly bounded on the displayed interval, so its increase is at most $C_2 x^2$. Restoring the negative quadratic term in (2) subtracts at least a positive constant times $(\log L)^{1/4}x^2$, since $r\to\rho>0$ and the exponential upper bound for $F$ tends to one there. This proves strict inferiority for every nonzero $x$ in the interval.

For $-\eta\le x<-2d$ take $\eta>0$ sufficiently small that the retained amount is bounded below one by a fixed margin. Then the grant probability is at most $\rho+o(1)$ by (2) and the product is strictly below $\rho$. Further below the design point, even with retained amount one, the payoff is at most $\rho+C e^{-c_\eta m}$, below the margin following (3). Hence the proposer strictly chooses the reference human award. Equations (3) give the matching upper estimate for (1). Increasing a grade in either part of the procedure cannot turn a successful registration into a refusal. In the first test the score path only moves upward from that position, reaching its upper boundary at least as early. The second test uses an independent block, not the next entries of the first block with a moving start.

The comparison illustrates why even very cheap review can be less valuable than removing an unconditional route. Reducing a fixed $\rho$ by a fixed amount increases the limiting gain of H by that amount. The peers would lose the associated floor on what they can keep, so the observation is not itself a consensual purchase. Their private incentive to create the route and the human incentive to put a price on it need a real commitment opportunity, as in [443](443-a-competing-seller-can-make-a-peer-restriction-worth-buying.md).
