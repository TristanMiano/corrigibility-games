# How much of a joint decision has to cross the interface?

**E12, a matched performance test.** The [retained process](../notes/495-when-training-reduces-the-price-of-a-later-agreement.md) is valuable to H even on a completely standard order with no consequential choices in common. A harder order needs a fresh decision on the joint run. What does it take for a user to perform close to a peer, and for the provider to want this input? Use the [same two performance measures](../notes/456-what-has-to-be-easier-at-the-second-agreement.md) on each side.

## A small late decision

A producer needs to run one of $m$ physical modes suited to a condition at the user's end. Useful operation is worth $G$ if correct and zero otherwise over the same fallback production, net of common processing. Materials for the modes are already in place. A job such as applying the right calibration to a new sample can have a small number of usable configurations even when it takes great skill to construct them. Other jobs need a novel design, or the producer can measure everything in time itself. We first study this finite decision with one privately informed operator. Give both human and peer operators **the same** distribution of conditions, physical outputs, deadline, common technical library, alternatives, and right to send an instruction. Differences in implementation belong in the measured speeds, costs or errors. There is no general prior about which tasks will matter most.

Write $p_1\ge\ldots\ge p_m>0$ for the probabilities. With probability $\alpha$ the operator observes the true index. Otherwise it gets a fresh draw from $p$ without learning which event happened. One of $M$ distinguishable messages can arrive by the deadline, $1\le M\le m$. With probability $1-r$ the channel yields a recognizable erasure, independently of the parties' choices and of the condition. **All** timely distinctions count, including silence, timing, an observable refusal, a selected physical plug or the output of a representative. Initially the producer has only the prior. The operator wants to maximize useful operation too. Loss of a link leaves enough time for the default setting.

The highest completion probability is
$$
  P_M=p_1+r L_M,\qquad
  L_M=\sum_{i=2}^M p_i[\alpha-(1-\alpha)(p_1-p_i)]_+ .                 \tag{1}
$$

To prove the bound, condition on any random seeds shared or used privately. With a fixed decoder only a set $S$ of at most $M$ actions is reachable on delivery. Upon seeing $i$ the conditional score of choosing $j$ is $\alpha {\bf 1}_{i=j}+(1-\alpha)p_j$. Use a best available action. Some optimal list includes 1. Indeed let $u=p_j$ be the largest probability on the list. The non-erased value is
$$
  \sum_{i\in S}(\alpha p_i+(1-\alpha)p_i^2)
        +(1-\sum_{i\in S}p_i)(1-\alpha)u
$$
**when every listed observation selects itself**. A listed observation that would choose a different action can instead be removed along with that unused output, preserving value. Keep the largest-probability action. Replacing it by a higher omitted probability $v$ and using the displayed strategy changes the displayed value by $(v-u)[\alpha+(1-\alpha)(1-\sum_{i\in S\setminus\{j\}}p_i)]$. This is nonnegative. Reoptimizing can only help. With 1 available the extra return for each further action is its summand in (1). On the positive region this increases with $p_i$. Keep the largest terms and use mode 1 on erasure or when no useful switch can be sent. Mixing cannot increase the maximum. This proves necessity and gives an attaining encoder and decoder. For linear costs per bit, fill each paid block of $2^b$ messages up to $m$ before buying the next bit.

Let $C$ cover user and provider time, computation, checks, real equipment use, installation and delay beyond the common cost deducted from $G$. Optimize $J_p=G P_p-C_p$ on the peer technology, breaking ties toward higher $P_p$. Report the best reliability too if its optimizing design differs. At a candidate human design and cost put
$$
 U=\max\{P_p-\epsilon,\ P_{\min},\ (J_p-\delta G+C_h)/G,\
                                          (J_{\min}+C_h)/G\}.
$$
For $U>p_1$ the exact test is $L_M>0$ and $r\ge (U-p_1)/L_M$. A right side above one forces a different design. With no switch needed to pass the floors one must still check genuine participation. Reprice a change in $r$ or $\alpha$ inside $C_h$ and repeat the test on the new menu for both parties. Time, cash, access and reasons to operate are additional constraints.

## How much must be built?

Take $G=10$, $P_{\min}=0.90$, $J_{\min}=8.50$ and $\epsilon=\delta=0.05$. Illustrative installed peer and human technologies have $(\alpha,r)=(.98,.98),(.95,.96)$ and costs $.18+.06b,.16+.12b$ respectively, with $b=\lceil\log_2 M\rceil$. The peer maximizes both measures at four outputs in each row. In the human columns use the **smallest** passing list, including its actual cost.

| Frequencies | Peer $P,J$ | Human outputs | Human $P,J$ | Minimum $r$ at that cost and observation |
| --- | --- | ---: | --- | ---: |
| $.60,.22,.12,.06$ | .980757, 9.507574 | 4 | .956467, 9.164672 | .917693 rounded up |
| $.66,.31,.02,.01$ | .984031, 9.540311 | 2 | .937512, 9.095120 | .941040 rounded up |

In the first row even three outputs give only $.9033024$. In the second row a fourth output can still be profitable, with $J_h=9.239456$. A least-capacity design can be displaced when the buyer is free to order more. A completely accurate human observation with the first channel gives $.984$ at cost $.40$ on the first task. The expected gain $9.44$ still falls short of exact parity. With that cost, $.99$ observation and $.995$ delivery would suffice against the **old** peer. If both get those improvements, the cheaper peer takes the lead in net output again. Exact equality obtains on a standardized task with the same certified readout, press time, reliability and total amortized cost on both sides, if neither has access to a better implementation. A physically limiting measurement or fixed exposure can account for such saturation. Extra human staffing and residual human error need to be charged before applying this observation.

At a deadline $d$, if reading and setup take $s$ and a reliable physical distinction takes time $\tau$ per binary position, the capacity bound is $b\le\lfloor(d-s)/\tau\rfloor$ when the residual time is nonnegative. On the first menu the latest start is $d-2\tau-s$. A local selector can turn one physical choice among four prepared paths into two bits of timely evidence. That requires a way to distinguish the paths and the authority to engage them. An automated device inferring the correct path without the users can also help the job. Measure its performance separately from any right left with people.

For a series of $n$ such orders with capital bill $F_z$ on side $z$ and repeat cost $c_z$, subtract $F_z/n+c_z$ per order, even if the capital is paid by an earlier partner. For fixed designs the net gap test is exactly
$$
 F_h-F_p\ \le\ n\,[G(\delta+P_h-P_p)+c_p-c_h].
$$
A positive per-order advantage can cover an initial disadvantage, subject to the separate reliability test and financing. A larger startup expense and a nonpositive right side per order together close that avenue. Costless human delegation, an intrinsically patient peer, and issuance of an untested instruction are unnecessary for the calculation. Obtaining useful observations and preserving a choice when goals differ are the next problems.
