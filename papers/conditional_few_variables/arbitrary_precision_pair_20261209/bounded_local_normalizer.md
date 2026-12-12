# A normalizer bounded at the real, dyadic and 7-adic places

Use \(K=\mathbf Q(\sqrt2)\) and the paired product \(W\in K\) of the [arbitrary-precision comparison](README.md). Put
\[
 \beta=22+7\sqrt2,\qquad
 J(W)=\frac{\operatorname{Tr}_{K/\mathbf Q}(\beta W^2)}
              {\operatorname{Nm}_{K/\mathbf Q}(1+\beta W^2)},\qquad
 t_0=1+cJ(W),\qquad e=7c/t_0^2.
\]
The norm denominator is strictly positive at every \(W\in K\): both real values of \(\beta\) are positive. Restrict to \(t_0\ne0\) when testing the pole scalar. This restriction is automatic in the preparations below. Replacing the old comparison quotient by \(J(W)\) requires no new rational coordinate at unrestricted degree.

**Odd-prime comparison.** Let \(p\) be an odd good prime for the comparison outside \(7,11,193,431\). At a place where \(v_p(c)\) is negative odd, the factor parity proof in the paired comparison gives slot valuations \(w_1,w_2\le0\) for \(W\), and every integral slot is a unit with residue 1. The same assertion holds with equal valuations at an inert prime. Both \(\beta\) and \(1+\beta\) are units in both slots, since their norms are \(386\) and \(431\), respectively. Thus
\[
 v_p(\operatorname{Nm}(1+\beta W^2))=2w_1+2w_2,\qquad
 v_p(J(W))\ge-2\max(w_1,w_2).
\]
In fact the denominator has the valuation of its quadratic term on a pole slot, and is a unit on an integral slot since \(W\) reduces to 1. The numerator bound is the non-Archimedean triangle inequality.

If \(v_p(c)=-\mu\) with \(\mu>0\) odd and \(e\) has square denominator, then \(v_p(t_0)<-\mu/2\), so \(v_p(J(W))<\mu/2\). The inequality just proved gives a slot with \(w_i>-\mu/4\). In particular it satisfies the old \(w_i>-\mu/2\) comparison threshold, retaining all the old precision implications.

Conversely, when a canonical selected prime gives \(v_p(c)=-1\) and a passing slot has \(W\equiv1\), \(J(W)\) is a unit. If the opposite slot is a pole, its numerator summand has uniquely least valuation, which equals that of the denominator. If both are units, the quotient reduces to \(\operatorname{Tr}(\beta)/\operatorname{Nm}(1+\beta)=44/431\), a unit at the retained primes. Hence \(v_p(t_0)=-1\) and \(v_p(e)=1\) as in the original comparison.

**Uniform bounds at the prepared places.** These bounds do not assume any local neighborhood for the point witnesses.
* At \(2\) extend \(v_2\) to \(K\) with \(v_2(2)=1\). For \(W\ne0\), \(a=v_2(\beta W^2)=1/2+2v_2(W)\) is nonzero, since \(v_2(W)\in\frac12\mathbf Z\). Traces have valuation at least \(a\), and the norm denominator has valuation \(2\min(0,a)\). Thus \(v_2(J(W))\ge0\), also for \(W=0\).
* At \(7\) the field splits and both \(\beta\)-residues are 1. Write \(T_i=\beta_i W_i^2\). Since \(-1\) is nonsquare modulo 7, \(v_7(1+T_i)=\min(0,v_7(T_i))\). Both summands \(T_i/((1+T_1)(1+T_2))\) are integral. Hence \(v_7(J(W))\ge0\).
* Over the reals \(T_1,T_2\ge0\), so \(J(W)=(T_1+T_2)/(1+T_1+T_2+T_1T_2)\) belongs to \([0,1)\).

In particular, preparing \(v_2(c)\ge3\), \(v_7(c)>0\) and \(0<c<1/7\) makes \(t_0\) a unit at 2 and 7 and gives \(0<e<1\). This leaves the prescribed squareclass unchanged and supplies the usual local depth requirements for the [Bhargava–Burungale pole criterion](https://arxiv.org/html/2611.16130v2#S2). Point witnesses need satisfy only the selected-prime comparisons and the algebraic chart guards; the real and the two fixed-prime estimates no longer require a separate approximation of the point witnesses. If the comparison is used with a different contact source, the square-denominator and squarefree-part conditions at the remaining primes still have to be checked. No variable reduction or quartic degree preservation is asserted.
