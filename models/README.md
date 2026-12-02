# Models of the integers: definitions, records and audit (2 December 2026)

We work with the ring \((\mathbb Z;0,1,+,\cdot)\) in \(\mathbb Q\), with integer coefficients (rational coefficients can always be cleared). A **model** is an injective coding \(\iota:\mathbb Z\to\mathbb Q^d\), whose image \(D\) and transported operation graphs are Diophantine. In an **interpretation** the code may instead be many-to-one; the equivalence relation must also be Diophantine. See [interpretations](../interpretations/README.md).

## Counting protocol

For a relation with \(r\) arguments of dimension \(d\), its width is the number \(rd+w\) of rational coordinates in a single equation, including the free coordinates and the \(w\) existential ones. We require the graph as a subset of the entire ambient affine space, not just of \(D^r\). The record is the maximum of the domain, equality (when needed), addition and multiplication widths. Constants 0 and 1 are named by fixed rational tuples; no quantified parameter is needed. A quartic record means equations of degree at most four, with the difficult operation graph represented by a quartic. It is not a single equation simultaneously listing the whole infinite ring. We do not add the widths of different relations. We record auxiliary counts and code dimensions as well. Relative-to-domain operation graphs are a different, potentially much cheaper, metric.

## Current records — 2 December 2026

| Regime | Quartic: width (code dimension) | Unrestricted: width (code dimension) |
|:--|--:|--:|
| General, retained arithmetic inputs | **148** (2) | **19** (2) |
| Specified general parameters | **165** (2) | **21** (2) |
| Ordinary rational abc | **103** (1) | **15** (1) |

The quartic operation graphs have 131/146 quadratic rows and 142/159 auxiliary coordinates in the two general regimes. Their domain has width 8. The unrestricted direct models have 13/15 auxiliary coordinates in their operation graphs and domain width 3. The independently realized-pole alternative has widths 20/22. Under abc the [shared two-operand certificate](direct_index_20261202/abc_two_operand.md) improves the quartic identity model from 105 to 103 (90 quadratic rows, 100 auxiliary coordinates); the unrestricted width 15 uses the transfer below. These are strict ambient upper bounds, under the retained arithmetic premises; they are not claims of global minimality.

Proof manuscripts: [direct index](direct_index_20261202/README.md), [simultaneous mixed poles](direct_index_20261202/mixed_poles.md), [quadratic compiler](direct_index_20261202/quartic.md), [quotient interpretations](../interpretations/README.md). [Exact compiler and fixture checker](direct_index_20261202/verify_quartic.py); [twenty research strategies](strategies_20261202.md); [machine-readable ledger](records_20261202.json).

For relative-to-domain operation graphs the best transferred bounds are 148/165/52 at degree four and 19/21/11 at unrestricted degree, since the identity-model arithmetic graphs then need just three coordinates.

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
