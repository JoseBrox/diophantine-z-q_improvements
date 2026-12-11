# Lead audit: dimension-three and dimension-four Vojta transfers (11 December 2026)

Base: `b2fc7bc14ee11b021c730bd59d11a18100664532`. The two exact-head full CI runs 48698161925 and 48698022426 passed on that base. No independent review of the new geometric transfers has yet been received.

## New qualitative records, conditional on Alpöge's

- [44 variables, Vojta dimension at most three](../../papers/conditional_few_variables/one_pole_dimension_three_20261211/README.md), proof commit `1d5a2cf4530e8ec6deb77407c88802ee3e1f2ffc`.
- [43 variables, Vojta dimension at most four](../../papers/conditional_few_variables/fixed_shift_dimension_four_20261211/README.md), proof commit `5adb58c06b15ffb7db3578ae35fca6d70fca50df`.

Both retain the earlier carrier, arithmetic, prime-pattern and rational-realization inputs. These are construction upper bounds, not minima. The new coefficient choices are qualitative; do not transfer the dimension-five specified coefficient algorithm to these proofs without an effective replacement for all the choices.

## Principal checks and distinctions

For the dimension-three proof, the once-blown-up Kummer contact boundary omits its exceptional divisors. This permits the center direction to be chosen after the exceptional curves. Equal-depth simultaneous poles make no contribution to the strict-transform count. At a good prime the degree-normalized discriminant and this truncated count are charged together, with total at most one logarithm of the prime when the center has a pole. The one-direction two-form contraction, complementary Riemann--Hurwitz bound, and bounded-degree rational-curve preselection give logarithmic ratio at least 1/4 on the exceptional curve menu. For the common trace/contact pole ideal, use the actual monomial ideal with the contact pole generator raised to N, at least the largest contact pole order. Its log discrepancy comparison pays the entire omitted prime charge, even over ramified quadratic lifts. The eighth-power anchor makes the discarded denominator-prime radical small and leaves the exact margin 3/250. The older eighth-power fixed-field cover and source-pencil arguments are used only after fixing the menu and models, and require dimension at most three.

For the dimension-four proof, the finite bad-shift statement is geometric, not an arithmetic Vojta statement over a function field. In the genus-one quotient cases the uniform section-degree bound uses relative canonical positivity and Tan's height inequality for sections of genus-at-least-two fibrations. The original Tan Theorem A and the relative canonical positivity result stated in Catanese Theorem 41 were checked. The fixed shift is chosen before the arithmetic exceptions, and the CRT avoidance simultaneously excludes critical values for all rational specialized shifts. The residual degree-one obstruction is addressed by the finite bad-shift statement. The two-fiber direct-log pencil is on a fourfold, and the higher-order gcd lemma on a threefold handles projected degree-one contact curves. The latter margin is 61/2500. The independent moving elliptic shift is not used.

## Exact computational evidence

The dimension-three compiler is pinned at `84bc2a413680902a80a69d71d0af1982f941eeb1`. Its three fixture compilations have 44 variables, 34 quadratic equations, 1,035 monomials, exact quartic degree and content one. All unchanged parent rows were compared exactly. Each fixture replays 42,624 pair profiles, 632 scaled-gate profiles and 1,400 pole scalings. Additional bounded tests cover 35,136 toric profiles, 27,187 rational-curve profiles, 1,489,191 positive-genus profiles, 12,672 local charges and eight joint charge patterns. See its receipt.

The dimension-four construction reuses the already checked 43-variable compiler. A separate exact checker at `8f151e36b445c127e57f672cfcb993a18fdd16b3` replays 1,764 quartic-invariant fixtures, 9,292 pole/genus profiles, 80 CRT critical-value profiles and the strict rational margins. The connector replay of its calculation body passed.

These finite checks do not prove any conjecture, function-field theorem, or exceptional-locus assertion. Local full checkout remains unavailable due to GitHub DNS failure; new exact-head CI and independent proof review must be tracked separately. No sufficient numerical defining anchor is evaluated.

## Disposition and next tasks

Accept the two proofs as lead conditional research snapshots, with independent review pending. Record the dimension-three regime separately because it weakens the hypothesis, not because it beats the 43-coordinate bound. Preserve the relative specified 43-variable result using dimension-five Vojta. There is no new unrestricted count, no improvement on the 33-variable sextic, and no new one-parameter global rational realization theorem. The 38/36 intermediate goals and 9/19 master goals remain open.

Prioritize genuine coordinate removal from the point roles, paired receiver and pole block; in the dimension-three argument, investigate a cheaper height anchor and the resulting exceptional-set margin. Do not equate polynomial degree, variety dimension, and algebraic point-degree bound. Ask independent reviewers to check the relative normalization and specialization of the moving curves, the toroidal ideal inequality and all generic/fixed-index exceptions in the finite-bad-shift transfer.
