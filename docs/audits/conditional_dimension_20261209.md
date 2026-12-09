# Conditional dimension research: lead audit, 9 December 2026

## Accepted result and current limits

The new three-term paired detector lowers the degree ceiling of the
eleven-variable literal definition from 30,977 to **30,465**, conditional
on Alpöge's and the same retained arithmetic inputs. It preserves the
terminating fixed-anchor prescription under the explicit assumptions.
It does not reduce the number of variables. The current unrestricted,
quartic and sextic counts in this regime remain **11, 47 and 35**, with
the input included. The owner's targets of at most nine unrestricted
variables and at most nineteen quartic variables remain open.

The proof is in
[three_term_pair.md](../../papers/conditional_few_variables/reduction_under10_20261209/three_term_pair.md).
Replace the first two factors by
\(1+cJ_1+c^2E_1^4\). At odd contact valuation its summands have
valuations zero, odd, and two modulo four. Thus there is no cancellation
at the least valuation. The passing-slot bounds are
\(v(J_1)>\mu/2\) and \(v(E_1)>3\mu/8\), and the previous
completeness, foreign-prime and guard arguments still apply. The exact
clearing gives numerator/denominator weights 86/78, terminal root weight
238, and a separating element of weight 238. The rank-128 determinant
therefore has degree at most \(1+128\cdot238=30,465\).

The lead independently rederived the valuation classes, polynomial
clearing, terminal square multiplier, degree ledger and guard transfer.
Both the exceptional-height agent and the quartic agent independently
reviewed the full note and checker and accepted this relative transfer.
The large determinant and numerical sufficient anchor were not evaluated.
Inherited prime-pattern, elliptic, height and prepared-pole premises are
not newly proved by this audit.

## Three additional completed results

1. **Rational descent and a sharp polar estimate.** The
   [new exceptional-branch proof](../../papers/conditional_few_variables/alpoge_new_routes_20261209/README.md)
   shows that a branch taking rational values at infinitely many points
   of the stated dense cyclic orbit descends to the rational function
   field. An explicit CM torsion construction nevertheless makes the
   polar ratio tend to three from above, even for rational branches.
   It supplies examples with ratio below \(7/2\). Therefore rational
   descent alone cannot justify the proposed uniform height contraction
   \(\gamma\le2/7\). This is an obstruction to that estimate on
   arbitrary branches, not a proof that those branches occur in the
   actual exceptional locus or satisfy the receiver. The unrestricted
   agent independently checked the argument, and the lead checked the
   explicit five-torsion cancellation and Galois descent.
2. **Finite fixed norm menus fail on prepared inputs.** The
   [norm-menu theorem](../../papers/conditional_few_variables/reduction_under10_20261209/README.md)
   constructs arbitrarily deeply prepared positive square-denominator
   inputs on which every member of any prescribed finite menu of scaled
   nonsplit quadratic norm tests is locally insoluble. The squareclass
   is chosen after the menu. This does not put those inputs on the
   canonical detector image and does not disprove every smaller pole.
   The lead and quartic agent independently checked the Chebotarev/CRT
   construction, coprimality, valuation-one obstruction and dyadic class.
3. **Actual elliptic cancellation defeats the two-linear shortcut.** The
   [local elliptic construction](../../computation/conditional_quartic_reduction_20261209/README.md)
   gives counterexamples to its proposed local extraction lemma at every
   prime \(p\equiv1\pmod8\), every positive odd scalar depth, and
   every formal depth. A negative slope-error valuation can be hidden
   while the gate is exactly one and the local pole is soluble. The
   lead rederived both Hensel equations, their simple roots, and the
   source chart's local compatibility. This is a local obstruction to
   one modification, not a global rational false input or a general
   lower bound for quartic definitions.

These are completed mathematical statements with explicitly limited
scope. They are retained to prevent repetition of invalid reductions;
none is counted as a smaller defining polynomial.

## Reproducible checks and their scope

Run the four new standard-library checks:

```sh
python -B papers/conditional_few_variables/reduction_under10_20261209/check_three_term_pair.py
python -B papers/conditional_few_variables/reduction_under10_20261209/check_norm_menu.py
python -B papers/conditional_few_variables/alpoge_new_routes_20261209/check.py
python -B computation/conditional_quartic_reduction_20261209/check.py
```

They verify 12 exact quadratic-field clearing fixtures, 3,240 exact
valuation fixtures and all 64 separator vertices; ten scaled norm
obstructions and two CRT progression members; two independent prime
enumerations, ten torsion-stratum counts and exact five-torsion
identities; and 200 local elliptic cancellation lifts modulo \(p^{16}\).
The proofs establish the uniform statements beyond these finite checks.

The recovered baseline was main
`e6686e82c5ec4292dd9b36657158d66c937cc5fb`. Its complete
`python -B scripts/verify.py --full` run and README check passed locally.
The preceding affine-contact degree, separator and 21,148-profile checks
also passed, as did independent exact pullbacks for all four coefficient
systems (47/49 quartic and 35/37 sextic). These tests do not constitute a
fresh independent proof of the retained global arithmetic inputs. The
optional PARI replay is separate from the full command. No PDF source
was changed by this continuation.

The integration checks and exact-head CI disposition are recorded in the
live [record inventory](../../data/record_frontier_20261203.json). The
four new mathematical checks are also registered in the CI workflow.

## Coordination and next research obligations

The work uses `research/conditional-dimension-20261209`, based on the
main SHA above. Carbon's head remains
`e889273c9a097f172772469d3e4bd5ac1185d40d`; its previously reviewed
submission and the corrections recorded in the permanent mailbox remain
in force. Main, Antigravity, the mailbox and all three open PR discussion
threads were rechecked before integration. No newer Carbon submission
was present at that poll. Carbon's active files were not edited.

The next count reduction must supply either a rational-realization
theorem on the actual detector image, a smaller carrier with a complete
witness-order argument, or a new low-degree receiver. Height inequalities
and effective bounds alone do not supply a rational point on a pole
fiber. A different contact construction must also control its actual
exceptional branches; the sharpness examples cannot simply be declared
absent. Preserve the separate ordinary-abc and no-added-conjecture
tracks while pursuing those changes.
