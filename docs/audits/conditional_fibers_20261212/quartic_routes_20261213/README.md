# Can the centered quartic use 34 variables?

**13 December 2026. Research status.** The [centered construction](../../../../papers/conditional_few_variables/center35_20261212/README.md) and its [alternate carrier](../../../../papers/conditional_few_variables/alternate_carrier_20261213/README.md) still require 35 rational variables including the input, conditional on Alpöge's. The components below are useful independently. They do not give a new definition.

## A family that accepts almost all rational inputs

The lead's [four-variable comparison](four_gate/README.md) admits a pair of matched poles in one slot with both errors strictly smaller than the polar marker. The second slot can stay regular. For every quadratic correction passing the displayed polynomial test, **all but finitely many rational inputs** have rational witnesses. The global argument uses the denominator pivot, a deformation at one pair of poles, the ordered packet and the seven terminal witnesses. It does not need Vojta. The [replay](four_gate/check.py) includes 24 local tests on actual elliptic labels and the regular endpoint of the valuation estimate. This result concerns a different comparison from the two used in Center 35. Independent review is pending.

## A restriction using the reciprocal in the matrix

The centered construction already computes \(T=\gamma^2 A^2/B\). It is therefore possible to write a quadratic equation linear in six terminal variables with all three coefficients \(A,B,T\). After dividing by A and putting \(r=B/A\), the row has powers \(1,r,1/r\). This gives more freedom than the linear pencils in the [receiver agent's obstruction](terminal-pencils.md).

The lead's [quadratic pencil argument](quadratic_pencil/README.md) excludes this larger family for the common-scale product and the aligned torus test. It uses the two roots of the quadratic that specifies the hyperplane. The other root must be a square in the function field of each component of the zero-score section. This already excludes the model with eight lines. For the other model the four conics force an embedding requiring more than six coordinates. This proof allows changes of basis with poles at a comparison prime, under the stated free-parameter hypotheses. The [symbolic check](quadratic_pencil/check.py) covers 69 identities and five dimension calculations. Independent review of this extension is pending.

A [second proof over contact curves](quadratic_pencil/curve.md) now permits arbitrary rational coefficients in the linear row, even when the ratio and the other public data satisfy relations. The ratio must remain nonsquare in the geometric function field. This holds on the usual six-mark contact line by its odd orders. The proof still requires the three ambient quadrics to be constant on the zero-score fiber.

A [third seven-witness terminal](quadratic_pencil/pythagorean.md) comes from the common plus class of the two Bhargava–Burungale parameters. Its last three rows are diagonal after eliminating the two copies. Its four conics have disjoint conjugates and meet the other pair twice. The second intersection determines the partner fibers of the parametrization. The derivative of the moving hyperplane then rules out the proposed six-witness version for this geometry too. The lead's [76 symbolic checks](quadratic_pencil/check_pythagorean.py) test the arithmetic identities and interpolation, with independent review pending.

## Local points in inhomogeneous six-witness systems

The [surface argument](infinity/README.md) applies when the proposed arithmetic witnesses fill a geometrically integral surface component with full generic row rank and zero irregularity. The latter follows from a dominant rational formula on any of three standard BB parameter surfaces. This covers two eliminable linear rows, a four-variable chart followed by a product and an affine ratio, and a single linear row under additional conditions on the section at infinity. A Laurent-series point at a prescribed place then exists, even after imposing nonvanishing conditions on the component. For rational parameter lines the [finite-precision argument](infinity/README.md#6-from-a-laurent-series-to-actual-primes) gives points over infinitely many prime completions. This prevents a uniform parity test in these cases. There is no general lower bound for all terminal systems. Independent review is pending.

## Other contributions and limitations

- The carrier agent constructed the [19-coordinate carrier](gamma19_20261212.md) using the conics agent's [rank-one curve](references/gamma_minus_deck_20261212.md). Its trace is quadratic. Squaring this trace in a contact equation exceeds the degree limit for quadratic rows. The [presentation lemma](irregularity_20261212.md) bounds some attempts to compress independent elliptic charts.
- The source agent's [reciprocal-chart argument](reciprocal34_20261212.md) shows that in the indicated affine setting the general fibers have genus at most one. Under additional density and openness hypotheses, rational perturbations then change the input while preserving solubility. Both hypotheses matter for that arithmetic conclusion.
- The carrier agent's [torus chart](torus34_20261212.md) gives another seven-witness even-order test. The individual alignment uses the [two BB classes](../../../../papers/pole_parameters/aligned_bb_pole_20261210/README.md) with all primes in the selected squarefree class split for 2. A loss of one character in the quotient allows a positive example of odd order at 7.
- The [independent review](audit.md) by the Sol 6.2 verifier covers the original pencil and lattice restrictions, the reciprocal chart, the presentation argument, the carrier and the torus test. Its [12 local examples](gamma_packet.json) at 5527441 use illustrative matrix entries. The lead checked the hypotheses, the elliptic identities, the roles of the zero branches, the genus and linear-system calculations, and replayed the bundled checks. These experiments establish no arithmetic completeness for a combined 34-variable system.

### Partial approaches

These notes preserve the precise local conditions and failure cases for future work. The receiver agent's [four-variable comparisons](pressure34_20261213.md) still allow endpoints in the simple-contact test. The carrier agent's [mixed matrix](mixed_matrix_20261213.md) gains strict inequalities at a diagonal of order one, but the two finite-slot residues must be attained together. The conics agent's [seven-variable odd test](twisted_terminal_20261213.md) still contains \(Bz^2\), which is cubic in the full variable list. The equations of these three exploratory notes have not received a separate full review.

## Reproduction

Run in this directory with Python 3.12 and SymPy 1.14. The local arithmetic helpers are copied from Smooth 38. The compiler search in C++ concerns only the finite changes of basis it enumerates.

```bash
set -eo pipefail
python -B four_gate/check.py | diff -u four_gate/receipt.json -
python -B infinity/check.py | diff -u infinity/receipt.json -
python -B quadratic_pencil/check.py | diff -u quadratic_pencil/receipt.json -
python -B quadratic_pencil/check_pythagorean.py | diff -u quadratic_pencil/pythagorean.json -
python -B check_pencils.py | diff -u check_pencils.json -
python -B gamma19_check_20261212.py | diff -u gamma19_check_20261212.json -
python -B torus34_20261212.py | diff -u torus34_20261212.txt -
python -B check_terminal_gamma.py | diff -u terminal_gamma.json -
python -B check_gamma_packet.py | diff -u gamma_packet.json -
(cd references && python -B gamma_minus_deck_check_20261212.py | diff -u gamma_minus_deck_check_20261212.txt -)
c++ -O2 -std=c++17 net34_20261212.cpp -o /tmp/diophantine34net
/tmp/diophantine34net 2>&1 | diff -u net34_20261212.log -
```
