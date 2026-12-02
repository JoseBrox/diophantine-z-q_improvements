# Reciprocal square-root labels: 129/144-variable quartic models and interpretations

Continuation of [the variable-difference construction](../variable_difference_20261202/README.md), under its retained rank-one, modular contact-height, aggregate-height, compatible prime-pattern/CRT/recurrence, and BB-native-pole premises. The general quartic widths improve from 134/149 to **129/144**. The domain width drops from eight to six, and the complete addition graph from 47 to 41. The same multiplication widths are attained by a genuine two-to-one quotient interpretation. The auxiliary polarization label is not eliminated by this change; the unrestricted widths remain 19/21.

## 1. One field square class suffices for the canonical odd coset

Use \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a_0=3-\rho\), \(D=a_0^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\), and \(x_R=1+\rho\). Retain \(E(K)=\mathbb Z R+E[2](K)\).

The single regularized x-coordinate Kummer map \(E(K)\to K^\times/K^{\times2}\) is a group homomorphism, with the value at \(O\) equal to 1 and at \((0,0)\) equal to \(-D\). This is the usual two-isogeny descent map for a Weierstrass equation with a rational two-torsion root (see Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Chapter X, §4). Its values on the three independent generators of \(E(K)/2E(K)\), namely \(R,(0,0),(a_0,0)\), have classes
\[
 [x_R],\quad[-1],\quad[a_0].
\]
They are independent: the rational norms of \(x_R,-1,a_0\) have classes \(-1,1,7\), respectively. A relation in the field squareclasses first forces the exponents on \(x_R,a_0\) to vanish, by taking norms and using independence of \(-1,7\) in \(\mathbb Q^\times/\mathbb Q^{\times2}\). The remaining class \(-1\) is nonsquare in the real field \(K\). Thus this one Kummer coordinate is injective on the eight classes. In particular a finite nonzero-abscissa point is in \(R+2E(K)\) if and only if its abscissa belongs to \(x_R K^{\times2}\). No separate second norm certificate is required.

For each label use three fields \(\alpha,\beta,k\) with
\[
 \alpha\beta=1,\qquad
 k^2=x_R\alpha^2-\frac D{x_R}\beta^2.
\]
Write \(a=x_R\alpha^2,\ d=(D/x_R)\beta^2\), both as quadratic expressions, not extra field registers. Then \(ad=D,\ k^2=a-d\), and \(A=(a,ak)\) is a finite point of the canonical odd coset. Conversely every such point admits exactly the two choices \((\alpha,\beta)\) and \((-\alpha,-\beta)\). All rows are quadratic, and the label chart has only **six** rational coordinates instead of eight. This change uses a field square class, not an assertion that a rational norm square alone fixes the full Kummer class.

### Injective and quotient codes

For the injective model take just the two components of \(k=y(A)/x(A)\), where \(A=[2n+1]R\) represents \(n\in\mathbb Z\). For a fixed slope, the abscissas are the two roots of \(a^2-k^2a-D=0\), namely \(a,-D/a\); the corresponding points are \(A,-A+(0,0)\). Only the first can lie in the same canonical odd coset, since the nonzero two-torsion translate changes its Kummer class. These two abscissas are distinct (their equality would imply \(a^2=-D\) in a real field). Thus the signed slope code is injective, including the code of zero.

For a genuine quotient take the three free components \((\alpha_0,\alpha_1,k_1)\). As proved by the dyadic calculation in [the compressed model manuscript](../compression_20261202/README.md), on this odd coset \(v_\rho(a)=0,\ v_\rho(k)=3\), where \(v_\rho(\rho)=1\). Hence \(k_1\ne0\): a nonzero rational has even valuation. A fixed abscissa determines its two opposite slopes, and \(k_1\) distinguishes their signs. The two choices of sign for the nonzero field root \(\alpha\) are the two representatives of the same integer. Ambient equality is equality of \(\alpha^2\) and \(k_1\), together with a domain check for the first tuple; the second then has a valid lift obtained by changing the sign of \(\alpha,\beta\). This uses nine coordinates. The model omits equality from its primary metric (an ambient equality test, if desired, uses eight coordinates).

Both codes use canonical points, not torsion-translated comparison points. Every quotient sign permits the same canonical point, so all arithmetic witnesses are saturated in the quotient. Named constants come from \(R,3R\). In particular no additional torsion-corrected alternate field is necessary.

## 2. Multiplication and the actual contact census

Retain the complete variable-difference chart:
\[
 u_iw_i=x_R\alpha_i^2,\qquad
 v_i(v_i-u_i-w_i-2k_i)=(D/x_R)\beta_i^2 .
\]
The two right sides are exactly \(a_i,d_i\) of the previous chart, so all rows remain quadratic. The recovered numerator abscissas are \(w_iv_i,u_iv_i\), the slopes are \(v_i-k_i-u_i,w_i-v_i+k_i\), and their difference is \(A_i\). The three fields \(u_i,w_i,v_i\) are nonzero. The shared reciprocal field, two reciprocal fractions, comparison fields, scaled target residual, shared norm gate and scaled native poles are literally the previous circuit.

There is an important count adjustment: the aggregate abscissas are now quadratic expressions. They cannot be inlined into the contact square row. Instead store
\[
 t_0=\lambda,\quad
 t_1=\lambda+U+C,\qquad
 U+\rho V=\sum_{i=1}^3(x_R\alpha_i^2+a_0)+20,
\]
with one new scalar \(t_1\); \(U,V\) themselves are expressions. For the specified route store
\[
 t_2=2t_1-t_0+10+V .
\]
This is one new quadratic row, replacing the former \(V^2\) register and affine contact argument. Consequently the second and third contact arguments are ordinary scalars wherever their squares are used. No cubic or quartic residual is squared in the compiler.

Both embeddings of the aggregate are at least 20 on every actual curve tuple (each real abscissa satisfies \(x\ge-a_0\) in that embedding). Hence \(U\ge20\) and \(|V|\le U/\sqrt2\). The gaps \(t_1-t_0=U+C\) and \(t_2-t_1=U+C+10+V\) exceed the diameter of the fixed ten-root contact set. The lists are therefore genuinely disjoint in canonical preparation. At arbitrary rational solutions,
\[
 U+C=t_1-t_0,\quad V=t_2-2t_1+t_0-10
\]
when the third argument is present. If \(L=\max h(t_j)\), elementary height inequalities give \(h(U+C)\le2L+\log2\), \(h(V)\le4L+O(1)\). Positivity and the unchanged reduced denominator on adding the positive integer \(C\) give \(h(U)\le h(U+C)\) and \(\log C\le h(U+C)\). Thus the same trace or effective full-aggregate index-height bound gives \(B_*^2\le K_1(1+L)\) with a constant independent of \(C\), enlarged to allow the coefficient 2 in the linear height relation. The rest of the parent's height contradiction is unchanged: if the integer multiplication residual is nonzero, \(M_j^2\le10B_*^2\) at every contact, hence \(L\le10H B_*^{7/6}\). A sufficiently large fixed \(C\) excludes this case. In the specified route the constants and sufficient coefficient are computable under the retained effective inputs.

For completeness the canonical label points and hence these new contact shifts are fixed before the simultaneous prime choice. Use the same primitive reference and actual multiples \(U_i=[hm_i]R,\ V_i=[(h-1)m_i]R\), \(m_i=2n_i+1\ne0\), with the inherited formal-depth synchronization. The two code sign lifts change neither \(a_i,d_i,k_i\) nor any physical test. Every selected-prime, foreign-prime and fixed-place/real limiting argument of the previous scaled-pole proof therefore applies. No new prime-order or pole assumption is introduced. The contact height proof works with arbitrary rational witnesses, not only the canonical ones.

The old label block used eight coordinates; the new block uses six. Three labels save six coordinates, but the new first contact shift costs one; the specified second stored shift replaces its old squared-aggregate register. Thus the net saving is **five**, not six, in both general regimes: \(134-5=129,\ 149-5=144\).

## 3. Complete addition in 41 coordinates

For each label store its abscissa \(a\) (two components) and ordinate \(y=ak\) (two) with their quadratic rows. These three ten-coordinate blocks contribute 30. Addition is the group identity \(A_1+A_2=A_3+R\).

Use one Boolean \(\epsilon^2=\epsilon\), the common sum coordinates \(x_C,y_C\) (four rational coordinates), two field slopes \(\ell_L,\ell_R\), and one field chord polynomial \(Q_{12}=x_1^2+x_1x_2+x_2^2-D\). For the left pair use the complete chord/tangent/identity rows of the earlier addition proof:
\[
 \ell_L(x_2-x_1)=\epsilon(y_2-y_1),\quad
 \ell_L(y_1+y_2)=\epsilon Q_{12},
\]
\[
 x_C=\ell_L^2-\epsilon(x_1+x_2),\quad
 y_C=\ell_L(x_1-x_C)-\epsilon y_1 .
\]
Use the three vertical guards \((1-\epsilon)(x_1-x_2)=(1-\epsilon)(y_1+y_2)=(1-\epsilon)\ell_L=0\), as separate field equations. For the right pair replace \((A_1,A_2)\) by \((A_3,R)\) and use \(\ell_R\). No square register is needed for the right chord polynomial: replace its second row by
\[
 \ell_R(y_3+y_R)=x_3^2+x_3x_R+x_R^2-D
                  -(1-\epsilon)(3x_R^2-D).
\]
When \(\epsilon=1\) this is the usual chord/tangent identity; when \(\epsilon=0\) the vertical guard makes \(x_3=x_R\), so its right side is exactly zero. The identity-sum branch is therefore unchanged. The nonzero ordinates of all canonical odd points exclude a false vertical pair in the finite branch. This proves both implications, including tangents and sums equal to the identity, for all quotient signs. The group-law block uses eleven coordinates, for a total of 41.

## 4. Full profiles and translation bounds

The exact [compiler](compile.mjs) and [verification receipt](verification.json) give:

| Regime / code | d | Domain | Equality | Addition | Multiplication | C_ring | Degree |
|---|---:|---:|---:|---:|---:|---:|---:|
| General injective signed slope | 2 | 6 | implicit | 41 | 129 | 129 | 4 |
| Specified injective signed slope | 2 | 6 | implicit | 41 | 144 | 144 | 4 |
| General two-to-one root-sign quotient | 3 | 6 | 9 | 41 | 129 | 129 | 4 |
| Specified two-to-one root-sign quotient | 3 | 6 | 9 | 41 | 144 | 144 | 4 |

The multiplication graphs have 110/123 quadratic residuals, addition 55, domain four, quotient equality seven. Symbolic integer expansion checks exact degree four and complete support, with coefficient-parameter degree two (the former direct square of a parameter-dependent contact shift is now mediated by the stored shift). Actual defining coefficients are still the sufficient fixed choices; the verification fixture \(C=2\) is not asserted defining.

For solution-preserving quartic translations, one can share the **entire six-coordinate label chart** across every occurrence of each original input or gate output, even for the injective two-coordinate code. This is legitimate: at each node the only choices of square root and reciprocal are the two simultaneous signs, and every arithmetic witness lifts for either choice. The three copies of the label chart in a multiplication graph cost 18 coordinates including all free code components, and the graph-specific auxiliaries therefore cost 111/126. The addition graph has 23 extra coordinates beyond these same label charts. With \(L=L_++L_\times\), subtraction using the permuted addition graph, an explicit bound for either code is
\[
 N_{\mathcal T}(k,L)\le6(k+L)+23L_++111L_\times
\]
in the general route, replacing 111 by 126 for the specified route. The worst-case bounds are \(6k+117L\) and \(6k+132L\). Isolated inputs are already domain-certified; constant leaves can be fixed in their label charts without extra counted coordinates. A final equality to the named zero is a linear slope check (or equality of the root square and signed slope component in the quotient). An output-only or zero-gate circuit uses the same fixed label charts. The coefficients are fixed for the translation; the general sufficient fixed choice is ineffective, the specified one computable under retained inputs.

These are stronger than the naive independent-gate estimates because the label witnesses are amortized. They do not prove a strict quotient advantage: the two-to-one quotient and the injective model have the same primary width and the same shared-chart translation bound. The previous 35-variable addition code remains a different-code alternative for particular addition-heavy implementations; do not silently mix its graphs with this code without a conversion relation.

At unrestricted degree the two-component signed slope is also a valid alternative to the ordinate code. For a finite ordinary slope \(k\), adjoin the monic abscissa roots of \(a^2-k^2a-D=0\) and the monic square-class root of \(a/x_R\); the reciprocal is a guarded rational function. One rational-character selector handles all finite stages as in the direct-index model. A two-component quotient can instead use the existing saturated torsion-abscissa or square-root quotient; no reduction of the 19/21 multiplication widths is implied by removing quadratic registers. The [selective-square](../selective_squares_20261202/README.md) alternative still requires its auxiliary square-label point.

The new chart and the root-sign saturation have exact arithmetic fixtures in the [companion checker](verify_arithmetic.mjs): 12 label-sign, 12 variable-difference and 9 addition fixtures, including six tangent branches. The [unrestricted continuation](unrestricted.md) gives smaller finite label algebras of rank sixteen for the signed model and eight for a saturated torsion quotient. It does not lower ordinary widths. All arithmetic assertions retain the explicitly identified parent inputs; neither a global minimum nor an independent proof of those infinite arithmetic inputs is claimed.
