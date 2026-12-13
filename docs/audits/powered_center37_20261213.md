# Follow-up audit of the Astra 6.3 frontier and the surface-only reduction

13 December 2026. Baseline main: 56deb00cd5f14b5a824a254dd5b838521c9a34ef.
The independent Astra 6.3 work and earlier Sol 6.2/Conics/carrier
reviews are preserved without changes to their claims. This is a
targeted mathematical follow-up, not a second independent proof of
every inherited arithmetic or conjectural result.

## Findings on the baseline

- The [centered 35-variable construction](../../papers/conditional_few_variables/center35_20261212/README.md) and its
  [alternate carrier](../../papers/conditional_few_variables/alternate_carrier_20261213/README.md)
  have 20 carrier slots, three contact slots, five comparison slots
  and seven terminal slots. The count includes the input. Checked
  the two-component field equations, signed secant reconstruction,
  matrix parity inequality, nonzero-source guard and alternate
  zero-input branch; reviewed the fixed-curve leading-unit argument
  and the choice of the inert prime. In particular the linear term
  mu W in the second comparison is essential at nonzero inputs of
  positive valuation. The five-slot matrix and seven-slot terminal
  have a genuine arithmetic role; their row count is not evidence
  of a universal lower bound. The new proof below avoids the
  complicated higher-dimensional cover and small-label sieves,
  rather than claiming to have rederived them independently.
- For the [25-variable sextic](../../papers/conditional_few_variables/plane25_20261212/README.md),
  the cubic common-scale terminal, opposite parity gate, mod-11
  reference guard and signed depth hypotheses were checked against
  the local proof and its prior independent review. This confirms
  why a sextic circuit is not a quartic circuit and why the exact
  reference degenerations must be handled. The full finite-type
  jet/cover proof and external realization theorem are not
  independently reproved in this follow-up.
- For the [11-variable unrestricted construction](../../papers/conditional_few_variables/eight_lines_20261212/shift.md),
  independently reduced the three translated reference numerators
  over Q(t0,b0) after substituting D=(b0^2-t0^4)/4, using the
  monic point relation. Both coefficients divide exactly in all
  three quotients and their weights, together with the original
  multiplier, are 3,3,3,3. The guard product has the stated degree
  increment. The final stated weight 98 gives 1+128*98=12545.
  This confirms the cubic multiplier improvement within the
  inherited determinant construction, not a fresh expansion of
  that rank-128 determinant or an independent proof of the whole
  inherited denominator/selector estimate.
- The [34-variable investigations](conditional_fibers_20261212/quartic_routes_20261213/README.md)
  do not justify promoting a 34-variable polynomial. In particular
  a 19-coordinate unscaled carrier needs its trace computation
  accounted for, the mixed-matrix finite residues require joint
  attainment, and B z^2 in the proposed twisted terminal is
  cubic. The four-variable comparison and the various pencil
  obstructions apply to their stated families, not every possible
  34-variable construction. I leave their larger geometric
  obstructions under their recorded independent-review status.

No contradiction to the three recorded baseline bounds was
found in the portions checked. Keep their existing relative
proof and effectivity qualifications.

## New dimension-limited result

[Powered Center 37](../../papers/conditional_few_variables/powered_center37_20261213/README.md)
has 37 variables, 27 quadrics, and uses fixed-field Vojta only
in dimensions one and two. The previous dimension-two quartic
on the baseline is 39 (Shifted Trace), not the older 44. The
absolute quartic record with four-dimensional Vojta remains 35.

Two new scalar registers square the alternate carrier's rational
norm source once before the contact equations. Its affine plane
source is F=W^8/(Lambda t_c^4). The fixed-field surface argument
gives S<=0.51 h(F)+O(1) and h(W)<=0.38 h(F)+O(1).
The simple-primary lower bound loses at most S/2 plus small
errors to the carrier poles. The explicit rounded margin in
the final height inequality is 3399/10000. The same source
has fixed nonsquare leading unit at a single suitable auxiliary
prime, excluding the whole projected plane exceptional set.
This replaces the joint-period/missing-vector sieve and all
moving threefold calls. The new proof retains the alternate
integer-witness packet, matrix and BB terminal rather than
asserting new global realization.

With the explicit Vojta operations used in the compact audit,
proper carrier exceptions have computable finite rational
point lists by rational simplicity and curve Vojta. The proof
therefore gives both qualitative and relative specified coefficient
choices. It does not evaluate a sufficient numerical Lambda.

At F=Q/Lambda the analogous height budget is borderline:
the sharper elementary height bound can give V<=H/2+small
and the pole charge S/2<=H/2+small. Their sum has leading
coefficient one. A new gain is necessary before deleting
the second scalar register; this is a limitation of that
estimate, not a 36-variable impossibility theorem.

## Exact independent checks in this follow-up

With SymPy 1.14.0, execute the two scripts in Powered Center 37.
The first compiles the 37-variable system at Lambda=307 and
q=1249, checks all 27 quadrics, three exact contact identities,
a full rational zero witness, two equal sparse expansions,
primitive content one, X^4 coefficient one and 25 modular
evaluations. There are 431 terms. The parameters are merely
an illustrative fixture; they do not certify the exceptional
set avoidance for the defining member.

The second performs the generic cubic multiplier divisions,
enumerates all 18 distinct crossings including five triple
points, checks 67,240 auxiliary-lock valuation profiles and
verifies the height coefficients exactly. Its finite valuation
range is a diagnostic; the proofs of the locks at arbitrary
depths are the algebraic inequalities in Alternate Locks §1.

Reproduction:
  cd papers/conditional_few_variables/powered_center37_20261213
  python -B compile_powered.py | diff -u compile_powered.json -
  python -B audit.py

The new argument is lead work awaiting independent mathematical
review. It does not lower 35, 25 or 11 in the unrestricted
dimension regimes, or change any other project track. Its
main advantage is a smaller bound under the strictly weaker
surface-height hypothesis, together with a substantial
simplification of the exceptional-set proof.
