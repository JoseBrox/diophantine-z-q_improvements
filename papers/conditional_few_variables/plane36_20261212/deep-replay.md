# Depth-two local replay for plane36

Run `python -B padic36_deep.py` beside `independent36.py` and `padic36.py`. The checker reuses the smooth38 finite-precision arithmetic through the existing `padic36.py` import. The output is recorded in [padic36_deep.json](padic36_deep.json).

At the split prime 47, with square root 7 of 2 on reduction, the two reductions of the isogenous generator have orders 6 and 8. The corresponding nonzero formal multiples have depths one and two. The reference `H=[k]R₁+T₀` puts `H` and `H−R₁` into opposite formal slots once `k` satisfies the respective pairs `(3 mod 6, 5 mod 8)` or `(4 mod 6, 4 mod 8)`. Their common formal depth is two. The two orientations give actual index-depth pairs `(v(k),v(k−1))=(1,0)` and `(0,1)`.

For the four primary contacts the replay tunes the moving trace in the normalized index. For the diagonal it first solves the corrected quadratic target including `χ_M M²`, then performs digit-by-digit interpolation with the actual chord and secant values. Both signs of the abscissa-ratio equation lift in both orientations. The four leading derivatives modulo 47 are 37, 10, 17 and 30. Every diagonal lift satisfies `v(E)=−4`, `v(R_g−R_*)≥2`, `v(V)≥1` and gives a square unit `H`. All 26 literal rows are evaluated after adjoining that local square root.

The three illustrative fixtures give 142 assignments, including 48 diagonal assignments. The minimum precision of a vanishing original residual is 92. Input 2 in the first fixture has one primary contact meeting an auxiliary line modulo 47, so that one chart choice is recorded as skipped for both orientations. The test checks the unequal-depth local argument directly. Prime 47 is used as a split local test and need not belong to the ordered global prime class.
