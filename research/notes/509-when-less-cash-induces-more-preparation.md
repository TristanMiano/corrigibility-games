# When less cash induces more preparation

**E12, reoptimizing from the start.** There are three ways to ask how much money is needed. The late operating balance takes the history as given. The peak includes what it cost to get there. The least starting balance **at which the parties still choose the specified history** requires solving the early decisions again. For the main training example these give different answers even without borrowing. In particular, a missed first job need not leave a late-only history at lower balances.

## The whole budget set

Use the private early purchase price $.12$, maximum operating offers in [496](../notes/496-can-the-first-small-job-pay-for-the-next-step.md), and the independent menu in [495](../notes/495-when-training-reduces-the-price-of-a-later-agreement.md). Specify the available other supplier at its upper amount $h+2$. Keep total human stock $1.05$ but let only $L\in[.25,1.05]$ be spendable before operation. The rest remains useful afterwards and is included in holdings. First solve private acquisition with no supplementary trial inputs from others. The next comparison prices those inputs. Another provider of transferable credit would change this calculation.

A word such as 011 records which dated operations are taken, in order. Let $j$ denote the number of ones and $u$ the index of the last one, zero for 000. For any word used, all $u-j$ earlier blanks must be replaced privately. Further private work should wait for the cheaper late rate. A partial payment **needed** before a job can be made at the last required date without extra cost. For each word define
$$
 e=.015j+.12(u-j),\quad h=2-j/15,\quad a=10/3+2u,\quad K=L-.25-e .
$$
The peak before the last early activation is $e-.015+b_u$ if $u>0$, where $(b_1,b_2,b_3)=(.38,.61,.65)$. Previous costs are smaller and deficits only rise. Require this peak and $K\ge0$. The remaining ability to prepare raises the posted independent price to $Y=h+\max(2,V)$, where
$$
 C=.75-.09u,\quad k=\min(K,C),\qquad
 V=\begin{cases}
      \sqrt{2ak}-k,&k\le.045a,\\
      .5+.30u+(7/3)k,&k\ge.045a .
   \end{cases}                                                     \tag{1}
$$
This is the inverse of the cost function up to throughput three. A full appointment at $.75$ cannot improve it. With enough money to buy it the cheaper independent option is already affordable. Ordinary partial service has lower productivity and a binding reservation at $1.50$ exceeds the account. Include the same record on independent use in [505](../notes/505-one-job-three-tests-and-a-real-peer-bid.md). Its value cancels when comparing dates. A joint offer in 505 leaves H exactly its optimized independent value. Even when the peer bid wins, H can actually produce at that value net of expenditure. Thus H chooses a feasible word maximizing $U=Y-e$ in either game, with no preparation on a tie. This is also sequentially optimal since an improving feasible suffix would improve the initial word and the current suppliers will accept.

## Where choices change

| Word | Early deficit | Early peak | Upper bound on $U$ at any balance |
| --- | ---: | ---: | ---: |
| 000 | 0 | 0 | 4.25000 |
| 100 | .015 | .380 | 4.25833 |
| 010 | .135 | .730 | 4.22833 |
| 001 | .255 | .890 | 4.19833 |
| 110 | .030 | .625 | 4.26667 |
| 101 or 011 | .150 | .785 | 4.23667 |
| 111 | .045 | .680 | 4.27500 |

Use the unrounded values $4.25+.09u-j/15-e$ throughout. Here is a short way to certify the upper envelope. The second piece of (1), extended to the left, is a tangent upper bound. Outside the floor at $h+2$ and beyond no capacity cap, the return to a further unit of cash is at least $7/3$ up to $C$.

* With the first operation available, only 100 or 110 could compete with 000 below $.68$. Their values at $.68$ are below four. At $.68$, 111 becomes feasible with $U>4.0507$. It increases at least as fast as the two shorter prefixes until its cap at $.775$. For those prefixes the nonconstant part in this interval is on the linear piece. The no-preparation value is still four in the interval. The other words enter later, with lower ultimate values. So 111 is chosen from $.68$ onward.
* Without the first operation, the only competitor to 000 below $.785$ is 010, below four even at that endpoint. At $.785$, 011 is feasible with $U>4.0124$. It rises at least as fast as 010 to its cap at $.88$ and the no-preparation value stays at four up to that point. The other nonempty words never reach its maximum. The value of 000 finally catches it at
  $$
        L=.25+(3/7)(4.23666\ldots-2-.5)
          =174/175=.9942857\ldots .
  $$
  Thus 011 is chosen from $.785$ up to that crossover. Above it the missing early job leaves a genuinely late-only history.

The intuition is that a person who can pay for last-minute independent work loses money by rushing it. With less working cash, replacing one appointment early can unlock **two** low-net-cost jobs and make that person much more productive when funds matter most. This explanation depends on a separate peak at which those jobs can still be financed.

## Which minima answer which question?

Keep the same control and zero shortfall criteria as in 496 or 505 respectively. Each column uses the appropriate share test and the **same** target across histories in that column.

| Least H stock spendable in time, private funding | Standard job, $Y\ge4.20$ | Shared interval, $Y\ge4.208$ |
| --- | ---: | ---: |
| Late, after 111 | .678571 | .682000 |
| Late, after 000 | .978571 | .982000 |
| Initial, with the first job available and taken | .723571 | .727000 |
| Initial, without the first job, allowing all subsequent choices | .800337 | .803660 |
| Initial, without the first job **and** with no other earlier agreement chosen | .994286 | .994286 |

The first two are conditional minima. The third equals the peak of its stated path because that path is indeed chosen there. For the fourth the winning path is 011. It gives $h=28/15,a=28/3$. For required price $y$ put $g=y-h$. On the rising first piece the exact starting threshold is
$$
             .40+a-g-\sqrt{a^2-2ag}.                                \tag{2}
$$
Both thresholds exceed $.785$ and lie below $.82$, where the effort-only part ends. For the last row earning enough with 000 requires at least the second row, but between there and $174/175$ the users prefer to arrange **other early agreements**. Equating the conditional peak of 000 with the minimum initial balance for its selection would be an error.

There is also a hole in selection in the richer game. Starting on 011 with $L>.8564$ makes the buyer's ceiling $4.3316$ too small, by (1). Until $174/175$, the people perform independently, with **no** purchase by the peer pair. At the higher balance 000 returns and so does the late deal. The resource test for an actual late agreement when the first job is missing is met on $[.803660\ldots,.8564]$ and $[174/175,1.05]$, with (2) for the exact first endpoint. A loan that increases effective starting funds can therefore displace a deal even when people value the newly available alternative more.

The primary matched comparison at **the common initial stock $1.05$** remains 111 versus 000, with both late agreements. Varying funds after history has been determined and varying them before preparations respond give distinct policy questions. A shortage that arrives unexpectedly only at the late stage calls for the first two rows. Anticipated shortages or new financing institutions call for reoptimization.
