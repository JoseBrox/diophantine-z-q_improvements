# Why the auxiliary square label cannot simply be dropped

Research checkpoint, 2 December 2026. This note concerns the [two-selective-numerator construction](README.md), in which the fourth label is the code of \(k=(n_1+n_2)^2\). It establishes three scoped obstructions, not a lower bound for arbitrary Diophantine interpretations. No new arithmetic conjecture is assumed. The 19/21-variable primary records are unchanged.

## 1. Two affine index combinations cannot define multiplication without an auxiliary label

Write \(x,y,z\) for the three represented integer indices and
\[
 V=\{(x,y,z):z=xy\}.
\]
Suppose a proposed replacement uses finitely many branches. Within a branch it uses polynomial equalities of the form \(F(L_1,L_2)=0\), where each \(L_i\) is a fixed affine-linear combination of \(x,y,z\); the pair and the polynomial may vary between equalities. Allow arbitrary additional polynomial **nonvanishing** guards, but no other equalities, auxiliary index, or nonalgebraic integer predicates.

**Lemma.** Every such equality that holds identically on \(V\) is an identity on the ambient three-space.

Indeed write \(L_i=a_ix+b_iy+c_iz+d_i\). On \(V\), the Jacobian determinant of \((L_1,L_2)\) in \(x,y\) is
\[
 (a_1b_2-a_2b_1)+(a_1c_2-a_2c_1)x+(c_1b_2-c_2b_1)y.
\]
If the two linear coefficient rows are independent, this is a nonzero polynomial. In characteristic zero the two restricted forms are algebraically independent, so \(F\) must vanish identically on the entire two-dimensional affine target. If the rows have rank one, the restrictions have dense image in the same affine line as the ambient image: a nonconstant affine form cannot become constant on \(z=xy\), by independence of \(1,x,y,xy\). Rank zero is immediate. This proves the lemma, including dependent forms and zero coefficients.

**Proposition.** The stated finite-branch system cannot define multiplication on \(\mathbb Z^3\).

Discard branches having a guard identically zero on \(V\); they cannot accept any true triple. If every remaining branch has some equality not identically zero on \(V\), take one such equality per branch. The product of their restrictions is a nonzero polynomial in \(x,y\), but would vanish on all \(\mathbb Z^2\), a contradiction. Hence some remaining branch has all equalities identically zero on \(V\). The lemma makes every equality in that branch an ambient identity. Its nonvanishing guards cut out a nonempty Zariski-open subset of affine three-space, since they are nonzero on \(V\). That open subset contains an integer triple off \(V\): multiply their guard polynomials by \(z-xy\) and use Zariski density of \(\mathbb Z^3\). The branch therefore admits a false triple.

This rules out replacing the auxiliary square label by finitely many fixed group-word labels in the existing strategy of forcing exact polynomial residuals in at most two recovered indices per contact family. Fixed group words give affine-linear free indices. It does not cover nonlinear tests that genuinely couple the families, or guards that themselves impose arithmetic conditions beyond polynomial nonvanishing.

## 2. Finite algebra over the three original labels and one scalar cannot recover the square-label point

Let \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a=3-\rho\), \(E:y^2=x^3-a^2x\), and \(R=(1+\rho,2\rho)\). Retain non-torsion of \(R\). Write \(A(n)=[sn+1]R\), for the fixed \(s=2\) or \(4\) used in the model or canonical quotient lifts.

**Proposition.** The true quadruples
\[
 \big(A(x),A(y),A(xy),A((x+y)^2)\big),\qquad (x,y)\in\mathbb Z^2,
\]
viewed as rational points of \((\operatorname{Res}_{K/\mathbb Q}E)^4\), are Zariski dense in that eight-dimensional abelian variety, even after extending scalars to an algebraic closure.

**Proof.** Over a number field containing \(K(i,\sqrt a,\sqrt{\bar a})\), the two conjugate curves are pointed-isomorphic to \(E_0:Y^2=X^3-X\). Let \(R_1,R_2\) be the respective images of \(R,\bar R\). They are independent modulo torsion over \(\operatorname{End}(E_0)=\mathbb Z[i]\), as proved in [v27, §2](../../papers/trace_heights/weighted_trace_20261114_v27.tex): \(a,\bar a\) have independent squareclasses over \(K(i)\); the corresponding sign-change automorphisms isolate the two generators. Both are non-torsion.

Put \(f_1=x,f_2=y,f_3=xy,f_4=(x+y)^2\). After scalar extension and rearrangement of the factors, the quadruples become
\[
 \big(([sf_j+1]R_1)_{j=1}^4,([sf_j+1]R_2)_{j=1}^4\big)
\]
in \(E_0^8\). They lie in a fixed finitely generated subgroup of \(E_0^8\) over that number field. The established Mordell--Lang theorem for abelian varieties in characteristic zero (Faltings) implies that their Zariski closure is a finite union of translates of abelian subvarieties.

If this closure were proper, each translate would be contained in a fiber of some nonzero homomorphism \(E_0^8\to E_0\). Indeed, by Poincaré complete reducibility, the quotient by a proper abelian subvariety of \(E_0^8\) is positive-dimensional and isogenous to a power of \(E_0\), so admits a nonzero homomorphism to \(E_0\). Such a homomorphism has coefficient vectors \(\alpha,\beta\in\mathbb Z[i]^4\), not both zero. Take one grid point \((x_0,y_0)\) in the given translate if it contains any. Subtracting its image from any other grid point in that translate and using the independence of \(R_1,R_2\) yields
\[
 \sum_j\alpha_j(f_j(x,y)-f_j(x_0,y_0))=0,\qquad
 \sum_j\beta_j(f_j(x,y)-f_j(x_0,y_0))=0.
\]
At least one is a nonzero polynomial: \(1,x,y,xy,(x+y)^2\) are linearly independent over \(\mathbb Q(i)\), by comparison of the coefficients of \(x^2,y^2,xy,x,y,1\). Each proper translate thus imposes a nonzero polynomial on the grid. A finite union cannot cover the grid, as shown by multiplying the nonzero polynomials. This contradicts properness. \(\square\)

**Corollary (one-scalar finite-stage obstruction).** No fixed finite algebraic decoder, even with arbitrary finite degree, can recover \(A((x+y)^2)\) on every true triple from the three label points and at most one extra ordinary rational scalar. Here a decoder means a finite union of guarded finite-root towers or, more generally, algebraic correspondences quasi-finite over their input data, with rational functions of the input and the finite roots supplying the output point. This includes the one-selector encoding of rational characters of a finite free algebra; that selector does not increase the dimension of the recoverable point locus.

The input space has dimension at most \(6+1=7\). Every such correspondence and its image in the eight-dimensional quadruple space have dimension at most seven. A finite union of the image closures cannot contain the dense set just proved. The same applies when the inputs are finite algebraic codes for the three points and when the recovered square-label point is allowed a finite set of torsion translates (translate the finitely many proper image closures back). Thus the extra point's two ordinary coordinates cannot simply be compressed to one, or zero, by finite algebra over the original label data alone. This is a geometric obstruction to a specific kind of compression, not to arbitrary existential rational relations with other free witnesses.

In particular this argument does **not** apply if the finite stages also depend on the independent reference, numerator, slope, or pole coordinates. These have additional algebraic dimensions and might supply the missing information. Using them would require a new completeness argument as well as a fresh height argument.

## 3. Fixed words in the comparison witnesses and CRT-only scalar replacements

There is a further restriction on a particularly simple attempt to use the other witness points. Suppose the auxiliary square point is a fixed group word in \(A(x),A(y),A(z),H,U_1,U_2,R\), with a possible fixed torsion translate. In the existing selective construction \(H,U_1,U_2\) all reduce to the identity at the **primary** slot of every selected prime. For a fixed true triple, reduction of the word would require
\[
 [s(x+y)^2+1-c-\textstyle\sum_i a_i(sn_i+1)]R+T
\]
to reduce to the identity at every such prime, with fixed integers \(c,a_i\) from the word and a two-torsion point \(T\). If its free index is nonzero this fixed non-torsion point has identity reduction at only finitely many good primes (its abscissa has a fixed rational-field denominator). The nonlinear polynomial in the displayed free index is not identically zero on \(z=xy\). For any finite menu of words there is a true integer triple for which all these free indices are nonzero, by the grid argument in §1. The original completeness preparation permits arbitrary finite prime avoidance; after avoiding those finitely many primes no menu word can yield the required square label. Hence such a menu cannot retain the existing *arbitrary-avoidance canonical preparation*. This does not rule out a different comparison scheme with correlated contacts and witnesses.

Replacing the square label by an unconstrained rational scalar also loses the height mechanism, even if the scalar is required to be an integer. In the abstract disjoint-family congruence system, take any false triple and coprime family moduli \(M_+,M_-\). The two congruences
\[
 k\equiv(x+y)^2\bmod M_+^4,\qquad
 k\equiv(x-y)^2+4z\bmod M_-^4
\]
always have an integer solution by CRT, with \(0\le k<(M_+M_-)^4\). Its logarithmic height is at most \(4\log(M_+M_-)\) (or zero when \(k=0\)). Such a bound is far too weak to reproduce the original proof's polynomial bound on the **absolute integer** residual. This is a counterexample to the congruence-only inference, not a constructed false rational zero of the full pole system.

## 4. Consequence and references

The selective square reduction is still a valid two-physical-numerator construction at width 19/21, but the auxiliary label has not been eliminated. A genuinely new coupling of the families, a non-finite arithmetic encoding of the scalar with sufficiently strong index control, or sharing an independent ordinary witness is needed for a strict width saving. None of the propositions is a universal lower bound on model dimension, degree, or width.

References: G. Faltings, *The general case of S. Lang's conjecture*, in **Barsotti Symposium in Algebraic Geometry**, Perspectives in Mathematics 15, Academic Press (1994), 175–182, [DOI](https://doi.org/10.1016/B978-0-12-197270-7.50012-7) (Mordell--Lang for abelian varieties over number fields); the conjugate-generator calculation and complete reducibility application in [v27](../../papers/trace_heights/weighted_trace_20261114_v27.tex); the exact finite-stage encoding convention in the [joint finite algebra encoder](../../undecidability/papers/joint_finite_algebra_encoder.tex).
