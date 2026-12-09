# Fourteen ramified fibers on the canonical elliptic locus

Fix a nonzero integer $m$, set $X=m$ and $A=[m]R$, and use the eight-by-six contact and the four paired slope tests. Fix a sufficiently large admissible anchor so the fourteen roots in the contact coordinate $z$ are distinct. One may take $H$ generic on the Weil restriction $S=\operatorname{Res}_{K/\mathbf Q}(E)$, with $U=[m]H$, or fix an individual guarded rational $H$ with the same relation. The coefficient field $F$ below is respectively $\mathbf Q(S)$ or $\mathbf Q$. The same proof works after constant extension. All these assertions concern the actual elliptic comparison and its terminal equation.

Write $A_c=\prod_{r=1,4,7,8}((a-z)^2-r^2)$, $H_c=\prod_{r=1,2,3}((a+z)^2-r^2)$, and let

$$
c=H_c/A_c+3/H_c,\qquad
G=1+\frac{1}{c(1+m^2)^6}.
$$

In the signed-slope construction $a=B+m^2+T+16$ is fixed when $m,A$ are fixed. Write $W=(1+cJ_1)(1+cJ_2)(1+cE_1^2)(1+cE_2^2)$, where $J_1,J_2$ are the two reciprocal-abscissa products and $E_1,E_2$ are the two slope errors. The normalized physical scalar is

$$
t=1+\frac{c\operatorname{Tr}(W)}{G(\operatorname{Nm}(W)+1)},\qquad
e=7c/t^2 .
$$

On the guarded point chart all four points entering the reciprocal products are finite with nonzero abscissa, so both products are nonzero in both slots. They and the errors are constant with respect to $z$. An identically zero error gives a factor one. This includes $m=1$.

**Proposition.** The affine terminal variety over $F(z)$ has index two, where the index is the gcd of degrees of its closed points. Suppose a smooth projective integral curve over an algebraic closure of $F$ carries meromorphic functions $z,v,w,q$ satisfying the normalized terminal equation, with $z$ nonconstant of degree $d$. Then $d$ is even and its genus satisfies $g\ge 1+5d/2\ge 6$.

**Proof.** With $d_0=7c$, the native cleared terminal is equivalent over the function field to a square test for

$$
(t^2-d_0)(v_0^4-d_0^2)(w_0^4-d_0^2).
$$

Indeed the native three cleared factors differ from the displayed factors by the squares $(Q_cJ')^2,Q_c^2,Q_c^2$, respectively. Substituting $v_0=tv$ and $w_0=tw$, the displayed product becomes $t^{10}(1-e)(v^4-e^2)(w^4-e^2)$. The square test therefore becomes

$$
q^2=(1-e)(v^4-e^2)(w^4-e^2).
$$

Take the order at any of the fourteen contact values $z=z_i$. Exactly one of $A_c,H_c$ has a simple zero there, so $c$ has order $-1$, and $G$ has residue one. In both slots the two nonzero reciprocal-product factors have order $-1$ each. Each error factor has order $-1$ or zero. Thus both orders of $W$ are at most $-2$. The norm term dominates the added one and the trace order is at least the minimum slot order (allowing zero trace). Hence $\operatorname{Tr}(W)/(\operatorname{Nm}(W)+1)$ has order at least two. Consequently $t$ has residue one and $e$ has a simple pole. One may perform this computation after splitting the constant quadratic field because the scalar orders descend.

At any place over this contact with odd ramification index $r$, the order of $e$ is $-r$. The orders $4\operatorname{ord}(v)$ and $-2r$ are distinct, and their minimum is even. This includes $v=0$ by using infinite order. The same holds for $w$. The order of $1-e$ is odd, so the proposed square has finite odd order, an impossibility. This proof includes ordinates equal to zero since it also proves that the right side is nonzero at the generic point.

Every finite extension of odd degree has some prolongation of any chosen contact place with odd ramification index, by the degree formula in characteristic zero. Thus all closed point degrees are even. Over the extension obtained by adjoining $\sqrt{1-e}$, the choice $v=w=0$ gives $q=e^2\sqrt{1-e}$. The extension has degree exactly two by the simple poles. This proves the index assertion.

Over an algebraic closure of $F$, all the ramification indices above every $z_i$ must be even. Their sum above one $z_i$ is $d$, so there are at most $d/2$ points and their contribution to the ramification divisor is at least $d/2$. Riemann–Hurwitz now gives $2g-2\ge -2d+14d/2=5d$, as claimed.

[Contact functions](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md) · [Paired slope tests](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/conditional_few_variables/six_test_sum_20261125/paired_slope_degree.md) · [Normalizer and cleared terminal](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md)

For any one such multisection defined over a number field, Faltings' theorem gives finitely many rational points over that field and hence finitely many corresponding values of $z$. The arithmetic construction can vary $H$ and choose witnesses separately on each specialized surface. The bound on a fixed multisection leaves this freedom open.
