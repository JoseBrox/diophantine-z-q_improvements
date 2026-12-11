# Index two for frozen norm terminals on the numerator carrier

We show an obstruction after substituting the actual paired numerator score, not merely when that score is indeterminate. The statement concerns generic function-field points on a frozen contact packet. It does not assert failure at the arithmetic specializations used in a construction.

Fix a nonzero integer \(m\), let \(R\) be a nontorsion point on the elliptic carrier \(E:y^2=x^3-Dx\) over its quadratic field, and set \(A=[m]R\). Fix the reference point \(H\) and its difference \(H-R\) away from the pole and zero-abscissa guards. Use the paired receiver of [arbitrary fixed precision](../arbitrary_precision_pair_20261209/README.md) with orders \(N_1\ge 2N_2+2\) in the first and second pairs. In this note \(d\) is the determinant scalar, fixed with \(v_p(d)=-1\) at some retained odd prime \(p\). The functions on a pair \((L,Q)\) are
\[
 1+dF_L+d^2F_Q^2,\qquad
 1+d\big(m\Lambda_N(Q)-\Lambda_N(L)\big)^2(x_Lx_Q)^{2N+1},
 \qquad F_P=1/x_P ,
\]
where \(\Lambda_N=(y/x)P_N(D/x^2)\), \(P_N(0)=1\), \(\deg P_N\le N\), with nonzero linear term when \(N\ge1\). Let \(W\) be their product for \((H,P)\) and \((H-R,P-A)\), in the prescribed opposite embeddings. Set \(Z=d\,\operatorname{Tr}(W)/(1+\operatorname{Nm}(W))\). The conclusion holds for either
\[
  w^2=d\,z^2\pm b^2,\qquad Y^2=T(B)^2 z^2+b^2/d
\]
as a projective intersection of quadrics in \([w:Y:b:z]\), where the rational score \(B\) is a function of \(Z\) regular at \(0\) with \(B(0)=0\), and \(T(B)\) is regular there with \(T(0)=\alpha\in\mathbb Q^\times\), a \(p\)-unit. This includes the linear and stabilized choices with \(\alpha=9/40\) or \(25/24\) at retained primes.

## Independent numerator

Let \(S\) be the Weil restriction of the numerator elliptic curve, and approach \(P=O\) on a rational formal arc with depth one in both conjugate slots. The arc can be chosen to avoid any specified proper closed subset on its generic point: choose the linear term in the two-dimensional rational tangent space outside the zeros of the nonzero leading homogeneous terms of the finitely many local equations.

In either slot the first asymmetric factor is a unit or has a zero of order four: \(F_P\) has order two. The first jet factor has pole order \(4N_1+4\), since \(\Lambda_N(P)\) has pole order one at \(O\), and \(x_P\) has pole order two. In the second pair the numerator tends to \(-A\), a finite point with nonzero \(x,y\). The second asymmetric factor has zero order at most one if it vanishes there, by the nonzero derivative of \(F_Q^2\) at that point. The second jet factor, as a function of \(Q=P-A\), has poles only at \(O\) and \((0,0)\), of orders at most \(4N_2+4\) and \(4N_2\), respectively. At \((0,0)\) the term \(\Lambda_N\) has pole order at most \(4N_2+1\), whereas \(x_Q^{2N_2+1}\) has zero order \(4N_2+2\). The factor has the asserted pole at \(O\), so is nonzero and its zero order anywhere is at most \(8N_2+4\). Thus in each slot \(W\) has a pole of order at least \((4N_1+4)-4-1-(8N_2+4)\ge3\). Consequently \(\operatorname{Tr}(W)/(1+\operatorname{Nm}(W))\) tends to zero, and \(T(B)\) tends to \(\alpha\).

The special projective terminal at \(T=\alpha\) has no point over any extension of \(\mathbb Q_p\) of odd ramification index. On \(z=1\), the first square forces \(2v(b)<v(d)\), for otherwise its valuation would be the negative odd valuation of \(d\). The second square then has negative odd valuation. At \(z=0\) necessarily \(b\ne0\), and the second square would make \(d\) a square. Both contradictions apply over each such extension with its integral normalization.

If there were a point over an odd-degree finite extension of \(\mathbb Q(S)\), spread it over a finite étale algebra on a dense open, and choose the arc with generic point in this open. The pulled-back algebra over \(\mathbb Q((t))\) has an odd-degree field factor, hence odd residue degree (the degree is the product of ramification and residue degrees in residue characteristic zero). Properness specializes the point to this odd-degree number field. At any chosen \(p\) as above some place of the field has odd ramification index, by the local degree sum. This contradicts the special terminal calculation. Finally \(\mathbb Q(S)(\sqrt d)\) supplies a point with \(b=0\), so the index is exactly two.

## The canonical numerator relation

Retain \(P=[m]H\) and let \(H\) vary. Take the arc to \((0,0)\) in both slots. If \(m\) is even, \(P\) tends to \(O\), the first asymmetric factor has pole order two, and the first jet has a pole: the nonzero linear or higher term of \(P_{N_1}\) makes the reference jet at \((0,0)\) have pole order greater than one, whereas the numerator jet at \(O\) has order one and \(x_Hx_P\) has order zero. If \(m\) is odd, both points tend to \((0,0)\), so the asymmetric factor has pole order four from \(F_P^2\), and the jet factor tends to one (its error squared has pole order at most \(8N_1+2\), outweighed by the zero of \((x_Hx_P)^{2N_1+1}\)). The second pair has finite limits at \((0,0)-R\) and its \(m\)-multiple, which are non-torsion affine points with nonzero abscissa. Its limiting asymmetry and jet factors are polynomials in \(d\) of degree at most two and one, respectively, and constant coefficient one. Except for at most six values of \(d\) from the two slots, neither vanishes. Thus both \(W\) slots still have poles and the preceding proper specialization argument applies. The same obstruction to a rational recipe on a fixed isogeny chart persists after lifting the arc origin over a field unramified at a retained selected prime; there a lift under the fixed étale isogeny gives the required local arc.

This rules out a generic lift also on the canonical graph under the stated finite exclusions. Isolated arithmetic values of \(H\) and \(P\) are not ruled out.
