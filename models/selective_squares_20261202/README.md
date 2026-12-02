# General multiplication with two selective numerator points

This is an unrestricted-degree construction under the arithmetic interfaces of the [direct-index mixed-pole models](../direct_index_20261202/mixed_poles.md), with the all-sign compatible common-index preparation already used in the [literal 22/24 construction](../../papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md). It replaces **three physical multiplication numerators by two**, without adding ordinary abc. It pays for one additional *label point*, so the total widths remain **19/21**, not 17/19. The independent-BB-pole alternatives have widths 20/22. The new decomposition is a checkpoint, not a strict primary record. It does not claim a quartic implementation of comparable width.

## 1. Polarization with one auxiliary label

Use either the original two-coordinate signed ordinate model or the saturated unrestricted two-coordinate torsion-abscissa quotient. Write the canonical label point as \(A(n)=[sn+1]R\), with \(s=2\) for the model and \(s=4\) for the quotient (finite canonical recovery as in [the torsion manuscript](../torsion_20261202/README.md)). Every label is nonzero and finite; the quotient's canonical lift is unique for each class. Introduce one ordinary field parameter pair for an auxiliary point \(A(k)\) on the same canonical coset, reconstructed by the same finite point chart. The auxiliary integer \(k\) is not an ordinary rational variable.

For inputs \(A_i=A(n_i)\) form two pairs of derived label points by fixed group words:
\[
 B_+=A_1+A_2-R,\quad C_+=A(k),\qquad
 B_-=A_1-A_2+R,\quad C_-=A(k)-4(A_3-R).
\]
These are the canonical codes of \(n_1+n_2,k,n_1-n_2,k-4n_3\) respectively, including zero and all negative integer labels. By the integer polarization identity,
\[
 n_1n_2=n_3\quad\Longleftrightarrow\quad
 \exists k\in\mathbb Z\quad
 k=(n_1+n_2)^2,\quad k-4n_3=(n_1-n_2)^2 .
\]
Each of these two equations is a square relation on **two** derived labels. For a pair of free indices \(b_g,c_g\) of \(B_g,C_g\), the integer residual is
\[
 P_g=(b_g-1)^2-s(c_g-1),\qquad g\in\{+,-\}.
\]
It vanishes exactly for the square equation in that family. If \(B=\max(1,|sn_1+1|,|sn_2+1|,|sn_3+1|,|sk+1|)\), then \(|P_g|\le100B^2\) for either \(s=2,4\). This follows from \(|b_g|\le3B\), \(|c_g|\le9B\). Both equations must be certified, not merely their disjunction.

Compute all fixed group words by the exact chord/tangent/inverse/identity group-law branches. Intermediate points may be the identity; final points are finite because their free indices are \(1\bmod s\). Each branch consists of rational expressions and exact field equalities; after guarding denominators an equality can be enforced in a monic finite-root stage by the square root of the negative sum of squares of the two rational numerator differences. The finite encoder handles these equalities and branches without new ordinary coordinates. This is the same finite-stage technique used for the unrestricted addition and halving charts.

## 2. Two disjoint contact families at every scale

Use one common reference \(H\) and only two ordinary numerator points \(U_1,U_2\), each with two rational ordinary coordinates. Use the primitive reference step \(R\), with \(H'=H-R\). In family \(g\) use the differences \(V_{g,1}=U_1-B_g,\ V_{g,2}=U_2-C_g\). All finite point, affine-difference and logarithm-denominator guards are included at the selected character. Put \(r_i=\ell_4(z(U_i))/\ell_4(z(H))\) and \(r'_{g,i}=\overline{\ell_4(z(V_{g,i}))/\ell_4(z(H'))}\), with the same finite formal logarithm as in [v111](../../undecidability/direct_index_transfer_v111/README.md). In family \(g\) take the raw tests
\[
 f(H),\ \overline{f(H')},\ f(U_i),\ \overline{f(V_{g,i})},\
 (r_i-r'_{g,i})/u^3\ (i=1,2),\
 ((r_1-1)^2-s(r_2-1))/u^3.
\]
At a passing consumed prime of that family, the ordinary local log proof multiplies the ratios by the free indices \(h,h-1\) and subtracts. It gives \(r_1\equiv b_g,\ r_2\equiv c_g\bmod p^4\), without assuming ratio integrality in advance. Here the primitive step is valid by the half-generator annihilation lemma of [v27](../../papers/trace_heights/weighted_trace_20261114_v27.tex), as used in the quartic models.

Take the original ten-contact polynomial \(G_+(t)\) of the direct-index model and its translate \(G_-(t)=G_+(t-4)\). Their twenty roots are distinct, fixed and 7-integral. At each argument \(t\), put
\[
 \delta=t+1,\quad u=G_+(t)G_-(t)/\delta^{20},\qquad
 \eta_g=G_{-g}(t)^8/(G_+(t)^8+G_-(t)^8).
\]
Outside fixed bad primes, positive odd valuation of \(u\) is exactly a positive odd contact of one family: there can be no collision of the two fixed lists modulo such a prime, and the denominator is a unit. For each raw test \(C\) of family \(g\), put \(D_C=(C/\delta^2)^2/(1+u(C/\delta^2)^2)\), and
\[
 W=\prod_{g,C}(1+\eta_g^2D_C^2/u),\quad
 V_*=\operatorname{Tr}(W^{-1}),\quad
 e=7u\left(\frac{16}{101(1+u)V_*}\right)^2 .
\]
These are guarded rational functions, with no ordinary register for any of the displayed expressions.

At a consumed prime \(v(u)=\mu>0\) odd, every nonconstant factor term has odd valuation, unless zero. The pole obstruction implies \(v(e)>0\) and \(v(e)\le\mu+2\max_{\rm slots}v(W)\). Thus in a maximizing slot each factor has valuation greater than \(-\mu/2\). The active \(\eta_g\) is a unit, so \(v(D_C)>\mu/4\) and \(v(C)>0\) for every active raw test. This gives \(p^4\mid P_g\) in precisely the active family, even if different contact arguments share primes. Inactive tests impose no necessary relation at that prime. This is the selective balancing mechanism of the literal 22/24 source with the higher-precision direct-index raw tests.

## 3. Height and anchor

Form the aggregate \(U_*+\rho V_*=\sum_{Q\in\{A_1,A_2,A_3,A(k)\}}(x(Q)+a_0)+20\). Use the same arguments \(t_0=\lambda,\ t_1=\lambda+20+67/49+\phi(U_*+C_0),\ t_2=\lambda+40+67/2401+\phi(V_*)\), where \(\phi(b)=b/(1+b^2)\), \(C_0\) is a fixed positive integer and the third contact is used only for the specified route. As in the original direct-index height proof, \(U_*\ge20\), \(\log C_0\le h(U_*+C_0)\), and \(h(U_*)\le h(U_*+C_0)\) by positivity and preservation of the reduced denominator when adding a positive integer. The exact height of \(\phi(b)\) is at least \(2h(b)\). The retained four-point trace theorem or effective abscissa-sum theorem bounds \(B^2\le K_1(1+L_t)\), \(\log C_0\le L_t+b_1\) with \(L_t=\max_j h(t_j)\), uniformly in \(C_0\). The effective constants for the specified version follow exactly as in the direct-index model and [v62](../../papers/effective_sums/effective_torsion_sums_20261117_v62.tex).

For each family separately the ten-contact height estimate (translate the argument back by four if needed) gives \(h(t_j)\le H_* M_{j,g}^3\), where \(M_{j,g}\) is the consumed radical of that family. Enlarge the fixed exclusions for all menu supports and all new contact differences before choosing the anchor. If either integer residual is nonzero, its family has \(M_{j,g}^4\le100B^2\) at **every** scale. Hence \(L_t\le100H_*B^{3/2}\). The height inequalities then bound \(B\) and \(L_t\) by fixed constants independent of \(C_0\), e.g. \(B^{1/2}\le J=K_1(1+100H_*)\), \(L_t\le100H_*J^3\). Take \(C_0=2^{2(100H_*J^3+b_1+1)}\) with rounded-up constants. This contradicts \(\log C_0\le L_t+b_1\). Both square residuals therefore vanish. The two-contact trace constant remains ineffective; the specified route computes its sufficient fixed integer from the retained effective inputs.

## 4. Canonical completeness with one numerator shared across each pair of families

Fix a true triple, choose \(k=(n_1+n_2)^2\), and fix the four label points and both derived pairs. In the quotient choose the unique canonical lifts for every choice of representatives, as in its finite chart. All twenty contact positions per scale are fixed before choosing any reference or numerator. The real bounded shifts separate the scales and their 7-adic differences have the same negative even valuations as in the mixed-pole model. Choose preliminary compact real and fixed-place neighborhoods for a reference and **two independent numerator points** avoiding every guarded denominator for both families. This is possible by finite avoidance in the corresponding cyclic progressions: the maps to each difference point are nonconstant, and their zero and pole sets are finite. The prime supplier, with arbitrary finite avoidance and prescribed denominator divisibility, now chooses twenty distinct selected primes per scale, with the full all-sign order compatibility.

Let \(r_{+,p},r_{-,p}\) be the primary and opposite divided annihilators of \(R\) at a selected prime \(p\); the latter are odd and pairwise coprime, and prime to all primary annihilators. Choose \(H=[h]R\) in its prepared progression with \(h\equiv0\bmod r_{+,p},\ h\equiv1\bmod r_{-,p}\) at every selected prime. This is the same common-index CRT as in [the common-numerator theorem](../../undecidability/papers/common_numerator_transfers.tex) with the already proved half-generator replacement. For a selected prime in family \(g\), let \(m_{g,1}=b_g,\ m_{g,2}=c_g\). For each \(i=1,2\), choose the one index \(j_i\) for the **same point** \(U_i=[j_i]R\) across all families, subject to
\[
 j_i\equiv0\bmod r_{+,p},\quad
 j_i\equiv m_{g,i}\bmod r_{-,p},\quad
 j_i\equiv h m_{g,i}\bmod p^{L_p}.
\]
The exponents \(L_p\) may be arbitrarily large after \(h\) is chosen. These congruences are simultaneously compatible with the fixed preparation modulus and independent real recurrence, by the cited all-sign CRT lemma; the primary common two-parts have zero residues and the opposite orders are odd. No assumption of equal labels across the families is made. At a selected prime the active numerator and its active difference approximate the true points \([hm_{g,i}]R,[(h-1)m_{g,i}]R\) to arbitrarily high local precision. Because the labels are nonzero and the canonical ratios have the required order-four precision, all active tests pass with their original margins. The actual unselected family can have poles: \(v(D_C)\ge-1\) at a selected simple contact and \(v(\eta_{-g})=8\), so its factors are nevertheless \(1\bmod p\). Every inverse factor at the other slot has residue zero or one, and hence \(V_*\) is a unit. This proves \(v_p(e)=1\) at every selected prime of its scale.

At fixed places and real infinity the point functions stay bounded on the prepared neighborhoods, \(u\to1,\ \eta_g\to1/2,\ C/\delta^2\to0\), and \(e\to112/10201\). The exact twenty-linear-factor prime pattern gives even valuation of \(u\) at foreign primes, so the square denominator and class-seven preparation of each actual \(e\) follows as in the direct-index mixed-pole model. In particular variable-dependent denominators enter only a rational square outside the selected/fixed primes. The first two physical pole classes are \(7A,7B'\), with \(A,B'\) coprime products of twenty primes each. Across different scales the mutual Legendre symbols are \(+1\) by the same 7-adic even-difference reciprocity calculation. Replace the old eleven-entry marker menus by
\[
 H_0=101^4,\quad M_0=17^2 41^2,\quad
 m_l=13448+lM_0,\quad n_l=2890+lM_0,\quad 0\le l\le20.
\]
All entries are less than \(H_0\); the exact marker congruences of the mixed-pole model continue to hold for every entry. Include all their fixed supports and squared differences in the fixed exclusions. Twenty opposite-list primes exclude at most twenty entries. The same proof of the complementary squareclass and Legendre conditions applies to the actual scaled pole inputs \((33/7)e_0(m/H_0)^2,(33/7)e_1(n/H_0)^2\). The simultaneous mixed-class theorem then supplies their three ordinary parameters and finite roots; a third independent BB pole is prepared as before. No simultaneous-pole theorem beyond the already retained mixed-class analytic-rank criterion is used. Alternatively use independent BB poles for every scale.

## 5. Exact specification, profiles and scope

Reconstruct the original three labels and the auxiliary fourth label using the signed coset or canonical finite-lift stages, the reference and the two ordinary numerator point charts, and the finite derived-group-word branches of section 1. Form the two selective test families and guarded pole equations literally as above; use monic denominator clearing, the selected-character guard and [one joint finite-algebra encoder](../../undecidability/papers/joint_finite_algebra_encoder.tex). Enumerate the finite group-word branches and the \(21^2\) marker choices as a product of the corresponding integer polynomials on the same ordinary coordinate list.

The count is
\[
 6\text{ free label coordinates}+2\text{ auxiliary square-label}
 +2\text{ reference}+4\text{ numerator}
 +1\text{ slope}+3\text{ joint-pole parameters}
 +(0\text{ or }2)\text{ third-pole parameters}+1\text{ encoder}.
\]
This is 19/21, exactly the previous unrestricted primary widths, with one fewer physical numerator and one extra ordinary label point. Domain/equality/addition remain the previous 3/5/7 widths for the quotient and 3/implicit/7 for the model. The same generic gate-based translation bound applies, but the prior direct \(4k+9\) translation for arbitrary integer polynomials is not superseded by this specific square decomposition. The determinant prescription has finite computable degree bound, not evaluated here; it likely has a larger presentation cost than the previous direct three-numerator multiplication graph. The original graph remains available and preferred when comparing that cost.

A strict width saving would require eliminating the auxiliary square-label point, or sharing another ordinary coordinate. Polarization alone does not do that. The present method is a genuine elimination of an independent comparison numerator in the general three-code multiplication construction, with explicit saturated completeness, not a claim that two distinct labels can be compared using the same numerator at the same prime.

The [exact checker](verify.mjs) was executed for all 42 marker-menu entries and 68,921 polarization fixtures. It does not test the retained prime-pattern or analytic-rank premises.


## Subsequent elimination audit

The [auxiliary-label obstructions](auxiliary_label_obstructions.md) exclude simple exact two-affine-index predicates, finite-stage recovery from the three label points plus at most one scalar, and a finite menu of fixed words in the comparison witnesses with the existing arbitrary-avoidance canonical preparation. These are scoped negative results; reference-dependent finite algebra or a different nonlinear coupling of families is not ruled out. The auxiliary point is still required by this construction.
