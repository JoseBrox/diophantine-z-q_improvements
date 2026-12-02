# Optimization protocol for models and interpretations

Adopted 2 December 2026. This is separate from the literal-integer definition and undecidability-instance metrics. The ordering is lexicographic within each fixed arithmetic/effectivity/degree regime; all nondominated alternatives remain recorded.

## 1. Primary: ambient ring complexity

A model has a Diophantine domain \(D\subseteq\mathbb Q^d\), an injective code, named constants, and addition and multiplication graphs. An interpretation has a Diophantine equivalence relation \(=\) on \(D\), and the arithmetic graphs must be saturated for every choice of representatives. We use **ambient** graphs: every true triple consists of domain members, and any triple outside the domain is rejected. Quotient equality likewise rejects invalid codes. Constants are fixed rational tuples (or specified classes), not existential parameters.

For one relation polynomial with all free coordinates and existential rational witnesses counted, record
\[
 N_D=d+w_D,\qquad N_=2d+w_=,\qquad N_+=3d+w_+,\qquad N_\times=3d+w_\times .
\]
For an injective model, ordinary coordinate equality is implicit and omitted from the maximum. If an ambient equality certificate is useful, give its width separately. The primary metric is
\[
 C_{\rm ring}=\max(N_D,N_=,N_+,N_\times).
\]
No sums over separate defining polynomials are taken. Every entry is an upper bound from a particular construction, not a proof of minimality. Report full profiles, not merely the maximum, and keep relative-to-domain arithmetic counts separate.

## 2. Secondary: solution-preserving uniform translation

A translation \(T\) receives an integer polynomial equation described by an arithmetic circuit with \(k\) original integer inputs and at most \(L\) binary addition, subtraction and multiplication gates; integer constants are allowed as leaves. It outputs one rational polynomial equation, keeping \(k\) identifiable \(d\)-tuples among its coordinates. Projection onto these tuples must be exactly the set of codes of the original solutions, saturated in the quotient case. This excludes the use of a universal undecidability equation that merely hides all the original unknowns in coefficients. Such equations are useful but belong to the separate undecidability-instance metric.

Count all rational coordinates, including the original tuples and all intermediate gate codes. The bound \(N_T(k,L)\) is a worst-case bound for a single uniform algorithm. State the actual construction and a formula or explicit upper bound, not a claimed optimum. Fixed constants are coefficients, not additional variables. A nonconstructively chosen but fixed sufficient integer coefficient may be hardwired into an existence-level algorithm; this must be marked **ineffective specification**. In particular, a family with a fresh ineffective threshold depending on \(k\) or on the input polynomial is not by itself a uniformly specified algorithm for unbounded \(k,L\). Distinguish such per-instance existence bounds from effective uniform bounds.

Compare functions by proven domination on a declared range or asymptotic growth. If bounds cross, preserve both. If a translation needs large coefficients, huge degree, or impractical finite-algebra matrices, record these costs separately; do not hide them in a favorable variable bound. Unrestricted-degree translation can exploit finite algebra merging; a quartic translation must itself remain quartic if claimed in that category. See [translation constructions and bounds](translation_20261202.md).

## 3. Third: total degree

Compare the maximum total degree of the domain, equality where applicable, addition and multiplication polynomials, and report individual degrees when available. Distinguish the quartic and unrestricted-degree frontiers. A quartic sum of squared quadratic residuals is accepted after exact verification of the full system and both arithmetic directions. Other quartic presentations are admissible with an independent proof of their equivalence; the sum-of-squares route is sufficient, not necessary. For a finite determinant prescription record the degree bound given by the actual matrix construction, or a computable prescription and the fact that its numerical bound has not been evaluated. Do not equate the degree of a quadratic row with that of the final sum of squares.

## 4. Fourth: coefficients and presentation

Where comparable, optimize in order the maximum absolute integer coefficient (specify normalization), monomial support, expanded representation size, and arithmetic circuit complexity. Report exact statistics for actual specified coefficients, certified symbolic bounds, or an exact unexpanded specification. A fixture used in checking the polynomial algebra is not a defining specialization. Coefficient parameters are fixed integers, not witnesses; do not count them as polynomial variables. Report separately the translated degree, coefficient growth and compiler cost. Record uncertainty, rather than inventing comparable statistics for different representations.

## Mandatory ledger and verification

Record \((d;N_D,N_=,N_+,N_\times;\deg)\), \(C_{\rm ring}\), translation bound and its uniformity/effectivity, and coefficient/presentation statistics. Include a proof and reproducible verification; label the precise arithmetic inputs as established external theorems, additional conjectures, or retained project inputs not independently reverified. Separate general and ordinary-abc regimes, and distinguish a fixed coefficient known to exist from a computably specified or explicitly evaluated coefficient. Record all guards, zero branches, and outstanding soundness/completeness questions. An improvement to a model does not automatically improve the literal-integer or undecidability-instance record; [the cross-track transfer queue](../docs/model_transfer_queue.md) records possible transfers for a fresh proof and coordinate census.

Historical numbers remain meaningful under the primary metric. The new secondary criterion makes the full profile relevant even when the primary widths are equal.
