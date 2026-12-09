# Conditional dimension research: lead audit, 9 December 2026

## Current result and limits

The completed continuation lowers the eleven-variable degree ceiling
from 30,977 to **26,369**, conditional on Alpöge's and the retained
arithmetic inputs. The current counts remain **11 unrestricted,
47 quartic and 35 sextic**, including the input. The new 45- and
46-coordinate quartic systems have integer completeness, but their
global soundness is open. The requested nine-variable unrestricted
and nineteen-variable quartic bounds have not been established.

The sections below preserve the chronological checkpoints, proofs,
independent reviews and exact verification scope. The fourth checkpoint
proves the current degree record; the fifth and sixth contain the
contact-height results, candidate systems and final route restrictions.

## First checkpoint: degree 30,465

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

## Third checkpoint: a better contact choice and arbitrary precision

The continuation after main
`7d4cd8f33c1399a671d3aef551c8e9d833d43cce` adds two positive
construction lemmas, a precise reconstruction restriction, and a
primary-source audit. Counts remain 11 unrestricted, 47 quartic and
35 sextic, conditional on Alpöge's and the retained inputs. The
unrestricted degree record remains 30,465.

1. The [split-quartic choice theorem](../../papers/conditional_few_variables/alpoge_new_routes_20261209/low_degree_sections.md)
   supplies monic quartics with distinct integer roots for which the
   Kummer sum map has no nonboundary rational section or bisection.
   The proof resolves the genus-three pencil, checks relative
   minimality and at most seventeen singular fibers, and applies
   Tan's classical function-field height theorem to bound the relevant
   rational curves by polar degree 473. On one fixed Kummer surface
   these curves form a finite union. Moving both pairs of poles along
   a dense cyclic subgroup avoids it. Explicit nonisogenous elliptic
   factors with rational nontorsion points make the selection rational;
   a finite polynomial-system test gives a terminating search. No
   successful multiple or numerical contact pair was computed. Other
   contact exceptional curves and the revised ordered realization
   remain open.
2. The [arbitrary-precision paired construction](../../papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md)
   replaces the slope by a rational jet for the reciprocal formal
   logarithm. For each fixed integer \(N\ge0\), after a fixed
   finite enlargement of excluded primes, every consumed prime gives
   \(X-m\in p^{4N+4}\mathbf Z_p\). The individual formality
   factor \(1+cF_H+c^2F_U^2\) also deletes the input multiplier
   \(((1+X^2)/X)^2\) and shared scalar guard. The normalizer is
   simply \(1+c\operatorname{Tr}W/(\operatorname{Nm}W+1)\).
   The infinite-tail denominator bound, arbitrary-input extraction,
   index subtraction without division, selected-prime and foreign-prime
   preparation, and homogeneous exclusion of zero normalizer are
   proved. All expressions use the same ordinary coordinates. A new
   degree or quartic ledger is not asserted.
3. The [contact-reconstruction theorem](../../papers/conditional_few_variables/contact_reconstruction_limits_20261209/README.md)
   proves that any fixed rational reconstruction, or relevant
   irreducible finite polynomial relation, preserving canonical
   witnesses for infinitely many distinct integers must descend to
   \(\mathbf Q(X,A)\). The contact height is already negligible
   relative to the reference-index height for every successful selected
   family; two moving-curve applications and regular function-field
   descent give the conclusion. This includes sparse one-per-input
   choices. Earlier-data contacts, coupling to free pole data and
   noncanonical architectures remain outside the restriction.
4. The [primary-source recovery](alpoge_source_recovery_20261209.md)
   authenticated the original public archive against its authorized
   SHA-256. Relative abc, fixed-degree Vojta and rational-pair injection
   were directly reread. The latter is a statement about rational
   pairs; the audit refines the earlier packing summary and proves why
   it does not supply rational or finite algebraic decoding of the two
   original coordinates. The archive still consists of assumed
   statements with `sorry`, not certified proofs.

The lead independently checked the decisive steps of all four results.
The unrestricted agent independently reviewed the full contact choice
and terminating selection. The height agent reviewed the jet and its
guard-free normalizer. Both the quartic and height agents reviewed the
contact descent; the quartic agent checked the recovered primary
statements and the pairing argument. Tan's theorem and Sutherland's
Nagell--Lutz and finite-field theorems were reopened in primary sources.

Exact checks pass for the intersection ledger, both elliptic doubles,
integral short-model transforms, independent point counts at 23 and
Laurent quartic conversions. The jet checker verifies orders zero
through eight, 540 finite tail fixtures, 5,808 parity fixtures with 618
passing formality cases, 2,880 depth profiles and 60 exact elliptic
fixtures with positive and negative multipliers. Uniform analytic and
geometric statements follow from the proofs, not these finite counts.

The quartic review found that the current 47-variable circuit already
has neither the old input multiplier nor its shared scalar guard.
Their deletion in the unrestricted receiver therefore saves no variable
there. The direct new quadratic lift is more expensive, and no smaller
complete quartic is promoted. The next acceptance gates remain a
complete contact exceptional-set argument, an ordered supplier and pole
realization, and the final literal coordinate ledger.

Both CI runs on the second checkpoint passed: 48289185884 and
48289181425. The final candidate's local checks and exact-head CI are
tracked separately in the inventory and the research mailbox.

## Fourth checkpoint: discard denominator primes and lower the degree

The [denominator-discard theorem](../../papers/conditional_few_variables/denominator_discard_degree_20261209/README.md)
lowers the unrestricted ceiling to **26,369 in the same eleven total
rational variables**, conditional on Alpöge's and the retained inputs.
It uses the original slope comparison and precision modulo the square
of each consumed prime. The higher logarithm jets are not required for
this degree improvement. The ordinary-abc degree 63,745 and the 47- and
35-variable quartic and sextic counts are unchanged.

The new receiver replaces the old input multiplier by \(X^{-2}\) and
deletes the shared scalar guard. At a consumed prime where the input is
integral, the paired formality and comparison proof still gives
\(X-m\in p^2\mathbf Z_p\). Discarding all other consumed primes costs
at most \(h(X)\) in logarithmic radical. The signed-anchor estimate

\[
 R\ge\frac{6621}{48500}H+\frac85h(X)-C
\]

therefore leaves a positive comparison set independently of the
terminal equation. A false input would also satisfy
\(R\le\frac32h(X)+\frac12\log(1+|m|)+O(1)\). Their difference retains
the positive coefficient \(1/10\) of \(h(X)\); the old quadratic
index-height bound contradicts a sufficiently large fixed anchor.
The same effective threshold construction applies after taking common
upper bounds for the fixed constants. No additional rational-point
existence premise is used.

The canonical prime supplier already avoids the prime divisors of each
nonzero integer input. Every selected prime is therefore retained.
The trace quotient is a unit at those primes, integral at all foreign
positive-odd scalar places, and tends to one at the prepared places.
The zero normalizer is excluded by odd valuation of the cleared first
terminal factor before dividing; zero terminal roots otherwise remain
allowed. These facts give the unchanged ordered BB realization.

The polynomial-clearing weights are \(82,78,164,178,412\) for the
numerator, denominator, norm sum, normalizer numerator and terminal
polynomial. The terminal-root weight is 206. All 64 vertices of the
separator box give residual weight at most 190, so the separating
element uses \(D_*E_{190}T_*+23^kq\). Rank 128 then gives
\(1+128\cdot206=26,369\). All original point and contact guards remain.

The lead independently rederived the radical loss, strict height
margin, homogeneous terminal clearing, and all 64 separator vertices.
The height-route agent independently accepted the complete transfer
after rereading the signed-anchor and separator proofs and replaying
the checker, including mixed local cases, the zero normalizer,
primitive index subtraction and selected/foreign-prime completeness.
The exact checker passes 12 quadratic-field clearing fixtures,
13,670 mixed valuation profiles, 3,456 trace-gate fixtures (1,074
passing), the complete degree ledger and all separator vertices.
These are reproducible finite checks supporting the proof, not an
independent verification of the inherited global arithmetic. Numerical
evaluation of a sufficient anchor and expansion of the defining
determinant remain outstanding. The new proof is pinned in the
following record-index checkpoint after independent review.

## Fifth checkpoint: shorter contacts and the exceptional-curve height steps

The continuation from
`aaa7199bc4eeb506a84cd0b67eb24c9681a5b378` integrates five reviewed
results. The defining-polynomial record remains **11 unrestricted
variables at degree at most 26,369, 47 quartic variables and 35 sextic
variables**, conditional on Alpöge's and the retained arithmetic inputs.
The ordinary-abc and no-added-conjecture rows are unchanged. In
particular the new 45- and 46-coordinate systems below are not record
rows.

### A uniform logarithmic ratio on rational contact curves

The [universal pole-choice theorem](../../papers/conditional_few_variables/universal_low_pole_contacts_20261209/README.md)
works on one fixed logarithmic fourfold over the pole-parameter surface.
The two explicit blowups give `K_V+D=rho^*N` on the good parameter
open, where N is nef and big. The global discrepancy is supported over
bad parameter fibers and has bounded height on each fixed good fiber.
Kodaira's lemma supplies a fixed comparison with an ample divisor.

The supplied all-degrees Vojta clause fixes its proper exceptional set
before both the extension field and the finite set of places. This
order was checked in the recovered primary statement. On the
normalization of any rational contact curve outside that exceptional
set, move one of its q punctures to infinity and take ordinary positive
integer parameters. The exact norm-product argument bounds the
truncated count by `(q-1)h(n)+O(1)`. With the fixed choice of epsilon in
Section 6 of the proof, Vojta gives `q-1>=3 ell/4`, where ell is the
total polar degree. The distinction `e=deg M<=ell` is retained.

After shrinking the parameter surface, positive-genus exceptional
families have no rational fibers. Rational families on the fixed K3
surface have constant curve image; otherwise they would make it
uniruled. There are finitely many such images. Moving poles away from
their finite branch and intersection conditions makes all their poles
simple and disjoint. Nonisogeny of the fixed elliptic factors gives
projection degrees at least two. The dense cyclic parameter orbit then
supplies rational pole parameters, and a common scaling makes both
quartics monic with distinct integer roots. Thus every rational
contact curve has

    e>=4,             (q-2)/e>=1/2.

Both the height-route and unrestricted agents independently accepted
the final strengthened Section 6, including the field normalization,
fixed-denominator norm estimate, uniform exceptional-set quantifiers,
specialization, and ell/e distinction. The lead independently derived
the same inequalities. This is a conditional existence theorem, not an
evaluated quartic pair or a new effectivity claim. Moving
positive-genus contact exceptions still require their own estimates.

### Uniform mass and the freely varying input

The [fixed-curve mass theorem](../../papers/conditional_few_variables/alpoge_new_routes_20261209/fixed_curve_contact_mass.md)
proves `h(mu(Q))+n^2 << R+1` uniformly in the positive integer
translation B, outside a finite forbidden set of B-values, along a
fixed nonconstant function on a dense abelian orbit. The logarithmic
line-bundle injection is checked on a resolution, including divisors
where pole cancellation occurs. Its decisive identity is

    omega_S wedge dmu = omega_S wedge d(mu-8g).

The resulting effective difference of log-canonical divisors supplies
the positive curve-height contribution. Equal-degree curve heights
are not incorrectly identified up to O(1); the proof uses a strict
positive-degree comparison.

The fixed exceptional-cover analysis uses Kawamata's product
decomposition after a finite etale cover and the bounded-degree
Chevalley--Weil discriminant estimate. The lead reopened the primary
papers and checked the normality, finiteness, ramification, and field
normalizations. All covers and exception menus are chosen before B.
Nonconstant etale branches have finitely many integral values along
the dense orbit under Vojta; constant branches give finitely many
forbidden translations. The conclusion excludes the case of a
constant source function from its claimed n-squared bound.

The separate [high-anchor theorem](../../papers/conditional_few_variables/alpoge_new_routes_20261209/high_anchor_free_input.md)
handles finite source-index fibers where X remains free. If
`delta=2g(C)-2+q_mu>0`, `e=deg mu`, and an even `k>=4` satisfies
`k>e/delta`, then

    mu(Q)=B+8(X^k+r_0 X^2),       r_0>=0,

together with the bounded-degree discriminant estimate implies
`h(mu(Q))+h(X) << R+1`, uniformly in B. Away from a fixed set of
primes the truncated pole count is at most
`log rad Den(X)<=h(X)`. Positivity gives
`h(mu(Q))>=k h(X)-O(1)` and `h(mu(Q))>=log B`, so curve Vojta
absorbs the input term with a strict positive margin. The finite curve
exception has bounded height and causes no missing case.

The order is contact menu, then anchor exponent, then source covers
and finite carrier indices, then comparison precision, and finally B.
This avoids selecting the exponent using an exceptional set that
depends on the later translation. For the rational curves above,
`delta/e>=1/2` allows k=4. The positive-genus ratios and the
fixed-orbit mass constants have not been quantified sufficiently to
certify a small comparison circuit. The explicit counterexample to
an arbitrary fixed exponent has `e=2k+1, delta=1`, and correctly
falls outside the high-anchor theorem. The lead and unrestricted
agent independently reviewed both complete mass proofs.

### Six contact coordinates and literal candidate systems

The [square-ratio package](../../papers/conditional_few_variables/square_ratio_contacts_20261209/README.md)
uses

    c=(A(x)-B(y))^2/(A(x)B(y)).

Its six contact coordinates satisfy five quadratic equations, with
the inherited nonzero scalar guard. The only zero-denominator
fibers have both A and B zero and hence bounded anchor; the large
positive anchor excludes them. The original zero-input witness chart
is retained separately. The negative odd valuation primes of c are
exactly the odd valuation primes of A(x)B(y), while positive odd
valuations of c do not occur. This includes denominator primes.

The ordered witness proof fixes the contact center before invoking
the inherited finite-list supplier. Its eight distinct quadratic
contacts, deep dyadic and 7-adic preparation, real smallness,
normalizer refinement, and final BB step are checked in that order.
The existing supplier is a retained arithmetic input, not a new
unproved existence inference from a height estimate.

Replacing the eight-coordinate contact block gives a literal
**45-coordinate, 35-quadric candidate**. Adding one register for the
eighth-power anchor gives a **46-coordinate, 36-quadric candidate**.
Both admit witnesses for every integer. The coefficient generator
bundles the exact 47-coordinate parent system from
`2b6030a9d58e9f1e6ec63a0914a709f4e29245e3`, with SHA-256
`1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586`;
it therefore also runs in a shallow checkout without Git history.

The lead replayed the final checker and independently confirmed the
parent hash. It verifies both complete coordinate/quadric ledgers,
two exact squared-sum expansions, degree four and primitive content
one, 481 rational contact lifts, 4,607 valuation fixtures, eight
simple contacts, 30 prepared-place fixtures, and the leading and
prime-packet identities. The height agent independently accepted the
scalar proof and ordered integer transfer. These are exact checks of
the stated algebra and local cases; they do not prove global
soundness, the conjectures, or the inherited supplier. The candidates
cannot be promoted until the chosen exponent and precision have a
complete soundness transfer and a compatible literal variable count.

### Effective Mordell closes the old small ico caps

The [ico-cap obstruction](../../papers/conditional_few_variables/ico_mordell_obstruction_20261209/README.md)
uses the authenticated effective-Mordell statement, including its
actual fixed-degree constants and plane-curve hypotheses. The
Fan--von Kanel result applies to every geometric component of the
specified nondegenerate ico fibers, including singular or reducible
fibers. The proof gives the required coefficient-height bound for
rational factors by Kronecker substitution and Mahler measure;
non-geometrically-integral factors are handled through their singular
locus and nonzero resultants, without varying-field discriminants.

On the guarded birational chart, effective Mordell bounds the output
height linearly by the small coefficient-height budget. The true
orbit height grows like `m^2 r^2`, so those particular seven- and
eight-coordinate caps bound m even if a different reference r is
selected for every integer. With their prior soundness hypotheses
retained, the input projection is finite. This rules out those caps,
not all constructions with seven or eight coordinates. The lead and
height agent independently checked the primary component-genus
hypothesis and the complete proof.

### Verification and remaining acceptance gates

The degree-26,369 proof head
`1d4becd81628a1e3348c7d16cf0182f4f76f9a5e` passed both exact-head CI
runs 48294970678 and 48294966390. Its record-index head
`aaa7199bc4eeb506a84cd0b67eb24c9681a5b378` passed runs 48295803008
and 48295797886. The subsequent candidate is checked separately;
those successes are not substituted for its own full verification
and exact-head CI. No PDF source changed in this checkpoint.

Local full verification, README/inventory validation, the final
square-ratio checker and the whitespace gate passed. The manifest
contains 3,595 publication files. The actual integration candidate is
replayed after these metadata and manifest updates; the exact remote
head and CI disposition are recorded in the research mailbox.

The next mathematical gate is a sharp positive-genus contact margin
and a compatible comparison-precision budget, or a smaller complete
carrier/pole architecture. The requested nine-variable unrestricted
and nineteen-variable quartic bounds remain unproved. Completed
conditional lemmas and explicit failures are integrated without
promoting the incomplete defining systems.

## Sixth checkpoint: close the curve-cap route and isolate the ramified gap

This final scoped pass starts from
`fa2a76c26c1d4429da6df6de0c393a7b67e2e27b`. Both of that exact
head's CI runs passed: 48301199119 and 48301193230. The current
record counts and degree bounds are unchanged by the following
three additional results.

1. The [fixed curve-family theorem](../../papers/conditional_few_variables/ico_mordell_obstruction_20261209/curve_family_caps.md)
   extends the effective-Mordell obstruction beyond the ico sections.
   A fixed smooth projective genus-at-least-two family over the
   input/reference base admits a finite birational plane projection
   of bounded degree after one base restriction. The plane coefficients
   have height bounded linearly by the base height. The authenticated
   plane-Mordell statement on all three affine charts, followed by
   finite-map height comparison, therefore bounds every fixed rational
   function on every rational fiber point linearly in that same height.
   At true multiplication witnesses the physical numerator height grows
   as `q m^2 h^2`, whereas the available base budget is
   `O(1+log(1+|m|)+q h^2)`. This bounds the integer multiplier m.
   The conic-charge version uses its retained ordinary-abc lower bound
   and has the same conclusion. Proper exceptional base curves carry
   only finitely many integer inputs by the original height anchor and
   Siegel, so choosing only one reference per integer does not evade
   the obstruction. The lead and quartic agent independently accepted
   the complete proof and checked the exact effective-Mordell statement.
   Its product-Kummer example is explicitly restricted to rational
   base/numerator/charge guards, with no added condition on the terminal
   BB witnesses. Higher-dimensional coupled fibers and genuinely new
   pole predicates remain outside the theorem.
2. The [Kummer-pair obstruction](../../papers/conditional_few_variables/alpoge_new_routes_20261209/kummer_pair_obstruction.md)
   disproves the proposed replacement by
   `r_e^2=(x-e)(y-e)`, for `e=0,d,-d`. It gives an infinite
   off-diagonal family with both abscissas square and all displayed
   nonzero guards, while the elliptic ordinate squareclass is nontrivial.
   The decisive norm is
   `n^4((n^4-11)^2-72)`: for every integer `n>=3`, its remaining
   factor lies strictly between consecutive squares. The exact
   `n=3` example also avoids the fixed-reference secant denominators.
   Separately, the original full-point source at
   `4c0436948d502f0290e9f2ed1018366a61a9d905` uses the step
   `R_0=(1+rho,2rho)`. Its canonical pair has squareclass
   `[x(U)x(V)]=[1+rho]^n`, so the proposed first row rejects every
   odd input. This conclusion is not transferred to the older doubled
   step. The lead read the pinned source and independently verified
   the three identities with a separate symbolic implementation,
   the exact quadratic-field values, and the norm inequality. The
   height agent independently reviewed the full proof. The final
   standard-library checker passes the identities and 17 nonzero
   fixture guards. This is a chart obstruction, not a false input for
   the complete detector or a general variable lower bound. Five
   coordinates over the quadratic field are ten ordinary rational
   coordinates before further justified sharing.
3. The [positive-genus contact analysis](../../papers/conditional_few_variables/alpoge_new_routes_20261209/positive_genus_contact_gap.md)
   proves an additional positive case: unramified or disconnected
   lifts to the abelian product satisfy `delta/e>=1/2`.
   For a connected lift with branch count r, the exact inequalities
   are `e-q<=4g-4+r` and `2 delta>=e+1-r`.
   The remaining possible loss is thereby identified. A generic
   smooth elliptic family on the fixed Kummer surface has one persistent
   double pole, with `e=6`, `q=5`, and `delta/e=5/6`.
   It shows that shrinking the parameter surface does not automatically
   make every moving family transverse, while providing no counterexample
   to a useful small ratio. Actual rational projected coordinates also
   give a sieve: infinitely many image points require a rational or
   positive-rank elliptic normalization. The split-cover squareclass
   descent and the ramified double-cover formula are proved explicitly.
   The lead and unrestricted agent independently rederived all these
   statements, including the branch normalization and the smoothness
   calculation at infinity. The lead reopened Faltings's primary
   finiteness theorem and its erratum. The supplied all-degrees Vojta
   error has an uncontrolled discriminant coefficient depending on
   field degree; it cannot be replaced by coefficient one in a proposed
   arithmetic covering argument.

The final source notes are frozen after independent review. The Kummer
checker is included in CI; full local verification, README/inventory
parity, the manifest and whitespace gates are run on the integration
candidate. No PDF source changed. Exact final-head CI is tracked
separately from the preceding successful checkpoint in the mailbox.

The final local full-verification replay, README/inventory checker,
Kummer checker and whitespace gate passed. The manifest now records
3,599 publication files. The candidate is replayed after recording
these results and regenerating the manifest; the exact published
commit and CI runs are given in the final mailbox handoff.

The next positive targets are the connected ramified contact cases over
rational or elliptic image curves, with a precise exponent/precision
budget, and a genuinely new small carrier or actual-image pole
realization for the nine-variable route. The 45- and 46-coordinate
quartics remain integer-complete candidates only. Neither requested
threshold, fewer than ten unrestricted variables or fewer than twenty
quartic variables, has been proved in this continuation.
