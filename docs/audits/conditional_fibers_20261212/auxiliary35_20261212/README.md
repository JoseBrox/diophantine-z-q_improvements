# Auxiliary carrier and selector checks

**12 December 2026.** This bundle preserves alternative carrier equations, local lift checks and leading-term selectors from the same research as the centered quartic. It records established local results and leaves the published variable counts in place.

## Results and scope

- **Symmetric carrier.** The 36-coordinate chart exposes both moving abscissae in the existing 20 carrier slots. Its scaled chord identity holds at tangencies and permits a zero moving abscissa. The direct trace has two graph components with exchange character \(-14\). The replay expands 26 quadratic residuals to a 1,648-term quartic and checks 40 local lifts at 47 and 80 at 176081, including the fifth contact and zero input. The numerical fixture checks the algebra and selected-prime steps. The conditional height argument and parameter choices are in the original note. [Proof](symmetric/symmetric-carrier-20261212.md) · [Receipt](symmetric/check-symmetric-carrier-20261212.log)
- **Two-sided \(AP=1\) chart.** The terminal determinant distinguishes the two simple orientations and forces componentwise lower bounds \((1,0)\) or \((0,1)\) on \((v(R),v(V))\), respectively. The 36-slot chart has 26 quadratic residuals and 2,108 terms in the fixture. The replay verifies 112 local lifts at 176081 and 48 at 47. Both orientations of the contact value and integer input zero occur. The fixture at 47 exercises unequal initial depths. The prime 176081 supplies the two odd annihilators. The contact geometry, global mass and exceptional sets are separate from this chart. [Proof](ap/ap36_20261212.md) · [Full-precision receipt](ap/ap36_20261212.jsonl) · [Shorter-precision receipt](ap/ap36_fast_20261212.jsonl) · [Deeper-slot receipt](ap/ap36_deep_20261212.jsonl)
- **Odd-root carrier.** Three field coordinates encode the signed reference pair and six encode the moving chord. Including the rational input gives 19 carrier coordinates and 12 rational quadratic equations. This is a carrier count. The sum test alone permits an opposite torsion choice on the two moving points. Subtracting the leading signed relations then detects \(\pm(i+j+1)\), while the fixed difference point has label \(i-j\). A signed angular comparison or a separate torsion lock is needed to recover that label. A concrete lift at 176081 has input 1, \(i-j\equiv6\), and \(i+j+1\equiv1\). The sum error is integral in both slots and the angular error has a pole in the second. The carrier rows vanish to depth 75. [Proof](odd/odd_root_20261212.md) · [Carrier receipt](odd/odd_root_20261212.json) · [Wrong-sign replay](odd/wrong_sign.py) · [Wrong-sign receipt](odd/wrong_sign.json)
- **Cubic leading selectors.** The first set of three tests uses both norm-depth equalities to ensure all amplitudes are nonzero. The second uses a polar reference trace and requires the third directions to be excluded independently. The separate \(\Delta\) selector admits all three directions. Its residue test enumerates 81 flag patterns and leaves two canonical patterns and one all-third pattern, which the common formal-logarithm ratio excludes. Nonzero minors and resultants in the residue test give fixed finite bad support. Its local interpolation can prescribe arbitrarily high positive precision for \(\Delta\) while preserving the linear tests. Turning these tests into a full terminal system remains open. [Two selectors](selectors/selector24_20261212.md) · [Quadratic precision](selectors/delta_selector_20261212.md) · [Residue receipt](selectors/delta_selector_receipt_20261212.txt)

At an opposite-torsion match the two leading relations, up to exchanging moving labels or negating both signs, are
\[
 X(2h+1)\equiv\sigma(2i+1),\qquad
 X(2h-1)\equiv-\sigma(2j+1)\pmod {p^{v_p(X)+1}}.
\]
At a good odd prime their difference gives \(X\equiv\sigma(i+j+1)\). Equal torsion instead gives the difference \(i-j\), up to a common sign. If both reference poles are matched to the same moving pole, subtraction gives \(2X\equiv0\) at precision \(v_p(X)+1\), which is impossible. The local example exercises the opposite-torsion case with two distinct moving poles.

An independent [identity check](check_local_identities.py) verifies the chord and both determinant identities shared by the 36-slot charts. Its [receipt](local_identities.json) adds 20,460 finite valuation profiles for the unit-determinant case.

## Reproduction

Run these commands from this directory in Bash with Python 3.10 or later and SymPy. The bundled arithmetic helpers are shared by relative path. The AP checker with shortened precision has its own output because the precision cap changes the recorded case digest. The full-precision replay takes substantially longer.

    python -B check_local_identities.py | diff -u local_identities.json -
    python -B symmetric/check-symmetric-carrier-20261212.py | diff -u symmetric/check-symmetric-carrier-20261212.log -
    python -B ap/ap36_check_20261212.py | diff -u ap/ap36_20261212.jsonl -
    python -B ap/ap36_check_fast_20261212.py | diff -u <(cat ap/ap36_fast_20261212.jsonl ap/ap36_deep_20261212.jsonl) -
    python -B odd/odd_root_check_20261212.py | diff -u odd/odd_root_20261212.json -
    python -B odd/wrong_sign.py | diff -u odd/wrong_sign.json -
    python -B selectors/check_delta_selector_20261212.py | diff -u selectors/delta_selector_receipt_20261212.txt -
    python -B selectors/gate24_flags_20261212.py | diff -u selectors/gate24_flags_20261212.txt -
    python -B selectors/gate24_flags2_20261212.py | diff -u selectors/gate24_flags2_20261212.txt -

The C++ files in [exploratory](selectors/exploratory/) preserve the restricted search referenced in the selector note. Their scope is a finite model of the leading terms and a prescribed denominator ansatz. See the [exploratory replay notes](selectors/exploratory/README.md).

The original notes are by the Astra 6.3 Persistent conics, carrier and terminal agents, respectively. Their checkers and receipts are preserved, with filesystem imports changed to relative paths. The auxiliary verifier assembled the bundle and developed the independent wrong-sign replay. Background for the shared group, height and local constructions is in [Smooth 38](../../../../papers/conditional_few_variables/smooth_trace38_20261212/README.md), [Plane 36](../../../../papers/conditional_few_variables/plane36_20261212/README.md) and [Plane 25](../../../../papers/conditional_few_variables/plane25_20261212/README.md).

## Projection and exceptional curves

- The [projected aligned surface](kummer/projected_k3_20261212.md) has four affine witnesses and two cubic rows over the parameter field. The [identity check](kummer/check_projected_k3_20261212.py) verifies the unit determinant, inverse chart and relative degree. Substituting a variable pole parameter can raise the total degree above three. This gives no new sextic count.
- The [earlier curve analysis](curves/README.md) includes a finite [exclusion of the six ruling lines](curves/rulings.md) using just eleven inert primes, a derangement lemma for certain mark orbits and a classification of the rank-one equality case. The rank-two case in that approach remains open. The [35-variable construction](../../../../papers/conditional_few_variables/center35_20261212/README.md) uses its own split primes and does not depend on these classifications.

The lead checked the chord factorizations, signs and determinant identities, and reproduced the checkers and receipts above, including the full AP replay, the C++ configurations and both ruling computations. The alternate global arguments have the scope of the notes. The local identity tests and examples do not certify new defining polynomials. The projection is due to the terminal agent. Run its additional test here and use the [curve instructions](curves/README.md#scope-and-reproduction) for the other finite tests.

    python -B kummer/check_projected_k3_20261212.py | diff -u kummer/projected_k3_receipt_20261212.txt -
