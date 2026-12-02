# Smaller finite algebras for unrestricted signed-slope models and torsion quotients

Continuation of [the reciprocal square-root labels](README.md) and [the direct-index mixed-pole construction](../direct_index_20261202/mixed_poles.md), 2 December 2026. All inherited arithmetic interfaces remain unchanged. The ordinary widths are still 19/21 for multiplication, 3 for the domain, and 7 for addition. The quotient has ambient equality width 5. We improve the finite algebra per branch, rather than claiming fewer ordinary variables or a numerically optimized determinant degree.

## 1. Injective signed slope: a rank-sixteen label algebra

Use \(K=\mathbb Q(\rho)\), \(a_0=3-\rho\), \(D=a_0^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\), \(x_R=x(R)\). In the preceding manuscript the signed slope \(k=y(A)/x(A)\) of \(A=[2n+1]R\) is shown to be injective. For its two ordinary rational components, use the single monic field polynomial
\[
 P_k(\alpha)=\alpha^4-\frac{k^2}{x_R}\alpha^2-\frac D{x_R^2}.
\]
It has nonzero constant term. At a \(K\)-valued root put \(x=x_R\alpha^2,\ y=kx\). The root equation gives \(x^2-k^2x-D=0\), hence \(x\ne0\) and \((x,y)\in E(K)\). The single field Kummer-coordinate criterion of [the preceding manuscript, §1](README.md) shows that the point is exactly in \(R+2E(K)\). Conversely every such point gives two roots \(\pm\alpha\). All roots giving a rational character recover the same point for the given signed slope. The reciprocal is a guarded rational function, not an ordinary coordinate.

Weil-restrict this single monic quartic using the invariant-basis prescription of [the direct-index manuscript, §5](../direct_index_20261202/README.md). Over the rational coefficient ring (with fixed nonzero rational constants inverted) its rank is \(4^2=16\). The old ordinate chart with the two rational norm roots had rank \(3^2\cdot2^2=36\) per label. Both have domain width three after adjoining the one rational-character selector.

For each of \(H,U_1,U_2,U_3\) use the ordinary two-component slope \(k_Q\), not the ordinary ordinate. The monic reciprocal-abscissa equation
\[
 f^2+\frac{k_Q^2}{D}f-\frac1D=0
\]
has rank \(2^2=4\) after Weil restriction. Its rational characters give \(f\ne0\) and the genuine point \((1/f,k_Q/f)\) on \(E(K)\). Conversely every point used in the prepared comparison with nonzero abscissa has such a chart. The old ordinary-ordinate cubic had rank nine. Retain every point, difference and logarithm guard from the old predicate. These guards are rational functions of actual points, so they transfer to the new charts by substitution without any new ordinary coordinate. Use the same monic terminal pole roots, including their original denominator scaling. The whole-character encoder or the selected-character guard is exactly the inherited encoder.

In particular the local index proof and the simultaneous physical-pole preparation use precisely the same points and rational functions, so the 19/21 bounds and saturation of the signed model are preserved. For addition one may instead use the direct group-law identity \(A_1+A_2=A_3+R\) as before, with its finite chord/tangent/identity branches. Named constants are the slopes of \(R,3R\). All code conversions and guard choices have finite algebraic descriptions; no new ordinary witness is required for a root.

## 2. A rank-eight label algebra for a two-to-one torsion quotient

There is a genuinely cheaper **unrestricted finite label chart** for an interpretation. Let \(T_a=(a_0,0)\), and let
\[
 \mathcal D=\{[2n+1]R+\epsilon T_a:n\in\mathbb Z,\ \epsilon\in\{0,1\}\}.
\]
A representative is the two rational components of the slope \(k=y/x\) of a point in \(\mathcal D\). Its interpreted integer is \(n\), regardless of the choice of \(\epsilon\).

Given a proposed slope \(k\), adjoin a field root \(x\) of \(x^2-k^2x-D=0\) and a rational root \(b\) of
\[
 b^2=-\operatorname{Nm}_{K/\mathbb Q}(x-a_0),\qquad b\ne0.
\]
Use the guard \(b\ne0\), not a new inverse variable. The abscissa is nonzero by the quadratic's constant term, and \(y=kx\) gives a curve point. The norm Kummer table in [mixed poles, §1](../direct_index_20261202/mixed_poles.md) proves the characterization:
* the regularized second coordinate has norm class \(-1\) on exactly the two classes \(R+2E(K)\) and \(R+T_a+2E(K)\);
* \(b\ne0\) excludes \(x=a_0\); the other finite two-torsion points cannot pass the negative norm condition.

Thus the allowed rational characters give precisely \(\mathcal D\). The point-prefix algebra has rank \(2^2\cdot2=8\), and the domain width remains three. For every actual slope from \(\mathcal D\), exactly one abscissa is allowed: the two abscissas are \(x,-D/x\) and the corresponding points are \(A,-A+(0,0)\). The latter is in one of the classes \(R+(0,0)+2E(K)\) or \(R+T_a+(0,0)+2E(K)\), which fail the second norm condition. These classes are distinct by the retained rank-one group description. The two slopes for each \(n\) (from the two torsion translates) are distinct: coincidence would force the same point by uniqueness, or the relation \(A+T_a=-A+(0,0)\), incompatible with the nonzero free index \(2n+1\). Hence there are exactly two representatives per integer and no collision between integer classes.

For the comparison predicates **enumerate** the two branches \(A\) and \(A+T_a\) independently at each decoded point. These are rational group translations (all relevant points have nonzero free index; in particular \(x-a_0\ne0\)). Both branches preserve its free index, and one is precisely the canonical point \([2n+1]R\). There is no need to test which is canonical: local soundness only uses that free index and applies to either point whenever the required formal-slot guards hold. For completeness choose the canonical branch for every representative and use the old prepared witnesses. The height bound and positive aggregate also apply to any chosen finite point. Thus every pair or triple of representatives of true classes has a lift, and no triple of false classes has a lift. Unlike using only one of the two allowed slopes, this is a saturated quotient.

Equality on the domain is \(A_1-A_2\in\{O,T_a\}\); addition is \(A_1+A_2-A_3-R\in\{O,T_a\}\). These fixed group identities use the finite branch method of the preceding unrestricted constructions. After guarding the formulas, exact coordinate equalities can be imposed by a monic finite square root of the negative sum of squares of the rational component differences. In each branch a rational character exists only when every equality holds. Identity/tangent cases are included by the ordinary group-law branches. One joint selector suffices for the domain, equality, addition or multiplication predicate. In particular ambient equality width is five, addition seven, and multiplication 19/21. One may name either of the two slopes of the zero class and either of the two of the one class. For translation the original free input and all gate representatives are preserved; the previous quotient translation bounds apply, since only finite label stages and finite branches have changed.

## 3. Finite-rank census and what it proves

For a fixed marker-menu branch of the direct-index multiplication predicate (and fixed label-translate branch in the quotient), the point prefix consists of three independent label stages and four auxiliary point stages. The first two mixed physical poles contribute three rational quadratic stages, rank \(8\); the specified third independent pole contributes one additional rational quadratic stage, rank \(2\). No extra finite stage is needed for an inequation: use the existing selected-character guard. Consequently the following ranks are exact *free-module ranks per such branch*, before application of the rational-character encoder. They are not counts of rational characters.

| Chart | Rank per label | Rank per private point | Point-prefix rank | Two-contact rank | Three-contact rank |
|---|---:|---:|---:|---:|---:|
| Previous signed ordinate/norm chart | 36 | 9 | 306110016 | 2448880128 | 4897760256 |
| New injective slope chart | 16 | 4 | 1048576 | 8388608 | 16777216 |
| New slope/torsion quotient | 8 | 4 | 131072 | 1048576 | 2097152 |

The quotient uses up to eight extra fixed branches to choose the three canonical translates. Thus it has smaller per-branch multiplication algebra even than the new injective chart, but the complete polynomial is a product over branches, so the rank ratio alone is **not** a bound on the ratio of their final degrees. For the independent-pole alternatives multiply the point-prefix rank by \(2^2\) or \(2^3\), respectively. For arbitrary \(k\) label inputs in the earlier direct polynomial translation, the signed slope and private slope charts likewise replace the factors \(36^k9^{k+1}\) by \(16^k4^{k+1}\), or \(8^k4^{k+1}\) per branch in the quotient. Fixed group-word and other extra finite stages, when present in a different translation, must of course be counted separately.

These are explicit smaller presentations of the unrestricted relations under the same retained assumptions, not a strict ordinary-width improvement or a proof of a minimum. The exact numerical determinant-degree bounds would require an additional weighted guard-and-separator audit. The 129/144-degree-four record uses the distinct quadratic root-sign quotient of the preceding manuscript; these finite-stage reductions are not asserted quartic.

References: [mixed-pole direct-index proof](../direct_index_20261202/mixed_poles.md), [one-field Kummer criterion and quadratic model](README.md), [rational-character finite algebra encoder](../../undecidability/papers/joint_finite_algebra_encoder.tex), and Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Chapter X, §4 (two-isogeny descent). The inherited rank-one description, modular/contact-height and simultaneous prime-preparation hypotheses, and the pole-realization premises are not independently proved here.
