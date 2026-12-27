# The value of free renegotiation with new partners

Take $f=0$ in 744. Who would buy a public arrangement giving new workers stronger rights to make demands at the reset? To find the owner's best return from these rights we must allow a continuation where **even the most successful relation is replaced**. Consider all label systems with public randomization, including three labels. Use the same timing and offers as before, throughout the entire future.

Define

$$
 \begin{aligned}
  Z(t)&=(1-\alpha)D(t)-\alpha S(t),\\
  R(t)&=Z(t)+(1-\alpha)pt/\eta,\qquad
  L(t)=D(t)+S(t),\\
  k&=1-(1-\alpha)\beta .
 \end{aligned}                                                    \tag{351}
$$

Here $Z$ measures the value of good current terms if one retains the default, with a deduction for how much the worker could have earned on those terms. A better outside option for this worker reduces the transfer it would accept. $R$ includes the least continuation needed on a blank to make the threshold credible. $L$ gives the joint gain over a common blank continuation.

Write $Z^+(m),L^+(m),R^-(m)$ for the maximum, maximum and minimum respectively over $0\le t\le m$. Define $m_*$ as the largest $m\in[0,\min(M,h/p)]$ satisfying

$$
            k b(m)\le Z^+(m)-R^-(m).                             \tag{352}
$$

It exists by continuity and feasibility of zero. The **largest normalized owner value** before the reset proposal draw is

$$
                  Z^+(m_*)+\alpha L^+(m_*).                       \tag{353}
$$

The largest implementable operating threshold when arbitrary additional labels are permitted is $m_*$. A high operating threshold alone need not attract either a reset proposal or actual use.

## Proof

Let $X,Y$ again be the extreme inherited values. When $f=0$,

$$
    V_i=(1-\alpha) U_i+\alpha(W-S_i)
$$

holds even when both sides keep the default, because $W\ge U_i+S_i$. Put $m=\sup_i t_i$. Equations (347) and (350) yield

$$
 \begin{aligned}
      b(m)&\le X-Y,\\
      k X &\le Z^+(m)+\alpha W,\qquad
      k Y \ge R^-(m)+\alpha W,\\
      W &\le L^+(m)+\beta X .
 \end{aligned}
$$

Subtraction gives (352), so $m\le m_*$. Substitution gives $(1-\beta)X\le Z^+(m)+\alpha L^+(m)$. Both maxima are nondecreasing, proving the upper bounds.

To attain the value take maximizing $t$ for $Z$ and $c$ for $L$, minimizing $a$ for $R$, at $m_*$. Set

$$
   X=\frac{Z(t)+\alpha L(c)}{1-\beta},\quad
   W=L(c)+\beta X,\quad
   d=\frac{Z(t)-R(a)}k,\qquad Y=X-d .
$$

Then $kX=Z(t)+\alpha W$ and $kY=R(a)+\alpha W$. In particular $Y\ge0$, since $R(a)\ge-\alpha S(a)$ and $W\ge S(a)$. We have $b(m_*)\le d$.

If $d=0$ there is only inactivity to implement. Otherwise assign the following signal transitions in unnormalized inherited values. Lotteries use the high and low labels.

| Default label | Threshold $q$ | After blank | After flag |
| --- | --- | --- | --- |
| High | $t$ | $X$ | $X-b(t)$ |
| Low | $a$ | $Y+b(a)$ | $Y$ |
| Best joint opportunity | $c$ | $X$ | $X-b(c)$ |

Use visible preemption on a cost tie. All three incentive differences work by (322), and the last label has operating joint value $W$. The low label has $U=J(a)+\beta Y\le D(a)+\beta X$, so it cannot improve on $W$. The same holds for the high label. For any row the resulting inherited value $V_i$ obeys

$$
    R^-(m_*)+(1-\alpha)\beta Y+\alpha W
      \le V_i\le Z^+(m_*)+(1-\alpha)\beta X+\alpha W,
$$

with the left and right endpoints exactly $Y,X$ reached respectively on the low and high rows. These are the promised lottery endpoints. At any strict joint improvement switch to the third label. Pay the transfer giving the responder its current default value as in 744. Otherwise operate the default. This implements (353). An extra label at $q=m_*$ with the third row's transition rule gives the same bounds on $W,V_i$ and implements that reservation on operating the label even if no one ever wants to remain on it.
