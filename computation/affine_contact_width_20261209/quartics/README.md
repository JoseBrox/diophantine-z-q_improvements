# Linear coefficient growth for the 47- and 49-variable quartics

For each odd integer T≥3 put B=T⁴−16. At this anchor the integer quartics in this directory have exactly the input projections of the [47-variable parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2b6030a9d58e9f1e6ec63a0914a709f4e29245e3/computation/alpoge_exceptional47_20261208/system-47.json) and the [49-variable parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md), respectively. Both new coefficient heights are at most **518,401(B+16)**. In each original polynomial the constant coefficient alone is at least B², and the maximum is O(B²). Thus the leading asymptotic bit cost per log₂B is reduced from two to one. The 47 conclusion inherits the [conditional 47-variable theorem and updated fixed-parameter audit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/docs/audits/carbon_effective47_20261209.md). The 49 conclusion inherits the ordinary-abc theorem and its retained inputs. No conjecture is needed for either algebraic transfer.

The [additional diagonal normalization](linear_height/README.md) gives exact height 9B+151 in both widths on explicit arithmetic progressions of these same anchors.

## Coordinate identities

Use the original A=M+16 and contact coordinates x=A−z, y=A+z. Write x=x′−4 and y=y′+4. Their inverse gives M=(x′+y′)/2−16 and z=(y′−x′+8)/2. At either contact with root t=−4 or 4, write r_old=r+16 and s_old=k+65r+256. The square and fourth-power equations become

    r = (x′)²+2t x′,      k = r²−33r

with y′ in place of x′ on the right. When the fourth-power equation holds, k equals x⁴−65x²+784 (or its y counterpart). The contact octic factors as (x⁴−65x²+784)(x⁴−65x²+64), since its squared roots pair to 65. Thus its value in these coordinates is k(k−720). Off the fourth-power equation the original contact evaluation polynomial differs from k(k−720) by exactly 4225(s_old−r_old²), as direct expansion verifies. Replacing the two value rows using this identity preserves the common zero set on every fiber. On the right the multiplier of H remains the full old s_old=k+65r+256. Doubling the pulled-back height equation replaces the original height constant −B and the constant −16 in M by −2T⁴. These are invertible rational coordinate changes and row operations for every specialization.

Now replace each recharted coordinate i by T raised to the indicated weight times its new coordinate. Unlisted indices, including input 1, have weight zero.

| Width | Weight 1 | Weight 2 |
|---|---|---|
| 47 | 8,9,10,11,16,17,18,19,39,46 | 12,13,26,40,41,42,43,44,45,47 |
| 49 | 8,28,41,48 | 42,43,44,45,46,47,49 |

Divide each row by the least T-power occurring in it. T≠0 makes this operation reversible, and all normalized terms have nonnegative T-exponent. Sum the squares of the resulting quadratic rows. In both systems the coefficient of the input fourth power is exactly one, certifying primitive content and exact quartic degree on every fiber. Every coefficient of every expanded quartic is an integer polynomial of degree at most four in T. The largest sum of absolute coefficients of any such univariate polynomial equals 518,401, giving the asserted bound. The exact maxima are sharper. For odd T≥3 the 47-variable height is **19,208 T⁴ + 8 T²**. For odd T≥5 the 49-variable height is **4,225 T⁴**. In the first system the maximum occurs at the monomial with indices (5,7,13,13). In the second it occurs at (45,45,49,49). For each proposed maximum P(T) and each coefficient c(T), the checker shifts T=t+3 or t+5 and verifies that both P+c and P−c have nonnegative coefficients in t. This certifies the whole infinite parameter range.

There is also a limit to the diagonal rescalings of this translated chart. Normalize the T-weight of the anchor to one, let d be the largest exponent span in any row, and let w be the weight of the translated left contact coordinate. The height row contains both the anchor and this coordinate, so w≥1−d. The left square row contains both the coordinate and its square with nonzero coefficients, so w≤d. Hence d≥1/2, attained by the displayed weights. This only bounds the residual spans in this specific chart.

To use the same arithmetic threshold B₀, take the least odd T≥3 with T⁴−16≥B₀. Every B obtained this way satisfies B≡1 mod 8, and B/B₀ tends to one as B₀ tends to infinity. Thus the comparison is meaningful even when the sufficient B₀ has not been evaluated. The fixed-parameter recipe for 47 remains terminating relative to its explicit hypotheses. The ordinary-abc 49 threshold remains ineffective.

## Exact checks

Run `python build.py ORIGINAL_47.json ORIGINAL_49.json --write .` with the two coefficient systems pinned above (the 49 file is quadrics.json beside its README). The generator authenticates the source bytes and performs two expansions over the parameter-polynomial ring. The independent row pullbacks in the parent directory check both presentations by reconstructing the old coordinates over exact rationals. At T=257 (B=4,362,470,385) the new 47- and 49-variable polynomials have maximum coefficient bit lengths 47 and 45, respectively, versus 65 in both originals. At T=65,537 their respective bit lengths are 79 and 77, versus 129 in both originals. These are coefficient fixtures. Their values of B have no certification as defining thresholds.
