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

## Second checkpoint: stronger estimates and the remaining contact gap

The continuation after main
`d73b1992ed1a1d2c769fdd395fdc11141fc6dd7e` adds three completed
results. The variable counts and the degree-30,465 record are unchanged.

1. The [fourth-order paired comparison](../../papers/conditional_few_variables/reduction_under10_20261209/fourth_order_pair.md)
   replaces the error test by
   \((XS_U-S_H)^2x(H)x(U)\). Its all-depth argument handles
   arbitrary input valuation, mixed formal and two-torsion reductions,
   zero errors and reference indices divisible by the consumed prime.
   It gives \(X-m\in p^4\mathbf Z_p\), with the original
   ordered preparation and no additional ordinary coordinate. Its
   quartic compilation is a separate problem; the direct proposed
   lift adds registers, so no quartic saving is claimed.
2. The [reduced-polar theorem](../../papers/conditional_few_variables/alpoge_new_routes_20261209/contact_followup.md)
   proves \(p-q\ge2d\) for \(g=f^4+f^2r\), where
   \(d\) is the total polar bidegree of \(f\), \(p\) the
   polar bidegree of \(g\), and \(q\) its reduced-pole
   bidegree. Together with \(2Q_g\le D_g+D_f\), this yields
   \(2(p-q)-(5/2)d\ge(3/10)p\). The denominator radical of
   \(B+8g\) is bounded by the fixed reduced-pole height,
   uniformly in positive integral \(B\). The actual positive
   scalar supplies the required uniform lower height bound. A
   resolved four-by-four Kummer contact calculation gives the desired
   radical estimate **off its proper Vojta exceptional set**, with
   a uniform positive absorption margin. Its exceptional curves and
   the revised ordered witness construction are still unresolved.
3. The [explicit Kummer section](../../papers/conditional_few_variables/alpoge_new_routes_20261209/kummer_section_counterexample.md)
   shows why nonisogeny alone cannot remove those exceptions. The
   split quartics \((x^2-1)(x^2-64)\) and
   \((y^2-961)(y^2-1024)\) agree on
   \(x=t-240/t,\ y=t+240/t\). Thus their product is a square
   and their normalized sum is \(t-16\), covering every
   rational center greater than four on the nonzero contact open.
   Both associated elliptic curves have good ordinary reduction at
   13, with counts 8 and 16 and different geometric endomorphism
   fields. This proves geometric nonisogeny. It is not a full false
   witness for any defining polynomial, and it does not exclude
   every choice of quartics.

The lead independently checked the decisive local cases, divisor counts,
both blowups at each sum-pencil base point, positivity and denominator
normalizations, the Laurent section identity and the two finite-field
counts. The unrestricted agent independently reviewed the reduced-polar
and Kummer contact argument. Both the quartic and height-route agents
independently reviewed the fourth-order comparison, including the
nonunit-input and index-divisibility cases. The finite-field endomorphism statements in
Sutherland's cited lecture were reopened and checked, including the
distinction between the base-field and geometric endomorphism algebras.

Additional exact checks pass: 23,590 mixed local profiles, 720 formal
profiles and 27 rational elliptic fixtures for the comparison; 237,731
pole profiles, 235,265 degree triples, five blowup identities and 19,655
rational height fixtures for the contact estimates; and independent
enumerations of both finite-field point counts for the section. These
checks supplement the proofs and have their precise scope printed in
their outputs.

The six-coordinate rational quotient source was also re-examined. Its
existing CRT theorem gives actual false inputs with arbitrarily large
quotient indices. A complete growth constraint costing at most three
additional ordinary coordinates would reach nine, but no such relation
has been obtained. Effective height bounds cannot replace its missing
rational-realization proof. The basic eight-by-four simple-contact
inequalities likewise do not provide the new four-by-four estimate on
all slopes. Neither shortcut is promoted to a record.

Both GitHub Actions runs on the first integration head passed, including
the new mathematical checks and the repository's existing gates. Exact
run IDs are 48284445345 and 48284438850. Subsequent-head verification is
recorded separately; this success is not a claim about a later commit.
