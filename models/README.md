# Models of the integers: definitions, records and audit (2 December 2026)

We work with the ring \((\mathbb Z;0,1,+,\cdot)\) in \(\mathbb Q\), with integer coefficients (rational coefficients can always be cleared). A **model** is an injective coding \(\iota:\mathbb Z\to\mathbb Q^d\), whose image \(D\) and transported operation graphs are Diophantine. In an **interpretation** the code may instead be many-to-one; the equivalence relation must also be Diophantine. See [interpretations](../interpretations/README.md).

## Refined optimization protocol (adopted 2 December 2026)

We optimize lexicographically: first \(C_{\rm ring}=\max(N_D,N_=,N_+,N_\times)\) for strict ambient relation graphs; second a solution-preserving uniform translation bound \(N_T(k,L)\); third maximum total degree; fourth coefficient height, monomial support, expanded size and presentation complexity. An injective model omits the equality predicate (ordinary tuple equality). All free coordinates and existential witnesses count. An interpretation must be saturated and reject invalid codes. Separate the actual integer definition and existential-only undecidability metric. See the [complete adopted protocol](optimization_protocol.md) and [translation proofs](translation_20261202.md), including the exact meaning of uniformity, coefficients and effectivity.

## Current records — 2 December 2026

Profiles are \((d;N_D,N_=,N_+,N_\times;\deg)\); UD is the exact finite determinant prescription with unevaluated numerical degree bound.

| Regime | Quartic profile | \(C_{\rm ring}\) | Unrestricted profile | \(C_{\rm ring}\) |
|:--|:--|--:|:--|--:|
| General, retained arithmetic inputs | (3; 8, –, 47, 134; 4) | **134** | (2; 3, –, 7, 19; UD) | **19** |
| Specified general parameters | (3; 8, –, 47, 149; 4) | **149** | (2; 3, –, 7, 21; UD) | **21** |
| Ordinary rational abc | (1; 52, –, 99, 99; 4) | **99** | (1; 11, –, 15, 15; UD) | **15** |

The [variable-difference construction](variable_difference_20261202/README.md) gives 115/128 quadratic rows for multiplication in the two general regimes (125/140 auxiliary coordinates), 61 rows for addition (38 auxiliaries), and six for the domain (five auxiliaries). The previous [scaled residual construction](torsion_20261202/README.md) remains an alternative with widths 137/152 and 35-variable addition, using a different code. The [shared numerator abc graphs](shared_numerator_20261202/README.md) use 88 quadratic rows and 96 auxiliary coordinates; they compare both inputs with one physical numerator. The same 134/149 counts are attained by a new saturated two-to-one sign-torsion quotient with ambient equality width 11. Its representative set is invariant under translation by (0,0), permitting the canonical torsion-free lift for either sign of the code. The compressed two-coordinate alternative has multiplication width 140/155. The genuine point-torsion quotient now has saturated completeness, with quartic profiles (3; 8, 24, 53, 143; 4) and (3; 8, 24, 53, 158; 4), and unrestricted profiles (2; 3, 5, 7, 19; UD) and (2; 3, 5, 7, 21; UD). The [selective-square construction](selective_squares_20261202/README.md) replaces the three general unrestricted multiplication numerators by two, using an auxiliary square-label point. The primary 19/21 widths are unchanged; a net numerator-related coordinate saving and a strict quotient advantage remain open. Unrestricted multiplication widths are unchanged, but addition needs only 7 variables (one finite selector). Independent-pole alternatives have multiplication widths 20/22.

| Regime | Quartic uniform \(N_T\) bound | Unrestricted uniform \(N_T\) bound |
|:--|:--|:--|
| General | \(8k+128L\) | \(2(k+L)+12L_\times+1\) |
| Specified | \(8k+143L\) | \(\min(2(k+L)+14L_\times+1,4k+9)\) |
| Ordinary abc | \(98\lfloor k/2\rfloor+52(k\bmod2)+L\) | \(13\lfloor k/2\rfloor+10(k\bmod2)+1\) |

These are stated construction bounds, not minima. The general unrestricted \(4k+7\) per-input existence statement has a new ineffective coefficient for each polynomial, hence is not asserted as a uniform effective compiler. For all gate-based bounds the fixed sufficiently large coefficient can be hardwired; if it is ineffective, its numerical specification is not claimed. For the gate-sensitive counts replace \(L_\times\) by \(L\) to obtain the worst-case \(k,L\) bound. All specified constructions retain their effective arithmetic inputs. The determinant recipe is exact, with a branchwise degree formula in the translation note; the enormous numeric degrees and coefficients have not been evaluated.

The [machine-readable ledger](records_20261202.json) records full profiles, coefficients, alternatives, degree and proof provenance. The [general compiler](variable_difference_20261202/compile.mjs), [abc compiler](shared_numerator_20261202/compile.mjs), and their [general](variable_difference_20261202/verification.json) and [abc](shared_numerator_20261202/verification.json) verification receipts record the quadratic and expanded coefficient counts. For relative-to-domain operation graphs the best transferred bounds are 134/149/52 at degree four and 19/21/11 at unrestricted degree, since the identity-model arithmetic graphs then need just three coordinates.

Earlier proofs: [direct index](direct_index_20261202/README.md), [mixed poles](direct_index_20261202/mixed_poles.md), [previous quartic compiler](direct_index_20261202/quartic.md), [two-operand abc certificate](direct_index_20261202/abc_two_operand.md), [quotient interpretations](../interpretations/README.md), and [twenty research strategies](strategies_20261202.md). See the [cross-track transfer queue](../docs/model_transfer_queue.md) before applying a model change to the literal integer definition or undecidability records. None of the current model improvements alone proves a new literal-integer definition.

## Initial audit: inherited identity models

If \(F(x,\mathbf w)=0\) defines \(\mathbb Z\) with \(N\) total variables, take \(D=\mathbb Z\subset\mathbb Q\). The graph for either operation has two copies of the defining predicate (for the first two arguments) and \(z=x+y\) or \(z=xy\). Membership of \(z\) follows. For an unrestricted-degree finite-algebra source with \(N-2\) ordinary auxiliary coordinates and one determinant encoder, combine the two finite algebras and their guards and use **one** encoder; then append the operation equation by a sum of squares. This gives \(2N\) coordinates. With a quadratic-system source concatenate its quadratic rows and the operation row, then sum their squares: \(2N+1\), not degree eight.

| Existing source (additional hypothesis) | Defining width, degree 4 / unrestricted | Ambient identity-model width, degree 4 / unrestricted |
|---|---:|---:|
| General, retained arithmetic inputs, ineffective fixed parameters | 161 / 22 | 323 / 44 |
| Explicitly specified general parameters | 175 / 24 | 351 / 48 |
| Ordinary rational abc, retained inputs | 52 / 11 | 105 / 15 |

The last unrestricted bound improves the generic 22: the [selective-pole tuple theorem v110](../undecidability/abc_selective_pole_v110/README.md) defines \(\mathbb Z^2\) in \(3(2)+8=14\) total coordinates. Add one output coordinate and one operation equation, without an additional witness. These identity-model bounds are also interpretation bounds. The single-input relation uses the existing record. Older smaller-variable definitions under the additional odd-mass (OM) hypothesis are a separate conjectural category, not replacements of the general records.

Sources: [mixed-class finite determinants](../papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md), [161/175 projective contact quartics](../computation/projective_contacts_20261126/README.md), [joint finite-algebra encoder](../undecidability/papers/joint_finite_algebra_encoder.tex), and the main [current record table](../README.md). The [undecidability records](../undecidability/README.md) do not themselves give small arithmetic graphs: their instance is in the coefficients and they count only existential unknowns. However [v111](../undecidability/direct_index_transfer_v111/README.md) is a direct arithmetic tester, not merely an undecidability theorem, and is the natural source for models not requiring identification of an elliptic index with a rational input.

## Main repository audit

The main project is [elliotglazer/diophantine-z-q](https://github.com/elliotglazer/diophantine-z-q). Its README's Version 22 release (28 November 2026) adopts the explicit 175-variable quartic, hence gives the 351-variable identity model above, and retains the use of Bhargava–Burungale v2, Theorem 2.3, for completeness. The older 195/229-variable quartics do not improve these identity-model transfers. The published project is credited for the underlying elliptic-index comparison and the direct construction; the improvements repository supplies the smaller circuits. The main README does not present a separate variable-width table for model/interpretation graphs. The source of [manuscript v22](https://github.com/elliotglazer/diophantine-z-q/blob/main/manuscripts/quartic_v22.tex), in particular its construction, scalar-anchor, comparison, completeness and quadratic-table sections, was also inspected for the current 175-coordinate construction. This audit covers current frontier documents and their relevant transfer mechanisms, not a fresh independent proof of every archived arithmetic dependency.

## Literature and attribution

* \(\mathbb Z\mathbb Q\) Diophantine Project contributors, *\(\mathbb Z\) is Diophantine in \(\mathbb Q\)* (2026), [main repository](https://github.com/elliotglazer/diophantine-z-q); [improvements repository](https://github.com/JoseBrox/diophantine-z-q_improvements).
* M. Bhargava and A. Burungale, *A Diophantine definition of \(\mathbb Z\) in \(\mathbb Q\)*, [arXiv:2611.16130v2](https://arxiv.org/abs/2611.16130v2), especially §§2, 4–6 (pole realization, arithmetic on a model, and the passage to actual rational integers). The preprint is an inherited arithmetic source, not a newly independently established theorem in this note.
* B. Poonen, *Undecidability in number theory*, [author's manuscript](https://math.mit.edu/~poonen/papers/aws2003.pdf), discussion of Diophantine models and interpretations.
* Z.-W. Sun, *86 unknowns for Hilbert's tenth problem over the rationals*, [arXiv:2610.20691v2](https://arxiv.org/abs/2610.20691v2) (19 October 2026), Theorem 4.1, used only in the stronger prime-pattern form and compatibility established in the project's source notes.

The exact status of each new direct-model construction is recorded separately. No global optimum is asserted.
