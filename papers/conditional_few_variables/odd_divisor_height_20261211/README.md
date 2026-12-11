# A quantitative bound for odd zeros on products of elliptic curves

This strengthens the [odd-zero theorem](../odd_divisors_elliptic_trace_20261211/README.md) with a numerical divisor inequality. It is unconditional. On the original twisted product, the inequality gives a height coefficient \(2/3\) for the sixth-power case. It does not assert that the same coefficient holds on an arbitrary isogenous surface, or that a full Diophantine receiver closes.

**Proposition.** Retain the hypotheses and notation of the odd-zero theorem, with \(A'\to A=E_1\times E_2\) a finite isogeny over an algebraically closed field of characteristic zero. Let \(N\ge4\) be even, \(f\in k(A')^\times\), \(L=(f)_\infty\), and \(R=(r)_\infty\) the *full* polar divisor of \(r\), with multiplicity two. Let \(D\) be the reduced sum of the prime divisors where \(f\) is a unit and \(f^N+r\) has positive odd order. Then
\[
  D-(N-4)L+2R \quad\text{is nef on }A'.
\]

## Proof on elliptic translates

Fix an elliptic subgroup of \(A'\) and a general translate \(T\). The translate misses the finitely many singular points and crossings of distinct relevant divisor components, and intersects all nonparallel components transversally. Indeed each such component maps nonconstantly and separably to the elliptic quotient by the subgroup, and only finitely many fibres are exceptional; a parallel component is avoided by a general translate. In particular on \(T\) the zeros of \(r\) are simple and its poles have order two. Write \(d_f=\deg(f|_T)\) and \(d_r=\deg(r|_T)\) as degrees of rational functions, with degree zero for nonzero constants. They are \(L\cdot T\) and \(R\cdot T\).

Put \(g=(f|_T)^N/(r|_T)\), and let \(s(g)\) be the number of its distinct zeros and poles. Starting from the sum of the separate contributions of \(f^N\) and \(1/r\), the provisional degree is \(N d_f+d_r\) and the provisional support has size at most \(2d_f+3d_r/2\). At each common support point the actual support size decreases by at least one, while the actual degree decreases by at most two: the loss at that point is
\[
 \bigl(N|v(f)|+|v(r)|-|Nv(f)-v(r)|\bigr)/2
 \le |v(r)|\le2 .
\]
This gives the useful cancellation estimate
\[
 \deg g-2s(g)\ \ge\ (N-4)d_f-2d_r .                         \tag{1}
\]
If \(g\) is constant then so are \(f|_T,r|_T\), since a nonconstant \(r|_T\) cannot be proportional to an \(N\)-th power with the indicated orders. The desired bound is then trivial.

Otherwise \(g:T\to\mathbb P^1\) has degree \(d_g\), and the combined ramification at \(0,\infty,-1\) is at most \(2d_g\) by Riemann–Hurwitz on the elliptic curve. If there are \(n\) distinct points in the fibre over \(-1\), this says \(3d_g-s(g)-n\le2d_g\), or \(n\ge d_g-s(g)\). For multiplicity \(j\ge1\) the indicator that \(j\) is odd is at least \(2-j\); therefore the number of odd points of that fibre is at least \(2n-d_g\). No point of the fibre lies at a zero or pole of \(r\), since \(Nv(f)\ne v(r)\) when \(v(r)=1,-2\). Also \(f\) is a unit there. By generic transversality the odd points contribute to \(D\cdot T\). Combining with (1) gives
\[
 D\cdot T\ \ge\ (N-4)L\cdot T-2R\cdot T .
\]

## From translates to the nef cone

Every divisor class on an abelian surface is nef if it has nonnegative degree on every elliptic subgroup, provided the surface is isogenous to a product of elliptic curves. To see it, pull the class back to a product by an isogeny. Nonnegative intersection on elliptic subgroups is preserved by the projection formula. In the nonisogenous case the numerical classes are the two fibre classes, and testing the fibres suffices. In the isogenous case further pull back to \(E\times E\). In the Rosati description for the product polarization a class is a rational symmetric matrix if \(\operatorname{End}^0(E)=\mathbb Q\), or a Hermitian matrix over the imaginary quadratic endomorphism field otherwise; nefness is positive semidefiniteness, the closure of the positive definite cone. Testing the image of \(E\to E^2\) for every nonzero vector of endomorphisms tests its quadratic form on the corresponding rational or quadratic-field directions. Those directions are dense in the applicable real or complex space. Thus the matrix is positive semidefinite. Nefness descends under a finite surjective morphism by the projection formula on curves. This proves the proposition.

## Height consequence on the original product

Suppose \(A'=A\) and impose the extra weight condition of the [ample version](../odd_divisors_elliptic_trace_20261211/README.md#an-ample-version). Then \(D\ne0\) is ample (it contains an ample component, and all other effective components are nef). Moreover its Néron–Severi class is divisible by two. All poles of \(f^N+r\) have even order, and any odd zero not counted in \(D\) lies on the irreducible zero divisor of \(r\); its class is \([R]=2[V+H]\). Taking the class of the principal divisor of \(f^N+r\) modulo two proves the assertion. Assume the data and points are over a number field or its algebraic closure, and identify the factors over a finite extension if they are isomorphic. Consider a cyclic ray \(Q_m=([m]P_1,[m]P_2)\) with vanishing canonical-height cross pairings for all homomorphisms between the two factors. This holds automatically in the nonisogenous case. It also holds for quadratic-twist pairs such as
\[
 E_1:\ y^2=x^3-(3-\sqrt2)^2x,\qquad
 E_2:\ y^2=x^3-(3+\sqrt2)^2x
\]
when \(P_i\) are defined over \(\mathbb Q(\sqrt2)\): the scaling isomorphism of the two curves is defined by a square root of \((3-\sqrt2)/(3+\sqrt2)=(3-\sqrt2)^2/7\). The involution changing the sign of that square root, fixing \(\mathbb Q(\sqrt2,i)\), negates the transported second point and fixes the first and all complex-multiplication endomorphisms. Galois invariance and bilinearity force the cross pairings to vanish.

Let \(\widehat h_B\) denote the symmetric canonical height of the numerical class of a divisor \(B\). The two diagonal degrees of \(D\) on the elliptic factors are positive even integers; those of \(R\) are both 2. Thus on this ray, with cross terms zero,
\[
  \widehat h_D(Q_m)\ge\widehat h_R(Q_m).
\]
Nefness of the proved class gives \(\widehat h_D+2\widehat h_R\ge(N-4)\widehat h_L\) there; a nef class has nonnegative canonical height by approximation by ample rational classes. Combining,
\[
  \widehat h_D(Q_m)\ \ge\ \frac{N-4}{3}\widehat h_L(Q_m).
\]
For \(N=6\) the coefficient is \(2/3\). For ordinary divisor heights the same inequality holds up to \(O(1+|m|)\) on the fixed ray, since translation to symmetric numerical classes changes only a constant and a linear height term from \(\operatorname{Pic}^0\). Away from indeterminacy, \(h(f(Q_m))\le h_L(Q_m)+O(1)\), by the two sections defining the rational map. No analogous uniform comparison of \(D\) with \(R\) on all isogenies is claimed: pullback can increase the polar fibre degrees, whereas ampleness alone only forces positive degree.

References: J. S. Milne, [*Abelian Varieties*](https://www.jmilne.org/math/CourseNotes/av.html), on the Néron–Severi group and Rosati involution; O. Debarre and G. Mongardi, [*Gushel–Mukai varieties with many symmetries and an explicit irrational Gushel–Mukai threefold*](https://perso.imj-prg.fr/wp-content/uploads/debarre-pub/66.pdf), for the matrix description of product polarizations; J. H. Silverman, [*The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6), on canonical heights.
