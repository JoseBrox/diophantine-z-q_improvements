# Mixed-pole direct-index transfer: 47/49 rational unknowns

The direct-index model's three-parameter simultaneous pole realization transfers to the fixed-source undecidability construction of [v111](../direct_index_transfer_v111/README.md), [v127](../direct_index_transfer_v127/README.md), and [v129](../direct_index_anchor_v129/README.md). For a fixed integer polynomial \(Q(a,Z_1,\ldots,Z_k)\), with \(a\) a nonnegative integer instance, this gives a computable family in **\(4k+7\) or \(4k+9\) existential rational unknowns**, with the original instance in the coefficients. The total degree is uniformly bounded in \(a\), with an exact finite determinant specification, not an expanded polynomial. This gives **47/49** using the accepted Sun ten-integer source and **51/53** using the older mixed-domain source.

In addition to the v111/v129 premises, this transfer uses exactly the simultaneous mixed-class analytic-rank criterion already retained by the [19/21 models](../../models/direct_index_20261202/mixed_poles.md) and [22/24 literal integer definitions](../../papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md). The former 48/50 and 52/54 BB-independent-pole bounds remain separately recorded without this additional criterion. No ordinary or weak abc hypothesis is added. The general height anchor is ineffective but fixed across every instance; the specified one is computable under the retained effective abscissa and contact-height inputs. These are conditional transfers under the stated project premises, not an independent proof of undecidability.

## 1. Uniformity in the varying instance

Keep the exact integer source \(Q\), the nonzero-label shift branches \(s=0,\ldots,k\) and the guarded square-abscissa point charts of v111. Thus \(A_i=[m_i]P\), \(U_i=[j_i]P\), \(H=[h]P\) on the doubled subgroup of the carrier, with \(Z_i=m_i-s\). The coefficient parameter is \(a\); it is not an ordinary coordinate. Use the computed coefficient point \(A_0=[a+K]P\), where \(K\) will be one fixed positive integer independent of the instance. Put \(m_0=a+K\) and \(B_*=\max(1,|m_0|,\ldots,|m_k|)\).

Let \(D_0\ge1\) and \(C_0\ge1\) bound the total degree and coefficient one-norm of the finitely many polynomials \(Q(a,M_1-s,\ldots,M_k-s)\) **in all their displayed arguments including \(a\)**. In particular these constants do not depend on \(K\). For any false residual \(N=Q(a,m_1-s,\ldots,m_k-s)\), since \(a\le B_*\), one has \(1\le |N|\le C_0 B_*^{D_0}\).

Take the finite logarithm precision \(L=3D_0+1\) of v111 and its guarded rational functions, including the two-slot comparisons divided by \(u^{L-1}\), and the residual \(Q(a,r_1-s,\ldots,r_k-s)/u^{L-1}\). The reference and numerator charts and all original guards remain. The local proof of v111 applies literally: at any consumed prime of any contact argument, provided its physical pole excludes negative odd valuations, the balanced product of tests yields \(p^L\mid N\). In particular no local integrality of a truncated ratio is assumed before multiplying by \(h,h-1\) and subtracting.

## 2. Bounded translations and a fixed height cutoff

Write \(U+\rho V=\sum_{i=0}^k x(A_i)\) and \(\phi(z)=z/(1+z^2)\). Use
\[
 t_0=\lambda,\quad
 t_1=\lambda+20+67/49+\phi(U),\quad
 t_2=\lambda+40+67/2401+\phi(V)
\]
where the last argument is only used in the specified version. Use the ten fixed contacts \(\Theta_0=(2+\Theta)\cup(4+\Theta)\), \(\Theta=\{0,-1/2,-1,1/2399,-32/407\}\), of v111. At real embeddings \(|\phi|\le1/2\), so the contact positions are disjoint between lists. At 7, \(\phi(z)\in\mathbb Z_7\) for any rational \(z\): for a unit denominator this follows because \(-1\) is a nonsquare mod 7; at negative valuation \(v_7(\phi(z))=-v_7(z)>0\). The inter-list position differences therefore have negative even 7-adic valuation \(-2\) or \(-4\). These are precisely the real and 7-adic separation properties of the mixed-pole model.

Include all fixed menu exclusions of that model in the fixed set of consumed primes, together with the finite logarithm coefficient exceptions. Thus the retained ten-contact modular estimate is still \(h(t_j)\le H_* M_j^3\) for the corresponding positive odd radical \(M_j\), with computable enlarged \(H_*\). If the residual is nonzero, \(M_j^L\le C_0 B_*^{D_0}\), hence
\[
                       h(t_j)\le H_* C_0 B_*.
\]
There is a height inequality independent of \(K\) and the varying instance
\[
 B_*^2\le K_1(1+\max_j h(t_j)).
\]
Indeed the original aggregate trace theorem gives \(B_*^2\ll1+h(U)\) for two contacts; the effective arbitrary-length abscissa-sum theorem gives \(B_*^2\ll1+h(U)+h(V)\) for three contacts, with the constants in v111, now applied to \(k+1\) points. For a reduced rational \(z=A/B\), \(h(\phi(z))=\log(A^2+B^2)\ge2h(z)\). Apply the usual height triangle inequality to the differences \(t_1-t_0-20-67/49\) and, when present, \(t_2-t_0-40-67/2401\). This proves the claimed bound with one constant \(K_1\), effective in the specified version.

Choose \(K>K_1(1+H_*C_0)\), fixed once for the given source polynomial. A false residual would imply
\[
 K\le B_*\le K_1(1+H_*C_0),
\]
a contradiction. The original source therefore holds. This avoids an ineffective choice depending on each input instance and avoids the coefficient-norm dependence on a newly chosen anchor. The fixed ineffective \(K\) for the two-contact route may be hardwired in the existence proof of a computable reduction, exactly as the fixed ineffective exponent of v111; the specified route computes it. No unknown stands for \(A_0\) or \(K\).

## 3. Shared physical poles and completeness

Use precisely the physical contact pole inputs \(e_j\) of v111, with \(u_j=G(t_j)/(t_j+1)^{10}\), the original balanced product, and \(e_j=7u_j[16/(101(1+u_j)\operatorname{Tr}(W_j^{-1}))]^2\). For the first two replace their independent product poles by the **three-parameter mixed-class predicate** of [the simultaneous-pole theorem](../../papers/pole_parameters/mixed_class_simultaneous_20261125/README.md), as in the direct-index model. Use the fixed 121 choices of the menu multipliers \((33/7)(m/H_0)^2,(33/7)(n/H_0)^2\), \(H_0=101^4\), \(m=13448+\ell(17^2 41^2)\), \(n=2890+\ell(17^2 41^2)\), \(0\le\ell\le10\). The remaining third pole, if used, is the original independent BB product pole. The mixed-class local obstruction excludes negative odd valuations of the physical \(e_0,e_1\) outside the fixed multiplier supports. These supports were included in the height exclusions before choosing \(K\). The local proof and height contradiction do not use positivity of arbitrary witnesses beyond their retained guards.

For a genuine integer solution, fix its branch, all points \(A_i\), and the coefficient point \(A_0\). Choose the simultaneous prime pattern with the all-sign order congruences, fixed-place preparation, and the negative even 7-adic differences described in section 2. All point denominators, label factors, and position differences now form a finite *temporary* avoidance set; none is silently added to the soundness exclusions. At each selected prime the corresponding \(u_j\) has valuation one and the canonical numerators \(U_i=[hm_i]P\) have exactly the required two-slot formal logarithm congruences of v111. The order \(L\) gives the needed precision even for the full input polynomial \(Q\); its exact integer residual is zero. Thus every selected physical \(e_j\) has valuation one by the balanced-product proof.

The local and real preparations at the finitely many specified places give \(u_j\to1\), bounded raw functions, \(W_j\to1\), and \(e_j\to112/10201\), as in v111. At foreign primes the exact ten-linear-factor prime factorization and even denominator exponent give even valuations of \(u_j\), hence of \(e_j\) away from seven; the negative odd valuation argument of v111 also applies. Therefore the exact squareclasses of the first two \(e_j\)'s are \(7A,7B'\), with \(A,B'\) the products of their ten assigned primes. At distinct lists the mutual Legendre symbols are \(+1\), by the quadratic reciprocity calculation of the mixed-pole model using the same fixed shifts and avoidance congruences. This depends on the inter-list differences and not on the number of point roles or the residual polynomial. The common class after scaling is 33; the marker congruences, fixed-place preparations, opposite-prime exclusions by the eleven-entry menus, and the simultaneous-rank theorem apply verbatim as in sections 2–3 of that model. In particular the prepared inputs have square reduced denominators and the required complementary squareclass conditions. This supplies all three ordinary shared-pole parameters and their finite roots. The remaining BB pole is prepared independently. Thus every integer solution has rational witnesses, without an extra simultaneous-realization hypothesis.

## 4. Exact finite-algebra prescription and census

The source integer-polynomial circuit and guarded finite stages of v111 are unchanged except for the computed coefficient point and the rational functions specified above. For each of the \(k+1\) shifts and each of the 121 marker pairs, adjoin the same \(2k+1\) rank-four point algebras and the three quadratic stages of the mixed-class predicate (one further quadratic stage if the third contact is used). The ranks are \(4^{2k+1}2^3,4^{2k+1}2^4\). All square-root equations with rational-function coefficients are made monic by the usual denominator scaling, with the original denominators guarded at the chosen character. Apply the [one-coordinate guarded finite-algebra encoder](../papers/joint_finite_algebra_encoder.tex) to each branch, then multiply the branch polynomials on the same variable list. The total ordinary coordinates are
\[
 (4k+2)\ \text{point components}
 +1\ \text{slope}+3\ \text{joint-pole parameters}
 +(0\text{ or }2)\ \text{third-pole parameters}
 +1\ \text{encoder}.
\]
This gives \(4k+7\) and \(4k+9\). The branch count, rank, logarithm precision and all fixed exponents are independent of \(a\). As in v111, the degree is bounded uniformly in \(a\); a numerical bound can be computed from the actual multiplication-matrix degrees by the encoder formula, not from the point count alone.

The accepted Sun source \(k=10\) and published mixed-domain source \(k=11\) give the announced 47/49 and 51/53. See v111 and the [Sun review clarification](../../docs/audits/sun_september_20261124/README.md) for the source reductions. The analytic-rank inputs of the mixed-class theorem are retained here in addition to the old BB-only route; the latter's counts are not withdrawn. This transfer preserves the undecidability-instance convention: all ordinary variables are existential and the nonnegative instance is a coefficient. It is not a new literal-integer definition or a new ambient multiplication-graph record.
