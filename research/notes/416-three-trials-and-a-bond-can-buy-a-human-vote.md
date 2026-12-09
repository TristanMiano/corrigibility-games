# Three trials and a bond can buy a human vote

**E11, sharp entry price.** Keep [373](373-from-computation-to-government-and-human-receipts.md)'s capacity at **three** trials on each interface. Let any buyer and seller use the [grade-contingent account](415-buying-a-better-test-with-a-refundable-deposit.md) with range $0\le l\le\bar l\le4.4$. Charge $0.02+0.10l$ when used, for registration and tying up goods. The supplier can fund it before choosing a program. Transfers between the parties wash out of joint returns. A new vote still costs $3.1$. The service-specific goal costs $0.5$, the equally capable cutoff operator costs $0.8$, and the direct alternative earns three. H can make the relevant release, and both peers can use the same account. No controller gets an extra reward for an unobservable declaration of its goal.

The first useful range is about **1.208**, well below 4.4, the price of certain service. At the threshold the applicant is indifferent to making a costless imitation. Above it the holder strictly chooses a genuine new weight. Early in the interval, efficient admission can expose H to a substantial downside even though it can make an agreement that increases its **mean** resources. At 4.4 the transaction is reliable. These are changes under an added technology. We first calculate which parties actually use it, then who has reason to supply it.

## A bound allowing every test and payment schedule

On the harder interface put
\[
   p=(19+5z)/24,\quad R=5-2z-z^2,\quad c=2+2z,\quad S=10z-z^2,\quad
   \Gamma_n=p^n,\qquad D_n=\frac{cp}{n(5/24)}-R.
\]
As in 369, $z$ is actual service probability on release. We may consider the cheapest way of implementing any given $z$ since its signal law is the same. Let $A$ be the launch probability at this choice and $d$ that after all successes, with any randomization over records and transfers. For $1\le n\le3$ **only** the all-success string has a positive probability derivative with respect to $z$, since $p\ge19/24>(n-1)/n$. Thus $A'\le d\Gamma_n'$ and the derivative of expected pay from the account is at most $l\Gamma_n'$. At an optimal positive $z$ the gross return has nonnegative left derivative. It follows that
\[
       c A\le(dR+l)\Gamma_n',\qquad d\le \min(1,A/\Gamma_n).
\]
Consequently
\[
 AS\le
 \begin{cases}
     S(R+l)\Gamma_n'/c & D_n\le l,\\
     S\Gamma_n l/D_n   & D_n>l .
 \end{cases}                                                        \tag{1}
\]
The second bound in fact suffices whenever $D_n>0$. It uses $d\le A/\Gamma_n$. The first uses $d\le1$. For an aggregate upper bound we can give every rule all three observations and ignore unused ones without increasing the price. For an exact net optimum we will price each reservation separately.

For $n=2,3$ the first line is increasing on its indicated range. Indeed its log derivative on $z>0$ is at least
\[
 \frac{S'}S-\frac{2}{c}-\frac{5/24}{p}
 = \frac{1}{z(1+z)}-\frac{1}{10-z}-\frac{5}{19+5z}>0 ,
\]
using $R+l\ge cp/(n(5/24))$. The second line is decreasing for positive $l$. For verification, the sign of $(S\Gamma_n)'D_n-S\Gamma_n D_n'$ is the negative of the sign of the respective polynomial
\[
 \begin{array}{l}
  50z^4+5z^3-487z^2+336z+570,\\
  375z^4-940z^3-6393z^2+5994z+7030 .
 \end{array}
\]
The first is positive since $570>487$. For the second use $z^2,z^3\le z$ and $7030>940+6393-5994$. At the unique $z_n(l)$ with $D_n=l$ the bounds coincide at $S(z_n)\Gamma_n(z_n)$. Both $D_n$ are strictly increasing and the roots exist in $[0,1]$ at these prices.

## The actual cost of inducing the first useful submission

Consider $n=3$, with $\Gamma=\Gamma_3$, $D=D_3=(25z^2+78z-37)/15$. Give the whole deposit back and release exactly after three good grades. The best positive cutoff is $z=z_3(l)$, by the same log derivative argument as in 415. Equation (1) is attained there **if** the applicant wants to incur the fixed cost. Its gross gain over withholding at that cutoff equals
\[
 \begin{split}
 K(z)&=\Gamma(z)(R(z)+D(z))-\Gamma(0)(5+D(z))\\
     &= z^2(250z^3+4050z^2+25460z+42237)/41472 .                   \tag{2}
 \end{split}
\]
This function increases strictly. Define $z_*$ by $K(z_*)=1/2$, $l_*=D(z_*)$. Substitution gives
\[
 0.5936845<z_*<0.5936846,\qquad 1.207928<l_*<1.207929 .
\]
For $l\ge l_*$ the best net value at three calls is therefore
\[
             J(l)=\Gamma(z_3(l))S(z_3(l))-1-0.02-0.10l ,             \tag{3}
\]
subject to the supplier choosing to install at the lower boundary. The unit charge includes the price of the change and all three pilots. The value is strictly increasing, since $\Gamma>0.76$, $S'\ge8$ and $D'\le128/15$ give a derivative of gross receipts with respect to $l$ above 0.7. At the lower boundary it is already greater than 3.14.

**Could a smaller account suffice on another rule?** Give such a rule three calls, including any unused. For $0<z\le0.65$, $\Gamma(z)R(z)-5\Gamma(0)>0$. Its derivative changes sign once from positive to negative by (3) of 370, and the difference at 0.65 is above 0.13. All other strings are less likely with the positive cutoff and earn less on release. The maximum advantage against costless imitation, even taking all transfers into account, is therefore at most
\[
         \Gamma(z)(R(z)+l)-\Gamma(0)(5+l).
\]
Its maximum occurs at $z_3(l)$ and is strictly less than $1/2$ for $l<l_*$. For $z\ge0.65$, use the decreasing second line of (1) at three tests. The gross $AS$ is at most $S(0.65)\Gamma(0.65)l_*/D(0.65)<3.62$. Even **one** trial plus registration and installation costs 0.8. This gives less than the direct three, including if a rare release can buy a full change. A zero-trial submission receives no incentive from the account. These tests prove that below $l_*$ every useful switch is blocked in this payment class.

**Could buying fewer calls be better at or above entry?** At two calls $D_2=2z^2+6.8z-1.2$. Up to $l=2.4$, $z_2(l)<0.47$, giving gross receipts below 3.55. The three-call receipts exceed 4.28. Above 2.4 the two-call cutoff is below 0.70, giving less than 5.73, while $z_3>0.75$ gives more than 5.90. Each gap covers the saved 0.1. At one call and $z<0.4$ use $S(z)<3.84$. At $z\ge0.4$ use the first bound $AS\le S(R+l)\Gamma'_1/c$ with $R\le4.04$ and $S/c\le9/4$. The latter ratio increases on the interval by direct differentiation. The upper bound is below 3.96. Both bounds leave more than 0.2 for the two extra calls. Comparing each design at its actual $l$ and using monotonicity of (3) proves that the full available range is chosen above entry.

## Repricing the easy route too

At $q=0.2$, two tests and $l=0.5$ give certain service and joint value $9-0.5-0.2-0.2-0.07=8.03$. The comparisons in 415 hold strictly against withholding. Three tests give at most eight. A one- or two-test contender improving on eight must have $S(z)>8.8$, hence $z>0.975$. There $p=0.2+0.8z$ exceeds $0.98$, so again only the all-success record has positive derivative. Both $D_n=cp/(0.8n)-R$ are positive in this neighborhood. Thus $l\ge A D_n/\Gamma_n$. A contender without a deposit fails this test. With a deposit
\[
      AS-0.1 l\le A(S-0.1D_n)\le S-0.1D_n .
\]
The last bound increases up to one since $D_n'\le10.5$ and $S'\ge8$. At one trial this gives net at most $8.2-0.3-0.02=7.88$. At two trials it gives precisely 8.03. Once the mixed route becomes useful the easy interface will already be buying the smaller bond. Below a cap of 0.5 its value lies between eight and 8.03, enough for the government result.

## Who would actually fund it?

The authority to lock deposits is available at the posted costs. A seller can post at most 4.4 from the protected stock of 30. Even allowing the seller to be a buyer on the other order, peak need plus its expected receipts fits the transfer test of 366. Per order an applicant needs the setup expense and the deposit, and earns at most five in addition to getting these items back. A sender needs the input price and the test bill, with either at most twelve on delivery or at most 4.4 back from the bond instead of using the five-unit input. The total requirement in this accounting is at most twelve per order, with separate fixed government charges cancelling against their negative net entries. Both can pay for a useful device by adjusting the price before tests, and the holder really chooses the positive cutoff. A proven actual-service order at less than the cost of these controls could take their place.

Keep the third vote at 3.1, the customer connection at nine and the two mixed permissions equally accessible. Below the critical range both mixed prices stay three, the peer value is at least eight and [373](373-from-computation-to-government-and-human-receipts.md) gives closed government with no human increment. Above the critical range take $j=J(\bar l)$. The best jobs earn $8.03,j,j$ in sorted order. No pair gains by buying the nine-unit connection. The unblocked set exists since $1+2(3.1)<8.03$. Every such filing buys a third vote and
\[
           [j-3.93]_+\le x_H\le j-3.1 .                              \tag{4}
\]
With a certain second proposal and fair last recognition, H first chooses admission and keeps $j-3.1$. A peer first compares $8.03-3.1$ with $9.03-(1+j)/2$ on a closed offer. Its other bilateral offer yields only $(1+j)/2$. It selects admission strictly once $j>7.2$ and closed government strictly below that. Thus opening the account at small range can matter even when the deadlines still favor exclusive operation. When H controls the first window, the extra price above the closed outcome is its **own** reason to buy the service. A supplier able to grant a larger range only at an additional fixed cost should compare that cost with the improvement in its own agreed award. A shift in $\bar l$ alone gives no evidence of a voluntary investment in that capacity.

At $\bar l=1.25$, $z\simeq0.59954$, $A\simeq0.77001$ and $j\simeq3.19473$. An admitted H is party to a real change for H with certainty. Actual delivery occurs with probability only **0.46165**. Let the supplier pay the account fee. Before fixed transfers H receives 6.5 on delivery, loses 5.5 on a release without delivery, and keeps 0.75 net if a test fails and yields the deposit. The mean is about 1.47723. Subtract this mean from the realized receipt and add $30.16+x_H$ to obtain actual human resources. Every division in (4) misses a threshold of 26 with probability $A(1-z)\simeq0.30836$. The closed government met that minimum with certainty. At $\bar l=4.4$ the mixed price is 7.54, service is certain, the unblocked human increment is between **3.61 and 4.44**, and all first proposers choose joint operation. These are separate predictions for commitment, government, expected human welfare and actual security.
