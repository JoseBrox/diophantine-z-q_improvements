# Solution-preserving translations: 2 December 2026

This implements the secondary metric of the [optimization protocol](optimization_protocol.md). All bounds count the original code tuples. They are bounds for stated translation constructions, not lower bounds. Let \(L=L_++L_\times\), where \(L_+\) includes subtraction. Let \(k_0\le k\) be the number of isolated original inputs not used in any certified gate (including a lone output input when necessary). Constant leaves are substituted as code tuples, and the final output is set equal to the named zero. We deliberately allow the redundant count of one output tuple per gate.

## 1. Gate-by-gate quartic translation

For a fixed quartic presentation with quadratic-row certificates, introduce one shared \(d\)-tuple for the output of each gate and independent local certificates for its graph. For subtraction use the addition graph with the arguments permuted. Certify the domain of any isolated input. Add the linear rows fixing the final code to zero and square and sum all the rows. For a quotient choose any specified representative of zero; since all gate relations are saturated, this does not restrict the original input representatives. If the output is a lone original input in a quotient, impose equivalence to the named zero rather than literal equality of tuples (one equality certificate; see the refinement below). Constants are fixed code tuples; the explicit coding of each integer is computable by elliptic multiplication and, for the quotient, rational square roots on the norm squares. Both directions follow by induction on the arithmetic circuit, and every valid tuple of original representatives lifts to a solution.

For the nontrivial gate case the bound is
\[
 d(k+L)+(N_+-3d)L_++(N_\times-3d)L_\times+(N_D-d)k_0.
\]
To cover a circuit with zero gates and a lone variable output, replace its domain check by the equality check against the fixed zero. For the new general quotient, this needs only five auxiliary variables, exactly the domain auxiliary width, since equality is the domain check plus squared-root/ordinate equality rows. For the injective model it needs no further witness. Constant-only output equations are decided directly, while all original unused inputs are still certified.

The new three-coordinate general model and four-to-one quotient give
\[
 \begin{split}
 N_T(k,L)&\le 3(k+L)+26L_++128L_\times+5k_0,\\
 N_{T,\mathrm{specified}}(k,L)&\le 3(k+L)+26L_++143L_\times+5k_0.
 \end{split}
\]
In particular the worst-case bounds are \(8k+131L\) and \(8k+146L\). The previous quartic profiles (two-coordinate ordinate model, widths 148/165) gave the generic bound \(8k+144L\) or \(8k+161L\); the older three-coordinate quotient gives \(8k+142L\) or \(8k+159L\) (using its same-width equality/domain certificates). The compressed two-component ordinate alternative has width 140/155 and the generic bound \(8k+136L\) or \(8k+151L\). These simple gate bounds are upper estimates and can be improved by sharing domain and addition witnesses. The new primary 137/152 circuits use the smaller 35-coordinate addition graph. The three-contact route is computably specified under its inherited effective estimates; the two-contact route fixes one sufficiently large constant once and for all, so the algorithm exists with that constant hardwired but its numerical specification is ineffective.

For an identity model there is a stronger translation: certify just the original inputs to be integers, use rational scalar wires for all intermediate outputs, and impose the quadratic gate equations. Integer closure proves soundness; the actual circuit evaluation proves completeness. From a literal integer definition with \(N\) variables this gives \(Nk+L\), without paying a domain certificate for each output. Under ordinary abc the new 99-coordinate shared-numerator two-input graphs give a 98-coordinate ambient certificate for a pair of integers: simply delete the output coordinate and its defining row. Conversely any such pair admits all witnesses of an addition graph, so this deletion is exact. Group the original inputs into pairs, with a 52-coordinate unary certificate for an odd remainder. This gives
\[
 N_T(k,L)\le98\lfloor k/2\rfloor+52(k\bmod2)+L.
\]
The previous 103-coordinate two-input graph gave 102 in place of 99. The older two-copy construction gives \(52k+L\). The uniform algorithm can fix one sufficiently large coefficient for the pair and another for the unary certificate. Its thresholds are ineffective, not input-dependent. In the two general regimes the literal-identity baseline remains \(161k+L\) or \(175k+L\). These are alternative model choices, not translations preserving the codes of the elliptic model.

## 2. Unrestricted-degree translation: one final finite selector

The same gate scheme applies to the two-coordinate elliptic codes, but there is only one finite-character selector for the whole equation. Tensor the free monic stage algebras of all domain and gate certificates over the polynomial ring in the ordinary variables. A permitted rational character of the tensor product exists precisely when each component has a permitted rational character. Use the product of the guards and the [joint finite-algebra encoder](../undecidability/papers/joint_finite_algebra_encoder.tex). Finite case distinctions (including marker menus, halving branches and addition branches) can be enumerated as a product of the branch polynomials in the same ordinary variables, padding unused coordinates if necessary. This argument does not identify any ordinary auxiliary coordinates and makes no unproved simultaneous completeness claim.

Addition uses only the six free code components and one finite selector ([compression manuscript, section 6](compression_20261202/README.md)); multiplication of width 19/21 has respectively 12/14 ordinary auxiliary coordinates and one selector. Isolated domain checks require only finite stages. Thus for the two-component signed ordinate model and the square-root quotient,
\[
 N_T(k,L)\le 2(k+L)+12L_\times+1,\qquad
 N_{T,\mathrm{specified}}(k,L)\le 2(k+L)+14L_\times+1.
\]
For the quotient's lone output, equality with the fixed zero is a finite-stage certificate; it uses the same selector. The independently realized-pole alternatives have 13/15 instead of 12/14. The algorithms use fixed coefficient choices as above. These bounds improve the direct gate-based translation compared with paying 19 or 21 for every arithmetic gate. A smaller formula may hold for particular circuits after eliminating redundant wires.

For the literal identity models, use the same merging on the \(k\) certificates, and evaluate the given polynomial directly in the free rational inputs (no gate wires are needed at unrestricted degree). The old unary definitions in 22/24/11 coordinates have one final selector, so the respective bounds are \(21k+1,23k+1,10k+1\) for \(k\ge1\). Under abc the [v110 two-input certificate](../undecidability/abc_selective_pole_v110/README.md) has 14 total variables including its selector. Group pairs and merge their selectors, giving the stronger uniform bound \(13\lfloor k/2\rfloor+10(k\bmod2)+1\). The same count applies to the genuine one-coordinate two-to-one abc quotient (codes \(2n,2n+1\)) by a finite disjunction over the \(k\) residue bits, substituting the integer inputs \((x_i-\epsilon_i)/2\) into the certificates and into the original polynomial. Each bit branch preserves every original code; no new ordinary variables stand for the bits. The v110 formula \(3k+8\) is a per-fixed-arity existence bound: unless its sufficient coefficient is specified uniformly in arity, it must not be used as an effective uniform translator for unbounded \(k\). The pair construction avoids this problem by using one fixed arity-two coefficient.

## 3. Direct high-precision translation with no gate wires

The unrestricted three-contact route admits a stronger uniform translation:
\[
 \boxed{N_T(k,L)\le 4k+9\quad(k\ge1)}
\]
under the same retained effective arithmetic inputs as the specified 21-variable model. The two-contact version gives \(4k+7\) as a **per-input-equation existence bound** under the corresponding ineffective aggregate trace premise for arbitrary arity (as in v9/v111); this does not replace the uniform gate translation in the general regime.

Here are the changes to the [direct-index proof](direct_index_20261202/README.md) and its [mixed-pole improvement](direct_index_20261202/mixed_poles.md) that establish the stronger projection claim. Given any integer polynomial \(Q(n_1,\ldots,n_k)\), including one supplied as a circuit, expand it by integer arithmetic. Use \(m_i=2n_i+1\) for the signed ordinate code or \(m_i=4n_i+1\) for the square-root quotient, and form the integer polynomial
\[
 \Psi(m)=s^{\deg Q}Q((m_1-1)/s,\ldots,(m_k-1)/s),\qquad s=2\text{ or }4.
\]
The zero polynomial is handled separately by domain certificates, and a nonzero constant polynomial by an inconsistent equation. Otherwise set \(D_0=\max(1,\deg\Psi)\), \(A_0=\max(1,\|\Psi\|_1)\) and \(J=3D_0+1\). All original code tuples are retained. The domain stages recover \(A_i=[m_i]R\) uniquely (in the quotient, uniquely as a point, not as a root sign).

Use one reference and \(k\) numerator points. Replace the logarithm truncation by \(\ell_J\) of [v111, section 3](../undecidability/direct_index_transfer_v111/README.md), and divide the comparison differences and the test \(\Psi(2r_1,\ldots,2r_k)\) by \(u^{J-1}\), not by \(u^3\). This polynomial truncation gives relative error of valuation at least \(J\) on the good formal subgroup outside its computable denominator exclusions. The local argument in the direct-index manuscript uses no bound on the number of tests: the valuation of every product factor is nonpositive, and the successful slot forces all the individual tests positive. Multiplying the truncated ratios by the reference indices, subtracting and then evaluating the integer polynomial as in v111 gives \(p^J\mid\Psi(m)\) for every consumed prime. In particular no local-integrality assumption on the initial ratios is needed.

For the contact arguments use exactly the fixed translations and bounded rational function of the direct-index proof, with aggregate \(U+\rho V=\sum_{i=1}^k(x(A_i)+a)+20\). Enlarge the fixed exceptional set by the truncation coefficient primes, all fixed mixed-pole menu exclusions and the original exceptions. The ten-contact bound \(h(t)\le H M(t)^3\) from v111 remains effective, relative to its retained full-family modular premise, after this finite enlargement (multiply the old constant by the cube of the product of newly excluded primes). If \(\Psi(m)\ne0\), \(M(t)^J\le A_0 B^{D_0}\) with \(B=\max_i(1,|m_i|)\). It follows that
\[
 h(t)\le H A_0^{3/J} B^{3D_0/J}\le H A_0 B.
\]
The arbitrary-length theorem in [v62](../papers/effective_sums/effective_torsion_sums_20261117_v62.tex) applies to these finite points, not just its four-point numerical corollary. Its constants \(A_k=(k-1)2^{k-1}\), \(B_k=\sum_{j=1}^k\binom{k-1}{j-1}\log j\) are effective; the duplication and canonical-height bounds in its final section give \(h(x(A_i))\ge m_i^2/4-3\). Absorb \(A_k\log B\) using \(\log B\le B\) and a quadratic bound. With the fixed translation and \(h(U+\rho V)\le h(U)+h(V)+O(1)\), this yields an effective bound \(B^2\le K_0(1+h(U)+h(V))\). The same subtraction-of-contact-arguments and height estimates as in the direct-index proof give constants \(K_1,b_1\ge1\), independent of the positive integer anchor \(C\), such that
\[
 B^2\le K_1(1+L_t),\qquad \log C\le L_t+b_1,\qquad L_t=\max_j h(t_j).
\]
They are effective for three arguments; for two they use the ineffective arbitrary-length trace premise. The nonzero residual implies \(B\le K_1(1+HA_0)\), and \(L_t\le HA_0 K_1(1+HA_0)\). Choose
\[
 C=2^{\,2(HA_0 K_1(1+HA_0)+b_1+1)}
\]
using rounded-up integer constants. This is incompatible with \(\log C\le L_t+b_1\). Hence the original polynomial vanishes.

Conversely, for any true tuple of codes, use the canonical points and reference of the direct-index completeness proof. Since the integer residual is zero, the higher-order logarithm truncations give the required local precision \(J\) at each selected simple contact. All assigned tests are positive in the successful slot. At the finitely prepared places and infinity the same bounded-point neighborhoods and \(\delta^{-2}\) factors give the original limiting physical pole arguments. All unassigned-prime parity, three-parameter shared pole preparation and fixed-menu arguments of the mixed-pole manuscript apply literally: they depend on the contact lists, the common fixed limits and successful-slot tests, not on the number or degree of the input polynomial's terms. The number of selected primes remains twenty or thirty, with the same ten positions per list. All avoidance data for the arbitrary finite set of points and tests are fixed before the prime choices. This supplies every required witness, also for every root-sign choice in the quotient. No unproved new simultaneous pole realization is used.

The ordinary-coordinate census is
\[
 \underbrace{2k}_{\text{original codes}}+
 \underbrace{2k}_{\text{numerators}}+
 \underbrace{2}_{\text{reference}}+
 \underbrace{1}_{\text{slope}}+
 \underbrace{3}_{\text{joint poles}}+
 \underbrace{0\text{ or }2}_{\text{third pole}}+
 \underbrace{1}_{\text{finite selector}} .
\]
This is \(4k+7\) or \(4k+9\). The specified three-contact algorithm computes the coefficient \(C\) and finite-algebra prescription from the expanded polynomial; all exponent choices and fixed denominator/marker exclusions are computable. It does not need to find any arithmetic witnesses. Thus it is uniform in \(k,L\), without a fresh ineffective choice for each input. A zero or constant polynomial can be translated with at most \(2k+1\) variables. The independently realized-pole variant costs one additional coordinate. One may take the minimum with the corresponding uniform gate-based bound when beneficial. This direct translation is a secondary-metric result; it is not a reduction in the worst ternary multiplication width.

## 4. Degree and coefficient costs of the translations

Every claimed quartic translation remains degree at most four, since the final single equation is a sum of the actual quadratic rows after identifying gate outputs. The coefficient heights and expanded monomial support are computable from those rows, with fixed symbolic coefficients when thresholds are ineffective. The fixed arithmetic constants depend on the source, not on gate count. Code constants can have large bit size; these are coefficients, and must be charged in the output presentation rather than counted as witnesses. For the identity-model gate translation, integer constants occur directly in the gate equations and the same accounting applies.

For any finite-algebra branch in the unrestricted constructions, let \(n\) be the rank of the free algebra, \(m\) the number of generators and \(d_*\) a bound for the degrees of the entries of the multiplication matrices for the guard and its products with those generators, after clearing denominators. All three are obtained by exact finite operations on the given monic stage presentation. For \(\ell=m+1\) and \(J_*=\ell(n+1)^2\), the encoder theorem gives the explicit bound
\[
 2n(J_*+1)[1+d_*\{1+2J_*(1+\ell(J_*+1))\}].
\]
Sum these bounds for a product over branches, and use the usual doubled maximum bound when appending polynomial equalities by sums of squares. This specifies a computable degree bound for each translation and each original relation; no numerical degree ceiling or expanded coefficient census for these huge determinant polynomials is asserted here. For the two-contact algorithms a fixed but ineffectively specified coefficient is treated as given. The tensor-product ranks may grow exponentially in the gate count, and in the direct translation the degree of the expanded input polynomial may itself be exponential in circuit length. Even its output coefficient anchor depends on \(\|\Psi\|_1\); variable bounds independent of \(L\) do not imply small degree or coefficient bit size. The exact compiler recipe is a finite determinant prescription, not an efficient implementation of the translation.

The resulting bounds are compared only within the stated source/effectivity regime. They do not measure undecidability-instance complexity where the original unknowns need not remain identifiable.

The two-unit removal is proved in [the scaled residual continuation](torsion_20261202/README.md); the two-input certificate is proved in [the one-numerator continuation](shared_numerator_20261202/README.md). For the saturated unrestricted point-torsion quotient, finite canonical lifting leaves the same translation width, including the direct specified bound \(4k+9\).

## Variable-difference continuation

The new [signed-slope and sign-torsion codes](variable_difference_20261202/README.md) give the gate-sensitive bounds (3(k+L)+38L_++125L_\times+5k_0) and (3(k+L)+38L_++140L_\times+5k_0), hence worst-case bounds (8k+128L) and (8k+143L). The previous scaled-residual codes remain nondominated for addition-heavy circuits, with bounds (3(k+L)+26L_++128L_\times+5k_0) and (3(k+L)+26L_++143L_\times+5k_0). Because the representations differ, these alternatives are not interchangeable inside a circuit without a separate code-conversion certificate. The [selective-square decomposition](selective_squares_20261202/README.md) removes one physical comparison numerator from the unrestricted multiplication graph but adds one auxiliary square-label point; its gate-wise width is unchanged. The earlier uniform direct translation in (4k+9) coordinates for the specified route remains available.


## Reciprocal square-root labels and amortized domain witnesses

The [reciprocal square-root chart](reciprocal_square_label_20261202/README.md) has six total label coordinates, for either the injective two-component signed slope or the three-component root-sign quotient. The two simultaneous root signs are the only freedom at a fixed point, and each true gate extends either sign choice. Thus the **entire label chart can be shared** across all occurrences of each original input and gate output. This saves the repeated domain certificates in the independent-gate bound. The complete addition relation has width 41, including three such charts; multiplication has width 129/144. The gate-specific auxiliary counts are therefore 23 for addition and 111/126 for multiplication. With constants substituted as fixed chart values, isolated inputs already certified, and the final equality to the named zero checked in its chart, the two bounds are
\[
 N_T(k,L)\le6(k+L)+23L_++111L_\times\le6k+117L,
\]
\[
 N_{T,\mathrm{specified}}(k,L)\le6(k+L)+23L_++126L_\times\le6k+132L.
\]
Subtraction is the permuted addition graph. The corresponding bounds are valid for every choice of original quotient representatives. All rows remain quadratic, including the final root-square equality when needed. The earlier different-code alternatives remain separately documented. The [smaller unrestricted finite algebras](reciprocal_square_label_20261202/unrestricted.md) preserve ordinary-width translation bounds but reduce the point-prefix rank factors; numerical final determinant degrees are not yet evaluated. The [auxiliary-square-label obstruction](selective_squares_20261202/auxiliary_label_obstructions.md) explains why the two-selective-numerator alternative does not currently lower the ordinary count.
