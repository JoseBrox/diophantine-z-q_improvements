# Lead audit: aligned pole classes, core recharts, and relative Vojta

Base main: b4839555d8f27c94c58b9f162fcd640c4df35aab.
Research branch: research/core-compression-20261210.
Carbon was at 5b874ffd2373bf963168b598452e232ed0b0f1c6 at the initial and pre-integration polls; no new submission to integrate. The live mailbox claim is issue comment 7592088665. No other agent branch has been altered.

## Results and exact scope

1. [Aligned BB classes](../../papers/pole_parameters/aligned_bb_pole_20261210/README.md), checkpoint 5553d63957448f7f8169702ad8aaac8e6414c25c.
   The second Kummer vector in the published BB v2 subdivided-star
   construction agrees for its two twists, not only the first class.
   This supplies simultaneous nonzero square plus and minus products
   with the factor 1-b in the latter. The alternate seven-witness
   quadratic pole has local parity soundness, including zero cases,
   and global rational completeness on all prepared scalars. Its
   linear ratio replaces a former product register but an aligned
   square root takes its place. It saves no coordinate. The extra
   simultaneous square cover is dominated by a product of genus-one
   curves on each geometric scalar fiber, so this alignment alone
   cannot give a canonical-big dimension reduction.

2. [Relative general-type pole theorem](../../papers/conditional_few_variables/relative_general_type_poles_20261210/README.md),
   checkpoint ce0197dc3dedf4f57573860194e7665bafede8ba.
   Under fixed-degree Vojta and the retained fast-carrier hypotheses,
   relative canonical bigness forces successful points on a generic
   fast/slow sequence into proper closed loci, lowering the generic
   relative witness dimension. Components failing to dominate the
   base and exceptional fiber jumps cannot support a generic sequence.
   In witness dimension one this leads to the previous finite-cover
   obstruction on the actual canonical image. This is a restriction
   on a specified class of general-type proposals, not a proof of
   realization or a general lower bound for ten-variable definitions.

3. [Core recharts](../../papers/conditional_few_variables/core_recharts_20261210/README.md),
   checkpoint f564a162f5d39b448cb2dcf73788c5eb74a7be6e.
   The six-field ratio secant chart recovers all the old nonzero-input
   point data, including tangencies; an explicit zero-input lift is
   retained. The unequal-weight two-linear detector has a unique
   negative minimum at every consumed odd depth for unit input, and
   the same p^2 comparison. Ordered integer completeness works with
   the direct-product contact, including the case of zero passing-slot
   value. Its additional powers of u and norm scaling have not been
   compiled below the existing core width. The ratio chart is likewise
   width-neutral before successful sharing with the comparison block.
   Do not report either as a smaller defining quartic.

## Verification

The BB proof of its simultaneous congruent-number construction was
consulted directly in v2 (arXiv:2611.16130v2). The descent-vector
calculation is a deduction from that retained theorem, not an
independent proof of its prime supply or Selmer realization.
The finite checker at
[check.mjs](../../computation/core_recharts_20261210/check.mjs),
checkpoint 33637d8bcf9c977c3452ae92d017811031ea652e,
was executed in the connector JavaScript runtime. It passed 600
synthetic binary descent matrices with admissible reciprocity patterns,
one exact BB rational lift, 1,520,289 finite valuation profiles
(including 24,168 even ties and 7,416 passing profiles), and 389
rational secant identities. Run it with node. These are exact finite
regressions, not the general arithmetic proofs. CI is configured to
replay it; full checkout verification is not claimed.

The previous 44-variable proof uses normalized prime-ideal truncated
counting. The secondary Waterloo reading notes agree with that
normalization, but a fresh direct recovery and audit of the original
formal statement has not been completed. No new claim of Lean
certification or independent acceptance of the inherited geometry
is made.

## Record decision and next tasks

The literal record remains 11 unrestricted (degree at most 26,369),
44 quartic, and 35 sextic, conditional on Alpöge's and retained
arithmetic. The relative specified 44 recipe remains subject to its
stated effective premises and independent review. No numerical
defining coefficients have been evaluated. Ordinary-abc records and
other regime tables are unchanged.

Prioritize jointly rescaling the carrier and unequal-weight comparison
to save actual quadratic registers, or identifying a pole witness
with an already-paid quantity while proving full ordered lifting.
For unrestricted degree seek a non-general-type one-parameter
family with a genuinely realized class on the detector image, or
a changed input-linkage architecture. The 38-variable quartic
and sub-eleven unrestricted targets have not been reached.
