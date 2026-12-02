# Compressed arithmetic graphs, 2 December 2026

This continuation of [the direct-index models](../direct_index_20261202/README.md) gives quartic ambient arithmetic widths **139/154** (general/effectively specified coefficient routes) and **100** under ordinary abc. The old two-coordinate code also improves to 142/157. All arithmetic assertions retain the corresponding parent's arithmetic premises. In particular, "general" does not assert independent verification of the inherited modular-height or prime-pattern inputs. The three-coordinate quotient below is genuinely four-to-one and attains 139/154, but does not beat the best injective model.

The [exact compiler](compile.mjs) and [executed coefficient verification](verification.json) specify the complete quadratic systems over the rationals. A fixed sufficiently large coefficient is chosen by the parent height argument; fixture values are not asserted to define the integers. Field equations count as two rational quadratic equations, using the basis \(1,\rho\).

## 1. Curve and notation

Let \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a=3-\rho\), \(D=a^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\). Retain the rank-one description \(E(K)=\mathbb ZR+E[2](K)\). Represent \(n\) by \(A(n)=[2n+1]R\). As proved by the norm-Kummer computation in [the mixed-pole manuscript](../direct_index_20261202/mixed_poles.md), a finite curve point \((X,Y)\) belongs to this odd coset precisely when
\[
 N(X)=-b^2,\qquad N(X-a)=-(b')^2
\]
for rational \(b,b'\). In this coset both norm roots and the ordinate are nonzero. We use this equivalence only on curve points; it is not a stand-alone characterization of the abscissas by the two norm equations alone.

For a pair of finite points \(U,V\), write \(s=y(U)/x(U),t=y(V)/x(V),F=1/x(U),G=1/x(V)\). The retained complete pair chart is
\[
 \pi=\eta+s+t,\quad d=\pi F=\eta G,\quad
 D(F+G)=(s-t)\eta-t^2,\quad 1=d(s-t)-DFG.
\]
It gives \(A=U-V\), \(X=\eta\pi\), \(Y=-(\eta+t)X-Dd\). In the general model these point blocks and the norm conditions enforce the odd coset exactly; in the abc input certificate there is no odd-coset restriction and all finite difference points, including torsion, remain allowed.

## 2. Primitive reference instead of doubled reference

Use the complete three-field-coordinate chart of [v65, section 2](../../papers/quartic_existence/quartic_abc68_20261117_v65.tex), with
\[
 a_0=1+\rho,\quad c_0=4-2\rho,\quad\delta_0=-23+17\rho,\quad
 a_0 U_HW_H=1,\quad V_H(V_H-a_0(U_H+W_H)-2c_0)=\delta_0 .
\]
The two reference points are now \(H,H-R\), not \(H,H-2R\), and their slopes are
\[
 S=V_H-c_0-a_0 U_H,\qquad T=a_0W_H-V_H+c_0 .
\]
Their reciprocals are \(U_H/V_H,W_H/V_H\); \(U_H,W_H,V_H\) are units in the chart. The additional field \(B_H=uV_H\) makes the two reciprocal Boolean equations quadratic:
\[
 J_1(B_H+U_H)=U_H,\qquad J_2(\overline B_H+\overline W_H)=\overline W_H.
\]
These are exactly the same Boolean fractions of the reciprocals as in the parent. Thus the reference chart uses eight instead of ten rational coordinates; the Boolean registers are unchanged.

Use \(L_i s_i=S\) and \(E_i=L_i\overline t_i-\overline T\) in the general multiplication graph. At a consumed prime a successful slot forces the two reference points and intended numerator points into their formal groups. For good odd unramified primes, the retained formal-logarithm estimate identifies the two truncated slopes modulo the required precision. More explicitly write \(H=[h]R+T_H\), \(U_i=[j_i]R+T_i\), \(A_i=[m_i]R\), with torsion terms of order dividing two. In the successful slot and its conjugate, multiplication by the integer indices and subtraction give
\[
 hL_i\equiv j_i,\qquad (h-1)L_i\equiv j_i-m_i\pmod{p^2},
 \qquad L_i\equiv m_i\pmod{p^2}.
\]
These congruences use the same local integrality and error estimates as [the parent, sections 3–4](../direct_index_20261202/quartic.md), now with the primitive index rather than the half-index. Indeed each nonzero formal point has its logarithm proportional to its integer index, since multiplication by two annihilates the torsion; division by two is allowed at these primes. The slope errors give precision at least two by division by the formal slope, which has negative valuation. The relative logarithm errors have valuation at least four, so multiplying by the integral reference indices preserves the congruence even before knowing that a ratio is integral.

Canonical completeness uses \(H=[h]R\), \(U_i=[hm_i]R\), \(V_i=[(h-1)m_i]R\). The precise primitive-reference preparation is already supplied in v65, section 5: its all-sign order congruences annihilate \(R\) at the primary place and \(h-1\) copies of \(R\) at the opposite place. The same finite avoidance, fixed-place preparation, and compatible recurrence used by the parent allow these canonical points for each nonzero label and all signs. In particular we need neither a new order hypothesis nor a restriction to positive indices.

## 3. Scaled pole: two registers per contact removed

For each contact let \(q\) denote its nonzero reciprocal weight, \(c=\sum_jq_j\), \(u=1/c\), and \(e_g\) the shared norm-gate scalar of the parent. In place of
\[
 g=1+e_g^2+(c-q)^2/q,\quad (1+q)\tau=g,\quad d_{\rm pole}=7q\tau^2
\]
and its four stored registers, put
\[
 (1+q)\theta=q(1+e_g^2)+(c-q)^2,\qquad \theta_2=\theta^2.
\]
The actual pole input, when nonzero, is \(d_{\rm pole}=7\theta^2/q\). Replace the seven native pole coordinates by the seven scaled coordinates \(e,V,W,p,t,P_s,Q_s\), with rows
\[
 qP_s=p^2,\quad qQ_s=t^2,\quad e^2+7P_s=q^2,\quad
 VW=e(q-7\theta_2),\quad V^2-W^2=7Q_s .
\]
If \(q\theta\ne0\) these rows are exactly equivalent to the original native rows: take \(e=q e_{\rm old},V=q V_{\rm old},W=q W_{\rm old},p=q\theta p_{\rm old},t=q\theta t_{\rm old}\), then recover the two square registers from the first two equations. The inverse substitution is rational. No square-root realization hypothesis has been added.

At a consumed prime, \(v_p(q)=-\mu\) with \(\mu>0\) odd. If \(\theta=0\) then \(g=0\), which satisfies the valuation inequality \(v_p(g)>-\mu/2\) by the infinity convention; otherwise the scaled native pole is valid and gives this same inequality. In the formula for \(g\), the nonconstant terms have different valuation parities. It follows exactly as in the parent that \(v_p(e_g)>-\mu/4\), \(v_p(c-q)>-3\mu/4\), and \(v_p(c)=-\mu\). Consequently \(u\) has valuation \(\mu\), the Boolean fractions are integral with residues 0 or 1, and the unchanged norm gate \(ue_g=N(\sum J)\) forces a successful common slot. The target fraction of the parent tests the degree-two residual modulo \(p^2\). The resulting divisibility and height contradiction are unchanged. This argument does not divide by a possibly zero \(\theta\) at a degenerate solution. In canonical witnesses the fixed-place limiting preparation makes \(\tau\) nonzero and the genuine native solution maps to these scaled rows.

For the abc route of [the two-operand manuscript](../direct_index_20261202/abc_two_operand.md), use the same primitive reference, with errors \(Y_i s_i-S\) and \(Y_i\bar t_i-\bar T\), \(Y_i=X_i^2+1\). Its single-contact norm gate is \(N=N(\sum J)\), \(\alpha=u+N^2\), \((1+\alpha)\tau=\alpha\), \(d_{\rm pole}=7c\tau^2\). Substitute \((1+\alpha)\theta=c\alpha\), \(\theta_2=\theta^2\), and the preceding scaled native rows with \(q=c\). This removes one coordinate. At a consumed prime \(\alpha\ne0\) by parity, and the gate implies \(\theta\ne0\). The parent's comparison gives \(Y_i\equiv m_i\pmod{p^2}\) and its strict height margin remains unchanged. Its complete preparation with \(m_i=X_i^2+1\) is equally valid for the primitive reference. The preceding two changes reduce the 103-variable arithmetic graph to **100**, without changing its free scalar input/output convention.

## 4. One component saved in each general label

Instead of the two-coordinate code \(Y\), use the three-coordinate code \((X_0,X_1,Y_1)\), where \(X=X_0+\rho X_1\) and \(Y=Y_0+\rho Y_1\). This trades code dimension for fewer total arithmetic coordinates: in the multiplication pair chart only the second component of
\[
 Y=-(\eta+t)X-Dd
\]
has to be retained as a code constraint.

We check that the sign is determined. At the dyadic prime normalize \(v_\rho(\rho)=1\). Direct doubling gives
\[
 x(2R)=57/8-7\rho/2,\qquad y(2R)=-165/8+417\rho/32,
\]
hence \(v_\rho(-x(2R)/y(2R))=3\). All nonidentity \([n](2R)\) lie in the same formal neighborhood, with parameter \(w\) of valuation at least 3. The integral formal expansion of translation at \(R\) gives
\[
 y(R+[n](2R))=y(R)+(3x(R)^2-D)w+O(w^2)
\]
(up to the harmless sign convention for the linear coefficient). The higher coefficients are integral: insert the integral expansions of \(w^2x\) and \(w^3y\) into the addition law, using the unit denominator \(w^2(x([n](2R))-x(R))\), or use the formal action at the integral point. Here \(v_\rho(3x(R)^2-D)=2\), so the linear term has valuation at least 5 and the remaining terms at least 6. Since \(v_\rho(y(R))=3\), every ordinate in the odd coset has valuation 3, also for \(n=0\). A nonzero rational has even valuation at this prime, so \(Y_1\ne0\). Given \(X\), the only possible ordinates are \(Y,-Y\); their second components differ. Thus the new code is injective.

For the domain use \(X^2\) as one field register, impose the cubic curve equation as a quadratic equation using that register, and impose the two norm-square constraints. There are eight rational coordinates (three free). The multiplication graph saves three coordinates from the old two-component-ordinate version, which itself saved two reference and two per pole. The complete results are 139/154, versus 142/157 when retaining the old code. The degree is four by the sum-of-squares construction.

## 5. Genuine four-to-one quotient

There is a different three-coordinate code \((b,b',Y_1)\), using the two norm roots already present in the multiplication chart, instead of \(X_0,X_1\). Each integer has precisely four such codes, one for each pair of root signs. To see disjointness of the fibers, the two norms determine the norm and trace of \(X/a\), since \(N(a)=7\) and \(N(X-a)=7N(X/a-1)\). A second possible abscissa would therefore be \(X'=(a/\bar a)\bar X\). If it differs from \(X\), a curve ordinate would have square \((a/\bar a)^3\bar Y^2\); this is impossible in \(K\), since \(a/\bar a=a^2/7\) is not a square in \(K\) and \(Y\ne0\). Thus the abscissa is determined, and \(Y_1\ne0\) determines the signed point. The equality relation is exactly equality of \(b^2,(b')^2,Y_1\), together with a domain certificate for the first tuple. The second tuple is then automatically valid. Its width is 11. All arithmetic witnesses are available for every combination of the root signs, because these signs enter only the norm squares. The quotient multiplication circuit has exactly the same width as the three-coordinate injective circuit. This improves the old quotient record, but is not a strict advantage over the best current model.

## 6. Addition without reference or numerator points

Use the ordinary group-law identity \(A_1+A_2=A_3+R\). The three domain charts use 24 variables. Let \(\epsilon^2=\epsilon\); store the common sum coordinates \(X_C,Y_C\), two field slopes, and \(Q_{12}=X_1^2+X_1X_2+X_2^2-D\) (using the domain square registers). For either pair \((A,B)=(A_1,A_2),(A_3,R)\) impose
\[
 \lambda(x_B-x_A)=\epsilon(y_B-y_A),\quad
 \lambda(y_A+y_B)=\epsilon Q_{AB},\quad
 X_C=\lambda^2-\epsilon(x_A+x_B),\quad
 Y_C=\lambda(x_A-X_C)-\epsilon y_A .
\]
Add the vertical guards \((1-\epsilon)(x_A-x_B)=0\), \((1-\epsilon)(y_A+y_B)=0\), \((1-\epsilon)\lambda=0\). For the second pair \(Q_{AB}\) is affine in the domain square register and abscissa. If \(\epsilon=1\), the chord formula or the tangent formula (the ordinate is nonzero) forces the genuine finite sum; inverse points cannot satisfy both slope equations, since the nonzero ordinate would violate the first. If \(\epsilon=0\), both sums are the identity and the common coordinates are zero. Conversely every true addition triple fills exactly the appropriate branch. All rows are quadratic. The total is **35** coordinates, with no elliptic comparison numerator or pole. This is valid for both three-coordinate codes, including all signs and zero.

For unrestricted degree, the two-dimensional parent models and the square-root quotient can instead express this same group-law identity using a finite root tower: reconstruct the points from the domain finite stages, use the three branches (chord, tangent, inverse) for each sum and encode equality of the finite outputs by adjoining a monic square root of the negative sum of squares of the rational component differences. In the inverse branch test both inverse conditions in the same way. All divisions are guarded and branches are combined by products of polynomials. By the [joint finite-algebra encoder](../../undecidability/papers/joint_finite_algebra_encoder.tex), this costs **7** variables (six free and one selector), with no separate numerator points. This changes their relation profiles but not their primary multiplication bottleneck.

## 7. Scope of numerator elimination

A fixed group-word elimination of the third multiplication numerator, while retaining cofinally many canonical references for every pair of labels, cannot work. In the rank-one component any fixed integer group word in \(H,U_1,U_2,A_1,A_2,A_3,R\) has index
\[
 ah+b h m_1+c h m_2+d_1m_1+d_2m_2+d_3m_3+e.
\]
For it to equal the canonical third numerator \([hm_3]R\) for unbounded \(h\) with the labels fixed requires \(m_3=a+bm_1+cm_2\). No finite menu of such affine functions covers multiplication \(m_3=1+(m_1-1)(m_2-1)/2\) on the odd-integer grid: the product of their nonzero residual polynomials is not identically zero and cannot vanish on that grid. Similarly, simply identifying two same-slot numerators imposes congruence of their respective labels modulo the consumed-prime powers. This rules out these particular shortcuts, not a general elimination via nonlinear constraints or noncanonical witnesses. Addition is fully solved without them; the multiplication elimination remains a research target.

### Torsion-quotient compression: a remaining completeness issue

The first norm equation alone, \(N(X)=-b^2\), selects both odd-index classes \(R+2E(K)\) and \(R+(0,0)+2E(K)\), by the norm-Kummer table. Dropping the second norm equation and quotienting by this order-two translate would apparently save one root register per label. This is not yet a valid construction: the existing canonical multiplication witnesses with \(H=[h]R\), \(U_i=[hm_i]R\) make \(U_i-A_i=[(h-1)m_i]R-(0,0)\) reduce to nonzero two-torsion rather than the identity at the opposite slot for translated representatives. Saturation requires completeness for these representatives as well. A valid new preparation of the torsion shifts, or a code invariant under the translate with a cost-saving canonical lift, is needed. This is a failure of the present witness prescription, not an impossibility theorem for torsion quotients. The verified four-to-one sign quotient does not have this issue.

## 8. Exact count and coefficient data

The compiler uses integer sparse-polynomial arithmetic, substitutes the field basis, and expands every squared row. For the new general multiplication graphs it verifies 139/154 variables and 120/133 quadratic rows; the old-code alternatives use 142/157 and 123/136 rows. The abc graphs use 100 and 85 rows. The domain and addition graphs use eight and 35 coordinates respectively (six and 49 rows). Equality for the quotient uses 11 coordinates and nine rows. The polynomial degree is exactly four in every case. The [verification receipt](verification.json) records symbolic coefficient profiles, monomial counts at a fixture, and coefficient-height bounds. For each coefficient the sum of absolute parameter-separated coefficients is bounded by the reported factor; multiply by \(\max(1,|C|)^4\) (general) or \(\max(1,|B|)^2\) (abc) for a uniform height bound. This is not a size estimate at the unknown sufficient coefficient. An independent [exact field-arithmetic regression](verify_arithmetic.mjs) was executed: 21 odd-coset signed-component and norm-square checks, eight primitive reference checks, 27 pair-chart checks, and 121 addition triples (including ten identity-sum and eleven tangent cases). These finite checks supplement rather than replace the proof. All proof obligations other than the listed inherited arithmetic inputs are addressed above. No new literal-integer definition is claimed; see [the transfer queue](../../docs/model_transfer_queue.md).

Sources: the three-field reference chart and prime preparation are from v65; the paired chart and Boolean detector are from the direct-index and two-operand manuscripts, which cite the v131, v62, v111 and Bhargava–Burungale inputs. The scaled pole uses only their native-pole equivalence and local obstruction. The group-law and dyadic arguments are elementary on the stated Weierstrass curve.
