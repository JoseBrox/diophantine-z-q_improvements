# Coefficient census for the six Alpöge record classes

13 December 2026. This note distinguishes a defining polynomial from a
small algebraically verified test instance. The owner requests exactly
one current record per degree class and effectivity class under the
full Alpöge regime. Restrictions on the dimension of Vojta belong to
proof metadata, not to separate headline record classes.

## 1. Normalization and coefficient data

For a nonzero integer polynomial P, divide by the positive gcd of its
integer coefficients (primitive normalization). Define
\[
 N(P)=\#\{\nu:c_\nu\ne0\},\quad
 H(P)=\max_\nu |c_\nu|,\quad
 h(P)=\log H(P),\quad
 b(P)=1+\lfloor\log_2 H(P)\rfloor .
\]
Thus b is the maximum unsigned coefficient bit length. A sign bit can
be added separately. The total bit length of just the signed nonzero
coefficients is at most \(N(P)(b(P)+1)\); the actual size of a sparse
file additionally depends on its encoding of monomials, separators,
and signs. We do not confuse this bound with an expanded TXT size.
For n variables of degree at most d,
\(N(P)\le {n+d\choose d}\), regardless of cancellation.

The coefficients of the six current record classes are given by the
following exact constructions. In the qualitative variants the
sufficient parameter threshold is not evaluated. In the specified
variants the conditional algorithms terminate, but have not been
executed to obtain certified numerical defining parameters. **No
numerical height, bit length or coefficient count of a defining
specialization is currently certified.** The expressions below give
computable bounds once the stated parameters are selected.

### Quartic, 35 variables

Use the [centered proof](../papers/conditional_few_variables/center35_20261212/README.md)
and [specified coefficients](../papers/conditional_few_variables/center35_20261212/coefficients.md).
The [compiler](../papers/conditional_few_variables/center35_20261212/check35.py)
gives the actual 25 integer quadratic rows after clearing denominators
and dividing their positive contents. The square sum is primitive
by the proof/normalization; dividing any remaining content would
only decrease the bounds. Write the rows as \(r_i=\sum_\alpha a_{i,\alpha}x^\alpha\).
The exact coefficients of the square sum are
\[
 c_\nu=\sum_{i=1}^{25}\sum_{\alpha+\beta=\nu}a_{i,\alpha}a_{i,\beta}.
\]
Define \(L_4=\sum_{i=1}^{25}(\sum_\alpha |a_{i,\alpha}|)^2\).
Then \(H\le L_4\), \(h\le\log L_4\), \(b\le1+\lfloor\log_2 L_4\rfloor\)
and \(N\le82,251\). The formula gives all coefficients exactly,
and the height and bit-length bounds involve no polynomial expansion.

The alternate centered carrier is a same-width construction with a smaller illustrative support (427 terms rather than 942). The [14 December algebraic compression](../papers/conditional_few_variables/compact35_20261214/README.md) gives a uniform support cap of 365, and at ell=307,q=1249 the support is 362 and coefficient bit length 224 (formerly 279). It also gives the uniform bound H_new <= C max((ell*q)^4,ell^6) and a same-parameter asymptotic height contraction. No defining pair has been evaluated and no comparison of the defining heights of the two carriers is claimed. The six record classes are unchanged.

### Sextic, 25 variables

Use the [plane proof](../papers/conditional_few_variables/plane25_20261212/README.md),
the [15 cubic residuals](../papers/conditional_few_variables/plane25_20261212/local.md#1-rows),
and its coefficient-selection section. The [compiler](../papers/conditional_few_variables/plane25_20261212/check25.py)
clears each row by its least common positive denominator. Use the
same coefficient convolution over its fifteen rows and set
\(L_6=\sum_{i=1}^{15}\|r_i\|_1^2\), with \(\|r\|_1\) the sum of
absolute coefficients. Then \(H\le L_6\), \(h\le\log L_6\),
\(b\le1+\lfloor\log_2 L_6\rfloor\) and \(N\le736,281\).
The normalized polynomial has content one by the isolated coefficient
in the proof. The actual defining coefficients have not been evaluated.

### Unrestricted degree, 11 variables, degree at most 12,545

Use the [cubic multiplier](../papers/conditional_few_variables/eight_lines_20261212/shift.md)
and the [rank-128 determinant construction](../papers/conditional_few_variables/eight_lines_20261212/README.md#6-polynomial-clearing-and-the-selector),
with the corrections of the linked shift, scaled, balanced and
homogeneous notes. The coefficient selection and selector envelope
are those of the final shift proof. Write its rational polynomial
matrix as \(M=((GY+C_0 r_*^{49})I-M_\Omega)\).
For each row choose \(d_i\) the least positive common denominator
of its rational coefficients and put \(A_{ij}=d_iM_{ij}\).
The primitive integer polynomial is the primitive normalization of
\(X\det A\). This removes exactly the fixed rational factors; all
rational zeros are unchanged.

The determinant expansion is an exact specification of every
coefficient. Define
\[
 L_U=\prod_{i=1}^{128}\left(\sum_{j=1}^{128}\|A_{ij}\|_1\right).
\]
Since the polynomial coefficient one-norm is submultiplicative,
the triangle inequality on determinant terms gives \(H\le L_U\),
even after primitive normalization. In particular
\(h\le\log L_U\) and \(b\le1+\lfloor\log_2L_U\rfloor\).
The same bound is valid for both coefficient-choice regimes.
The degree bound gives the uniform coefficient-count cap
\[
 N\le {12556\choose11}=30500415499658404794702350612766672780.
\]
This is a coarse support cap, not an assertion that the determinant
is dense. Neither its actual support nor its numerical defining
height has been evaluated.

## 2. Numerical fixtures, strictly not defining-polynomial records

The following data are provided for reproducibility and for future
coefficient optimization. They are **not** height bounds for the
actual defining specialization. The largest coefficient is written
exactly in the associated receipt. All figures below are of primitive
expanded polynomials.

| Fixture | Nonzero coefficients | Height H | Maximum bits |
|---|---:|---:|---:|
| Center 35, Lambda=227, original checker | 942 | 51909036044604423816756802571638777742339868210134889722928000000 | 215 |
| Alternate Center 35, Lambda=307 | 427 | 652585944279532870359133767566633373838187358673107474378019596941620333771486080000 | 279 |
| Plane 25, (1,1,1,13,29) | 2,394 | 863,648 | 20 |
| Plane 25, (2,3,5,17,197) | 2,394 | 1,966,970 | 21 |
| Plane 25, (3,2,7,23,421) | 2,394 | 863,648 | 20 |

The original [quartic receipt](../papers/conditional_few_variables/center35_20261212/centered_compiler.json)
and [alternate receipt](../papers/conditional_few_variables/alternate_carrier_20261213/compile_alternate.json)
contain the exact integer maxima. The three sextic expansions have
been reconstructed independently with the published digests
853a2eea19ce5dad28a5fbb787f7e3c3c9bef7886ae4c9cd17926279da97e0f3,
cd277f6786693275b4998dc78e9c135c09cee441a9b737399c40d09982dcea1b,
0352287329c5eec155e4ff978fea70da35df830a05956073fa1c66bc708275eb.
Run python -B scripts/alpoge_coefficient_metrics.py from the root to
recompute the maxima, bit lengths, support counts and digests using
the pinned compilers on main, and compare them against the published
receipts. The script also computes the parameter-dependent L4 and L6
bounds for the fixtures. It does not evaluate the Vojta constants.

## 3. Record policy

For every current Alpöge row, include the coefficient specification
(link or explicit coefficient formula), nonzero coefficient count
or a proved upper bound, primitive height, and maximum bit length.
If only a formula or unevaluated bound is known, label it accordingly
in both the README and machine inventory. Do not rank two same-width
constructions by their illustrative coefficient sizes. When a
defining specialization is actually evaluated, update all four
metadata fields and retain the numerical receipt. The six current
classes use the best known variable counts first, then degree and
certified coefficient size; no Vojta-dimension subdivisions.
