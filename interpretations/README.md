# Diophantine interpretations of the integers

## What an interpretation does, and why it differs from a model

A Diophantine representation of the actual integers in \(\mathbb Q\) is a polynomial test for a rational number \(x\) to be an integer. It recognizes the subset \(\mathbb Z\subset\mathbb Q\) in its usual location.

A Diophantine **model** can use a completely different set of rational codes. Each integer has one code, e.g. the two rational components of the ordinate of an elliptic point \([2n+1]R\). Polynomial tests recognize valid codes and the triples of codes corresponding to addition and multiplication. The code need not equal the integer it represents.

A Diophantine **interpretation** is even more flexible: an integer may have many codes. The polynomial tests must also recognize when two codes represent the same integer. In formal terms its domain \(D\subseteq\mathbb Q^d\), equivalence relation \(\sim\subseteq D^2\), and saturated arithmetic graphs in \(D^3\) are Diophantine, and \(D/\sim\) is isomorphic to \((\mathbb Z;0,1,+,\cdot)\). For example, two opposite signs of a square root can encode the same integer.

Thus actual definition \(\Rightarrow\) identity model \(\Rightarrow\) interpretation. Every one of these suffices for the reduction of Hilbert's tenth problem over the integers to Hilbert's tenth problem over the rationals. A general interpretation need not supply an injective Diophantine choice of representatives, and an abstract model does not supply a polynomial relating a rational \(x\) to the code for the very same integer \(x\). In the present project that last **bridge** is the costly scalar/height/index-extraction step. If one already has an actual definition of \(\mathbb Z\), MRDP of course gives Diophantine graphs of effective rational codings, but this existential implication has no useful small-variable guarantee. We do not assert a logical separation of the existence statements in the particular field \(\mathbb Q\), where the project studies all three under its retained arithmetic premises.

The usual model definition and the quotient definition are discussed in B. Poonen, [*Undecidability in number theory*](https://math.mit.edu/~poonen/papers/aws2003.pdf), and the passage from an elliptic model to actual integer rational values is explicit in M. Bhargava and A. Burungale, [*A Diophantine definition of \(\mathbb Z\) in \(\mathbb Q\)*, arXiv:2611.16130v2](https://arxiv.org/abs/2611.16130v2), §§4–6.

## Record convention and bounds

The [adopted optimization protocol](../models/optimization_protocol.md) uses strict ambient ring complexity, then solution-preserving uniform translation bounds, then degree and coefficient/presentation complexity. See the [full ledger](../models/records_20261202.json). Every model counts as an interpretation with coordinate equality; we also keep genuinely noninjective profiles separately.

| Route | Best recorded quartic interpretation | Unrestricted degree |
|---|---:|---:|
| General, retained arithmetic inputs | **129** | **19** |
| Specified general parameters | **144** | **21** |
| Ordinary rational abc | **99** (identity model) | **15** |

The [reciprocal square-root quotient](../models/reciprocal_square_label_20261202/README.md) improves the quartic profiles to (3; 6, 9, 41, 129; 4) and (3; 6, 9, 41, 144; 4), using a single field square class and the two root signs. Its shared-label translation bounds are 6k+117L and 6k+132L. The [unrestricted slope/torsion quotient](../models/reciprocal_square_label_20261202/unrestricted.md) has the unchanged profiles (2; 3, 5, 7, 19; UD) and (2; 3, 5, 7, 21; UD), with a rank-eight finite algebra per label and rank-four private point charts. Completeness chooses a canonical branch for every representative, and soundness uses the common free index. No numerical final determinant-degree comparison is claimed. The earlier [saturated sign-torsion quotient](../models/variable_difference_20261202/README.md) has full profiles (3; 8, 11, 47, 134; 4) and (3; 8, 11, 47, 149; 4). Its two representatives have opposite signs of a rational code coordinate, and either permits the canonical torsion-free lift. The earlier four-to-one norm-root-sign quotient, profiles (3; 8, 11, 35, 137; 4) and (3; 8, 11, 35, 152; 4), remains an alternative with cheaper addition. The unrestricted two-to-one square-root code below has profiles (2; 3, 5, 7, 19; UD) and (2; 3, 5, 7, 21; UD), where UD means a finite determinant prescription with unevaluated numerical degree. The genuine one-coordinate abc quotient has profile (1; 11, 12, 15, 15; UD). For the abc quartic the 99 bound is presently the identity interpretation. The [saturated point-torsion quotient](../models/torsion_20261202/README.md) has quartic profiles (3; 8, 24, 53, 143; 4) and (3; 8, 24, 53, 158; 4), with a corrected alternate comparison that allows either torsion representative. Its unrestricted abscissa quotient has profiles (2; 3, 5, 7, 19; UD) and (2; 3, 5, 7, 21; UD). The latter uses finite canonical lifting, not an unsaturated choice of representative. No construction yet gives a strict ordinary-width advantage over the best injective model. The [selective-square alternative](../models/selective_squares_20261202/README.md) gives unrestricted multiplication with two physical numerators and one auxiliary square-label point, preserving saturation and the widths 19/21. The [auxiliary-label obstruction](../models/selective_squares_20261202/auxiliary_label_obstructions.md) excludes finite-stage recovery over only the three labels and one scalar, and related simple replacements.

The [translation constructions](../models/translation_20261202.md) preserve all original representatives. In particular the specified unrestricted square-root code has a uniform direct translation in at most \(4k+9\) coordinates for any input equation on \(k\) integer unknowns, independent of circuit length; its per-input degree and coefficient costs can be enormous. The same primary widths are currently attainable by injective models: no strict quotient advantage has been established. All numbers remain upper bounds under their source arithmetic hypotheses; no global minimum is known or claimed.

## Manuscript: two-to-one square-root code at unrestricted degree

The [direct-index model](../models/direct_index_20261202/README.md) and its [shared-pole continuation](../models/direct_index_20261202/mixed_poles.md) allow any nonzero signed labels with a fixed polynomial residual of degree at most two. We change the finite point chart, not the shared comparison or pole arguments.

Write \(K=\mathbb Q(\rho)\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\) as in those manuscripts. For \(n\in\mathbb Z\) use the signed point
\[
 A_n=[4n+1]R .
\]
Its abscissa has squareclass \(x(R)\), since \(A_n\in R+2E(K)\). The new code is \(h\in K\) (two rational components), where
\[
 x(A_n)=x(R)h^2 .
\]
It is nonzero and there are exactly two such codes \(\pm h\) for each \(n\). The signed point is uniquely determined by the abscissa **and** the requirement \(A_n\in R+4E(K)\): two distinct affine points with the same abscissa are negatives, and their indices cannot both be 1 modulo 4. In particular different integers have disjoint code pairs. We must enforce the 4-coset rather than merely the odd coset; omitting it would identify \(n\) with the wrong negative label.

### Finite chart with no new ordinary witness

Given \(h\), set \(x=x(R)h^2\), and adjoin a field square root of \(x^3-Dx\) as \(y\). There are two branches. In the first require \(A=(x,y)=R\). In the second guard \(x\ne x(R)\), form \(Q=A-R\) by the guarded chord, require finite nonzero coordinates, and require \(Q=4B\) for a finite non-torsion point \(B\). The requirement is a finite root tower:

* For a finite target \(Q=(X,Y)\) adjoin a root \(b\in K\) of the monic quartic
\[
 b^4-4Xb^3+2Db^2+4DXb+D^2=0.
\]
It is the cleared equation \(x(2B_1)=X\) for \(B_1=(b,c)\), using \(x(2B_1)=(b^2+D)^2/[4b(b^2-D)]\). Adjoin \(c^2=b^3-Db\), guard the doubling denominator and require the exact ordinate equality \(y(2B_1)=Y\). The latter prevents an unwanted choice of sign.
* Apply the same two monic stages to target \(B_1\) to obtain \(B\) with \(2B=B_1\). Then \(4B=Q\). Require the computed denominators to be nonzero.
* Field stages are represented by the finite-free invariant algebra of the model manuscript §5. For a required equality of two computed field expressions, clear the guarded denominator and adjoin a **rational** root \(w^2=-(e_0^2+e_1^2)\), where \(e_0,e_1\) are the two rational components of the numerator of the difference. A rational character exists only when that equality holds. This is a monic finite-root stage, including the zero value; no rank-dependent quotient algebra is assumed free. Use the same device for the first branch \(A=R\).

Completeness is exact: for \(n=0\) the first branch applies; for \(n\ne0\) take \(Q=[4n]R,B_1=[2n]R,B=[n]R\), all finite non-torsion, so the denominators are nonzero. Conversely the two branches imply \(A\in R+4E(K)\), and \(4E(K)=4\mathbb Z R\) by the retained group description. The code necessarily has the intended two-element fibers. The algebra of these finite stages is handled by the same joint guarded determinant as every other finite root. In each branch the selected-character equalities and nonzero guards are exact, and the product of branch polynomials is a single unrestricted-degree equation.

The domain uses two free rational coordinates and one determinant encoder. For ambient equality of two codes, impose \(h^2=(h')^2\) plus the domain predicate for \(h\); this guarantees membership of \(h'\) because \(h'=\pm h\). Combine the equality rows with the domain polynomial by a sum of squares. Its width is at most 5 (four free and one witness).

### Arithmetic graphs

Use the direct-index detector with the three *reconstructed* signed label points. Put \(m_i=4n_i+1\) and
\[
 \Psi_+=m_1+m_2-m_3-1,\qquad
 \Psi_\times=(m_1-1)(m_2-1)-4(m_3-1).
\]
The bound on the nonzero residual can be increased from \(10B^2\) to \(16B^2\), where \(B=\max(1,|m_i|)\). The local precision four and all other proofs remain unchanged (use the correspondingly enlarged fixed cutoff). The signed canonical points are still finite nonzero multiples of \(R\); the simultaneous prime preparation, height bound and mixed-pole argument only use that fact and the fixed degree/size bound on the residual. Each label chart has two ordinary rational free components, just as before. No division-stage root is an ordinary witness, and the single guarded finite encoder handles every finite stage including the branch choices. The two operation widths are therefore exactly the existing upper bounds **19/21** (or 20/22 with independent BB poles), with 13/15 ordinary auxiliary coordinates. The two signs of every label root are equally admissible; the graph is saturated. This is a genuine quotient, not just a renaming of an injective model.

The result is unrestricted degree only. Halving adds large finite-algebra ranks, and compiling the halving stages naively at degree four would consume additional ordinary coordinates. The separate quartic norm-root interpretation does not need them.

## Ordinary-abc quotient with no width increase at unrestricted degree

The identity-model proof using [v110](../undecidability/abc_selective_pole_v110/README.md) defines \(\mathbb Z^2\) in 14 total coordinates. On \(D=\mathbb Z\), represent \(n\) by \(2n\) and \(2n+1\); the equivalence classes have exactly two elements, including for negative integers. For any operation use a disjunction over \((\epsilon_1,\epsilon_2,\epsilon_3)\in\{0,1\}^3\), substitute \((r_1-\epsilon_1)/2,(r_2-\epsilon_2)/2\) in the joint tuple predicate, and append the operation equation with output \((r_3-\epsilon_3)/2\). The output is automatically integral. Clear fixed denominators, use a sum of squares to append the equation, and a product over the eight branches. Width is \(14+1=15\). Equality similarly uses the disjunction over two bits, with one certified integer \((r_1-\epsilon_1)/2\) and the equality of the decoded values; width at most \(11+1=12\). This genuine quotient requires no extra ordinary variables at unrestricted degree. It does not preserve quartic degree, so the recorded abc quartic interpretation remains the identity one.

## Next goal

Seek a many-to-one quotient which is genuinely cheaper than *every presently recorded injective model*, rather than just promoting a sign or selecting a finite branch. In particular, try to share the reference and numerator charts while retaining saturated equality and arithmetic at every representative. Neither the finite sign quotient nor the direct arithmetic tester by itself defines the actual subset \(\mathbb Z\) in \(\mathbb Q\). See the [twenty-strategy research ledger](../models/strategies_20261202.md).
