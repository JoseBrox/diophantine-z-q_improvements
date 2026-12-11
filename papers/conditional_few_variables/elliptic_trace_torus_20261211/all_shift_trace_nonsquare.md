# An even power plus two elliptic abscissae is not a square

Let \(k\) be algebraically closed of characteristic zero, let \(E_1,E_2\) be elliptic curves with Weierstrass abscissae \(x_1,x_2\), and put \(R=\alpha x_1+\beta x_2+c\) with \(\alpha\beta\ne0\). Pull this function back along any finite isogeny (or translated isogeny) from an abelian surface \(A'\) onto \(E_1\times E_2\). For every \(n\ge2\) and every \(f\in k(A')\), the function \(f^{2n}+R\) is not a square.

This statement, unlike the [odd-zero-with-unit-input theorem](../odd_divisors_elliptic_trace_20261211/README.md), allows coincident finite branch values. It only asserts the failure of an exact square identity and does not specify the divisor detecting it. The threshold is sharp: \(f=(R-1)/2\) gives \(f^2+R=((R+1)/2)^2\).

## The cyclic cover

Translation is absorbed in the domain, so use an isogeny. Write \(V,H\) for the reduced inverse images of the two elliptic polar fibres and \(Z\) for the zero divisor. At a finite regular point the zero divisor is the fibre product of the two abscissa maps; it is generically reduced since both maps are separable. Its only possible finite singularities are simultaneous ramification points. In local parameters the equation there is a sum of two nondegenerate quadratic terms in separate variables (with higher order terms), an ordinary node. This remains true under the étale isogeny, and does not require \(Z\) to be irreducible.

At a polar corner with local parameters \(u,v\) from the two factors, the numerator over \(u^2v^2\) starts with \(a v^2+b u^2\), \(ab\ne0\). Its two tangent directions differ from the polar axes. Blow up these corners and also the finite nodes. On the resulting smooth surface \(B\), with total corner exceptional divisor \(Q\) and total finite-node exceptional divisor \(J\), the divisor is
\[
  \operatorname{div}_B R=Z'-2(V'+H'+Q)+2J
\]
with simple normal crossing support. The finite node blowups have positive exceptional coefficient two; each corner blowup has exceptional pole order two.

Normalize \(B\) in \(w^{2n}=R\). The cover is connected by the order-one valuation of any component of \(Z'\). For \(1\le j<2n\), the weight-\(j\) eigensheaf of its direct image is
\[
  \mathcal O_B(-m_j(V'+H'+Q)+\lfloor j/n\rfloor J),
  \qquad m_j=\lceil j/n\rceil\in\{1,2\}.
\]
Indeed the local condition on \(a w^j\) to be regular above a divisor of multiplicity \(h\) in \(R\) is \(\operatorname{ord}(a)+jh/(2n)\ge0\). The \(\lfloor j/n\rfloor J\) factor is zero or one and does not change cohomology on pushing through the finite-node blowups: for an exceptional curve \(E\), the quotient \(\mathcal O(E)/\mathcal O\) is \(\mathcal O_E(-1)\), with no cohomology. The normalized cyclic cover of this normal-crossing divisor has quotient singularities, hence rational singularities; for the cyclic-cover construction see [Esnault–Viehweg, *Lectures on Vanishing Theorems*](https://page.mi.fu-berlin.de/esnault/books/esvibuch.pdf), §3.

After the finite-node blowups have been pushed down, write \(\pi\) for the corner blowup. The eigensheaf is \(\pi^*\mathcal O_{A'}(-m_j(V+H))\otimes\mathcal O(m_jQ)\). Its \(H^1\) vanishes: dualize using \(K=Q\). For \(m_j=1\) this is ample vanishing on \(A'\); for \(m_j=2\) push down the dual to \(\mathcal O_{A'}(2V+2H)\otimes I_{V\cap H}\) and use the Koszul sequence
\[
 0\longrightarrow\mathcal O(V+H)\longrightarrow
 \mathcal O(V+2H)\oplus\mathcal O(2V+H)\longrightarrow
 \mathcal O(2V+2H)\otimes I_{V\cap H}\longrightarrow0.
\]
There are no higher direct images in this pushdown; the restriction of \(\mathcal O(-Q)\) to each exceptional fibre is \(\mathcal O(1)\). The bundles in the Koszul sequence before the ideal-sheaf term are ample, being pullbacks of sums of positive divisors on the two elliptic factors. The trivial eigensheaf contributes irregularity two. Thus on a smooth resolution all regular one-forms are pulled back from \(A'\) and are deck-invariant, by Hodge symmetry (or spreading to \(\mathbb C\)).

## The contradictory differential

If \(f=0\), the order-one zero already shows that \(R\) is not a square. Otherwise write \(W^2=f^{2n}+R\). On the cover, let \(x=f/w\), \(y=W/w^n\). They satisfy \(y^2=x^{2n}+1\), defining a nonconstant rational map to its smooth curve of genus \(n-1\); \(x\ne0\) transforms by a nontrivial deck weight. A rational map from a smooth surface to a positive-genus curve extends, since every exceptional rational curve on a resolution is contracted. Pull back the nonzero regular differential \(dx/y\). Under \(w\mapsto\zeta w\) it has character \(\zeta^{n-1}\ne1\) for a primitive \(2n\)-th root \(\zeta\). This contradicts invariance and proves the theorem.

## Ampleness of an odd divisor

Suppose also that \(\alpha/\beta\) avoids the finitely many cancellations of the leading double poles when the elliptic factors are identified by an origin-preserving isomorphism. If the factors are not isomorphic there is no extra condition. Then \(f^{2n}+R\) has an ample prime divisor of positive odd order.

Indeed, if all its divisor orders were even, half its principal divisor would be a two-torsion line bundle, in \(\operatorname{Pic}^0(A')\) since the Néron–Severi group has no torsion. Pullback by multiplication by two trivializes this line bundle, making the function square up to a constant, contrary to the theorem on that isogeny. All its poles have even order since the \(2n\)-fold poles of \(f\) cannot tie the double poles of \(R\). Thus there is an odd zero component \(T\). If \(T\) were a translate of an elliptic subgroup, the restricted trace would retain a pole of order two. To see this, the two nonconstant projections of \(T\) are translated isogenies. If their polar fibres differ, a double pole survives; if they coincide, translation identifies their kernels and the quotient maps differ by an origin-preserving isomorphism, so the stipulated leading coefficients do not cancel. A constant projection causes no cancellation either. Generically \(f\) and \(R\) are regular along \(T\), so their restrictions would satisfy \(R|_T=-(f|_T)^{2n}\), impossible in the presence of a double pole. Hence \(T\) is not an elliptic translate. An irreducible curve on an abelian surface is nef, and if it is not an elliptic translate then its self-intersection is positive, so it is ample. This argument does not assert that \(f\) is a unit at the generic point of \(T\).
