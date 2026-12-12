# A uniform conditional height bound on ramified elliptic double covers

Let \(E/\mathbf Q\) be an elliptic curve, \(S/\mathbf Q\) an integral projective variety, and \(U\subset E\times S\) an open with a morphism \(D:U\to\mathbf G_m\). Use nonnegative logarithmic ample heights \(h_E,h_S\). If \(U_s\) is nonempty, \(D_s\) denotes the induced rational function on \(E\). Say \(D_s\) is ramified if its geometric divisor has at least one odd multiplicity; equivalently the normalization of \(E\) in the quadratic algebra given by \(z^2=D_s\) branches. For \(a\in\mathbf Q^\times\), write
\[
 R_2(a)=\sum_{v_p(a)\ {\rm odd}}\log p.
\]

**Theorem.** Assume the empty-boundary, degree-at-most-two form of Vojta's conjecture for smooth projective varieties over \(\mathbf Q\) in dimensions at most \(1+\dim S\). There is a constant \(C\), depending on the fixed family and heights, such that for every \((P,s)\in U(\mathbf Q)\) with \(D_s\) ramified,
\[
 h_E(P)\le C\bigl(1+h_S(s)+R_2(D(P,s))\bigr).
\]
There is no exceptional set of points in the stated ramified locus. No effectivity of \(C\) is asserted.

## Proof

Use induction on \(\dim S\). On any closed integral subvariety \(T\subset S\) use the restriction of the same ample height, the open \(U_T=U\cap(E\times T)\), and the restriction of \(D\) there. If \(U_T\) is empty it contributes no points; otherwise it is dense in \(E\times T\), since \(E\) is geometrically integral. This convention avoids evaluating a rational formula that is identically zero over zero on a removed subvariety.

**Generically unramified case.** If the generic quadratic algebra is unramified, its normalization over the generic copy of \(E\) is a finite étale cover of rank two, possibly split. Spread it and its identification with \(z^2=D\) over \(U\) to a dense open in \(S\). This is finite-presentation descent for the cover and its isomorphism on \(U\); the latter descends by quasi-compactness. On every fibre of that base open that meets \(U\), the descended cover is finite étale on the whole elliptic curve and is the prescribed quadratic algebra over the nonempty \(U_s\). Thus those fibres are unramified. The remaining base is a finite union of closed subvarieties of smaller dimension, so induction gives the bound wherever needed.

**Generically ramified case.** Over the smooth locus of \(S\), the chart \(z^2=D\) over \(U\) is smooth and finite étale over \(U\). Take a smooth projective model \(Y\) of the cover with a generically finite morphism \(\pi:Y\to E\times S\) that includes this chart (resolve the normalization and preserve its smooth open). The complement of the chart has proper image. The generic curve fibre of \(Y\to S\) is the smooth ramified double cover of \(E_{\mathbf Q(S)}\). Its genus is at least two by Riemann–Hurwitz: the degree of the reduced odd part of a principal divisor is even and is nonzero.

Let \(H_E,H_S\) be ample divisors giving the chosen heights and let \(\pi_E,\pi_S\) denote the two projections from \(Y\). On the generic curve the divisor \(K_Y-\epsilon\pi_E^*H_E\) has positive degree for sufficiently small rational \(\epsilon>0\). A positive multiple has a nonzero section on that curve. Viewed as a rational section on \(Y\), its remaining poles are vertical over \(S\); they can be cleared by adding the pullback of a sufficiently ample effective divisor on \(S\) containing their images with sufficient multiplicity. Therefore off the support of a fixed effective divisor,
\[
 h_{K_Y}(Q)\ \ge\ \epsilon h_E(\pi_E Q)-c_1 h_S(\pi_S Q)-O(1).
\]
Also \(\pi_E^*H_E+\pi_S^*H_S\) is big, since \(\pi\) is generically finite. Subtracting any fixed ample divisor \(H_Y\) from a sufficiently large multiple of that big divisor still leaves a big divisor. Taking an effective positive multiple gives, off a further fixed proper subset,
\[
 h_{H_Y}(Q)\ \le\ c_2\bigl(h_E(\pi_E Q)+h_S(\pi_S Q)\bigr)+O(1).
\]

A rational pair in the chart lifts by adjoining a square root of \(D(P,s)\); its lift \(Q\) has degree at most two and normalized logarithmic discriminant at most \(\tfrac12 R_2(D(P,s))+O(1)\). Indeed the squarefree signed integer representing the squareclass gives the quadratic discriminant up to a factor dividing four. Vojta on \(Y\), in the form \(h_{K_Y}\le d_{\mathbf Q}+\eta h_{H_Y}+O(1)\) outside a proper closed subset, now bounds \(h_E(P)\) as claimed off a proper closed subset \(Z\subset E\times S\). Choose \(\eta c_2<\epsilon/2\) and project all excluded loci using the proper morphism \(\pi\). Their images are proper by dimension since \(\pi\) is generically finite.

**Projected exceptions.** Consider each closed integral component \(W\) left in \(Z\), with image \(T\subset S\). If \(W\to T\) is generically finite, then \(h_E(P)\ll 1+h_S(s)\) on a dense open of \(W\). For example, on a projective resolution of \(W\), the pullback of \(H_S|_T\) is big, so a multiple of it dominates the pullback of \(H_E\) away from an effective divisor; restrict to the open where the resolution is an isomorphism. The complement is handled by the same argument on its proper components. If \(W\to T\) is not generically finite, then \(\dim T\le\dim W-1<\dim S\), so use the outer induction for \(E\times T\) with the restricted score. The hypotheses at the rational pair, including ramification of \(D_s\), remain exactly the same. Both descents terminate. When \(S\) is a point, the projected exceptions are finite, so this also establishes the base case.

## Application to a variable elliptic shift

Take \(S=E_B\times\mathbf P^1_X\) for a second elliptic curve \(E_B\), so the required Vojta dimension is at most three. Suppose every prime of odd valuation of \(D(P,(B,X))\), outside a fixed finite set, is a denominator prime of \(x([k]B)\) for one of finitely many fixed nonzero integers \(k\); assume the named points are not at infinity. Then \(R_2(D)\ll h_{E_B}(B)+1\). This follows by bounding the product of those primes by the product of the reduced denominators and using \(h(x([k]B))\ll_k h_{E_B}(B)+1\). For all ramified specializations,
\[
 h_E(P)\ll 1+h_{E_B}(B)+h(X).
\]
In particular, on fixed cyclic subgroups \(P=[a]R_A,\ B=[b]R_B\) with nontorsion generators, canonical witnesses \(a=mb\), \(X=m\in\mathbf Z\), \(b\ne0\) have uniformly bounded \(|m|\). Canonical heights grow quadratically in the indices, so \(m^2b^2\ll 1+b^2+\log\max(1,|m|)\).

If the generic score is ramified, it is ramified throughout some dense open of \(S\): spread the odd branch points after a finite extension of the generic field and shrink so their reduced horizontal support and odd multiplicities persist. A proper closed subset of \(E_B\times\mathbf P^1_X\) allows only finitely many rational points with integer \(X\) outside finitely many fixed \(X\)- or \(B\)-values. Indeed, each image curve with both projections nonconstant has normalized genus at least one by the map to \(E_B\); removing the poles of \(X\) and applying Siegel's theorem gives finitely many rational points with \(X\) integral. One can use the finite map to the \(X\)-line to see integrality of affine coordinates outside fixed primes. Singular points add only a finite set; likewise, rational points on a non-geometrically-integral component lie in intersections of distinct conjugate components.

Consequently this intrinsic denominator support cannot realize canonical witnesses with \(|m|\) and \(|b|\) arbitrarily large simultaneously. The bound does not apply to a design that supplies independent odd prime support, or arranges an unramified score on its canonical base. It is not a bound on the number of variables of a general Diophantine definition.

## References

* P. Vojta, [*A more general abc conjecture*, Conjecture 2.3](https://arxiv.org/abs/math/9806171), specialized here to empty boundary and degree bound two.
* The Stacks Project, [*Limits and morphisms of finite presentation*](https://stacks.math.columbia.edu/tag/01ZB), for descent of the finite étale model and the isomorphism on the open chart.
* M. Hindry and J. H. Silverman, [*Diophantine Geometry: An Introduction*, Theorem D.9.1](https://doi.org/10.1007/978-1-4612-1210-2), for Siegel's integral-point theorem.
