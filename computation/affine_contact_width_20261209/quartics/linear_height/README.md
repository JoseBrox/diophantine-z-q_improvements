# Quartics of primitive coefficient height \(9B+151\)

For the 47-variable quartic put \(T=63S\), and for the 49-variable quartic put \(T=9S\). In both choose any odd integer \(S\ge3\) and set \(B=T^4-16\). The two coefficient files below have the same rational input projection as the corresponding parent at that exact anchor. Both are primitive integer polynomials of exact degree four and have maximum absolute coefficient
\[
                         9T^4+7=9B+151.
\]
The constant term attains the maximum in both systems. Input 1 is the literal rational being tested and is included in the stated width. [47-variable system](system-47.json) · [49-variable system](system-49.json)

The 47-variable definition is conditional on Alpöge's and its retained inputs. It has a terminating coefficient recipe under the explicit hypotheses. The 49-variable definition assumes ordinary rational abc and its retained inputs; its sufficient anchor is ineffective. The coefficient identities hold at every displayed parameter. The arithmetic conclusion requires a sufficiently large one. To meet an inherited lower threshold \(B_0\), choose the least allowed odd \(S\) with \((MS)^4-16\ge B_0\) for \(M=63\) or 9. The resulting anchor divided by \(B_0\) tends to one as \(B_0\) tends to infinity. A numerical defining threshold has not been evaluated. [Original chart and arithmetic provenance](../README.md)

## Coordinate changes and row contents

Start with the [47-variable](../system-47.json) or [49-variable](../system-49.json) shifted contact system. Replace its old coordinate \(x_i\) by \(s_i x_i\). Unlisted multipliers are one.

| Width | Nonunit coordinate multipliers |
|---|---|
| 47 | \(s_i=3\) for \(i=2,3,4,5,6,7,22,23,24,25\). The multipliers at indices \(26,39,40,41,42,43,44,45,46\) are \(1/6,1/9,2,2/3,2,4/27,2,4/3,12\), respectively. |
| 49 | The multipliers at indices \(41,42,43,44,45,46,47,48,49\) are \(1/9,2,2/3,2,4/27,2,4,18,3\), respectively. |

In each resulting row substitute \(T=MS\). Divide every coefficient of this polynomial in \((S,x)\) by its positive rational content, the greatest common divisor after clearing denominators divided by that same denominator. Neither the row multiplier nor the inverse diagonal depends on a chosen input. Summing the squares of the normalized rows preserves their common zero set over the rationals. A coefficient identically one proves primitivity and exact quartic degree on every fiber. Its monomial is \(x_{14}^2x_{16}^2\) at width 47 and \(x_1^4\) at width 49.

## Certifying the maximum

The expansion gives 1,041 coordinate coefficient polynomials at width 47 and 1,021 at width 49; each has degree at most four in \(S\). Let \(P=9M^4S^4+7\). For each coefficient \(c(S)\), both \(P+c\) and \(P-c\) have nonnegative coefficients after the shift \(S=s+3\). This proves the claimed dominance on the whole real ray \(S\ge3\). The constant coefficient equals \(P\) identically.

For example, at the common anchor \(T=189,\ B=1{,}275{,}989{,}825\), the original two quartics have 61-bit maximum coefficients; the present pair have 34-bit maxima. At \(T=65{,}709\) the same comparison is 129 bits versus 68 bits for each. These examples test coefficient size only. The original maximum is of order \(B^2\) at the same anchors.

From this directory run the following command. The script authenticates both parent files, reconstructs every integral row, checks the complete expansions in two orders, and verifies all row substitutions at eight exact rational tuples per system. Add `--write .` to regenerate the two coefficient files.
```sh
python build.py ../system-47.json ../system-49.json
```
