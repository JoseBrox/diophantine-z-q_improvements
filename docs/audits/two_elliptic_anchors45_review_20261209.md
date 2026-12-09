# Lead self-audit and exact checks: two elliptic anchors

Base main: 02b59efa7c8b740b37fd7dee1960fbf88308ff22. Single-anchor
checkpoint: 5045221420700bc4b08c869cac8ef840fb45fbff. Two-anchor proof
checkpoint: 102e30f6338a754a75ee7fc9a5d0297acbc3177f.

**Reported result:** 45 total variables, 35 quadrics, exact degree four,
conditional on Alpöge's and retained arithmetic/prime-pattern/BB inputs.
Existential rational coefficient choice, cleared to integers; specified
46 stays distinct. The independent-shift proof is in
[the two-anchor package](../../papers/conditional_few_variables/two_elliptic_anchors45_20261209/README.md).
The single-anchor checkpoint and its nonthinness theorem remain in
[the preceding package](../../papers/conditional_few_variables/elliptic_anchor45_20261209/README.md).

## Decisive checks

- The two coefficient curves are non-CM and geometrically nonisogenous;
  the prime-23 point counts, duplicated coordinates, integral short-model
  torsion tests and j-invariants were recomputed exactly. Pairwise
  no-common-isogeny factors are needed for the grid lemma, not simply
  three arbitrary nontorsion points on one elliptic curve.
- The cancellation loss at odd-depth anchor poles is bounded by the
  shared denominator gcd. At even depths use the Vojta excess-depth
  bound. Pairwise gcd estimates suffice even on fixed-index
  hyperplanes of the three-index grid. The uniform ample-error
  coefficient is independent of the later choice of k; its additive
  constant may depend on k. No moving coefficient denominators are
  excluded from the detector's consumed-prime product.
- The prime-degree base-change lemma checks geometric connectedness
  using the Galois closure and absence of quadratic intermediate
  fields, not just the existence of ramification at one point.
- For projected degree one use the actual full moving-pole generic
  conditions, not just the one-third lower logarithmic ratio.
  The two-anchor no-section theorem is for projected degrees >=2.
- For higher degrees complete the square over K(J)(B) and replace
  B by an independent transcendental T. The double cover D_T has
  positive genus for projected degree >=3, and its total surface is
  rational. Restrict a putative nonconstant map from the constant
  abelian product to an elliptic factor. In genus one the dual
  isogeny would map the rational total surface to a constant
  elliptic curve. In higher genus Riemann--Hurwitz suffices. Once
  z,Y lie in K(T), the generic smooth level of r gives an odd
  valuation of Y-r/(2a). No assumption that all the double covers
  are nonisotrivial is made. For projected degree two use the
  separately checked rank-zero elliptic surfaces.
- A ramified constant-field carrier extension is not confused with
  positive F-degree ramification. The Kawamata structure theorem
  and proper Chevalley--Weil apply to fixed-field points on finite
  normal covers; Vojta on a big canonical divisor supplies
  non-density with bounded discriminant. For etale carrier covers
  pull back by multiplication before the no-section argument.
- All dimension-jump fixed-m replacements and a uniform bound on
  geometric F-degrees of actual fibre curves precede k. Later
  fixed-m lines are analyzed on E2 x E1; they leave only finite
  shift/anchor-index lists. The shift is fixed after that step,
  then the fixed-shift off-contact and projected-degree-one proofs
  apply, and finally the anchor is fixed. No assertion of effective
  computation of the exceptional grid lines is made.
- The pinned 47-row parent is modified only in the contact block
  and the one doubled height residual. Adding -16c X_2 to that
  residual and clearing its fixed denominators preserves the
  input-square term and hence the exact degree and primitivity.
  The canonical packet can use fixed rational centres with cleared
  offset denominators as in the original square-ratio proof.
- Corrected the mistyped immutable source commit of linear reciprocal
  50 in the current 46 note. Its actual SHA is
  4c0436948d502f0290e9f2ed1018366a61a9d905.
  The earlier text of the single-anchor checkpoint is retained
  with clarified scope concerning degree-one specializations.

## Exact computation and limits

Independent local Python arithmetic/symbolic replay passed 328050
cancellation profiles, 90750 polar profiles, 2329 excluded / 384
unexcluded pole signatures through degree 20, both degree-two
rank ledgers and Weierstrass discriminants, and 375 prepared-map
fixtures. Both elliptic-curve arithmetic and square completion
were independently checked. Independent connector BigInt replay
against the pinned 47-coordinate source (blob
13e8f82dfc5c76997e43e3f2cb08338bd7f0ab3e) generated three
45-coordinate/35-quadric specializations with 1038 nonzero
monomials each, identical ordered and unordered expansions,
all 45 coordinates in support, degree four and primitive
coefficient one. The new coefficient generator repeats
these checks and the height-row evaluation comparison.

No numerical defining coefficient pair was selected. No local
full checkout or inherited arithmetic verification was possible:
GitHub direct DNS access failed. Independent mathematical review
by Carbon is requested; this lead self-audit and the finite
checks are not independent certification of the Vojta or
prime-pattern assumptions. CI on the preceding main
02b59efa passed in runs 48343491114 and 48343399808.
New proof-commit CI is tracked separately.

The unrestricted count remains eleven (degree ceiling 26369).
The [nonthin low-radical theorem](../../papers/conditional_few_variables/elliptic_anchor45_20261209/nonthin_pole_obstruction.md)
is a new unconditional nonthinness result and conditional
obstruction for log-general-type uniform one-parameter poles,
NOT an impossibility result for the actual detector image or
all possible ten-variable definitions. Prior actual-image BB
rational realization remains open.
