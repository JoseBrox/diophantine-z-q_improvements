# Two free contact positions in the signed-slope construction

Under the hypotheses of [the signed quadratic anchor](signed_anchor.md), the literal eleven-variable defining polynomial has degree at most **34,049**. The same degree holds for the fixed-anchor recipe under the explicit conjectures and retained effective inputs. The bound is on total degree. Neither the defining threshold nor the expanded coefficients were evaluated.

Keep the two rational components of the slopes of H and U, and the rational component s₀ of the slope of A. Replace the other slope component s₁ and the ordinary contact parameter z by

    x = a−z,   y = a+z,   a = B+16+X²+2s₁.

At every fixed input this is a polynomial coordinate change over the rationals, with inverse z=(y−x)/2 and s₁=(x+y)/4−(B+16+X²)/2. There are ten base coordinates, namely X, five retained slope components, x, y and two pole parameters. The determinant selector is the eleventh. Integer witnesses are still chosen in the original order and then mapped into these coordinates. Conversely every rational tuple recovers the original data. Thus this compression of degrees introduces no special-fiber or prime-selection hypothesis.

Use the rank-four rational point blocks of the [reciprocal-slope paper](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md). The weight of the recovered slope of A is two. Those of H and U are one. If a slope has weight s, its reciprocal abscissa has weight 2s and the two ordered point generators have weights 4s and 2s. Fixed denominators have weight zero. For the new A block choose envelope constants by coefficient norms of the substituted radicands (or substitute into the parent's explicit envelopes). This is necessary because their constants can depend on B. The total degree of the six point envelopes is 24.

For auditing the field weights, the [short difference formulas](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/symmetric_six_degree.md) are

    f(Q₁−Q₂) = (2DFG+Ft²+Gs²−2)/(s+t)²,
    S(Q₁−Q₂) = −[st(s+t)+2D(Gs+Ft)]/(s²−t²).

Here F,G are the reciprocal abscissas and s,t the slopes. For H−R and U−A, respectively, the reciprocal numerator/denominator weights are (2,2) and (6,4). The slope pairs are (2,2) and (5,4). Consequently the four raw terms of the [paired receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) have weights (8,2),(12,8),(2,0),(8,6), with exponents 1,1,2,2. The guard on the two squared-slope differences has degree at most 12. The two contact polynomials A_c and H_c have degrees 8 and 6. Write P=H_c²+3A_c and Q=A_cH_c, of degrees at most 12 and 14. The complete guard includes PQ and therefore has degree at most 38.

The cleared numerators of the four factors weigh at most 20,24,16,28, so N has weight at most 88. The denominator L weighs at most 78. The norm sum and trace weigh at most 176 and 166. With b=1+X², the exact clearing is

    J′=(Nm N+Nm L)(Pb⁶+Q),
    K=QJ′+P²b⁶ Tr(N conjugate(L)).

Their weights are at most 200 and 214. On the guard replace each old pole coordinate by (7P/Q) times the corresponding new coordinate v or w. For one coordinate the identity is

    Q²((7P/Q)v)⁴−49P² = (7P/Q)²(49P²v⁴−Q²).

Thus the new monic terminal root is obtained by dividing the old root by (7P/Q)², including when a root or pole coordinate is zero. Its radicand is

    (K²−7PQ(J′)²)(Q²−49P²v⁴)(Q²−49P²w⁴).

The three factors weigh at most 428,28,28. The root and its positive polynomial envelope have weight 242. The bounded-prefix separator has weight at most 266. Use the translated, guarded rank-128 determinant proved in [the anchor note](signed_anchor.md). The envelope constant can alternatively be taken from the already constructed scalar envelopes: the clearing factor in the bounded-prefix formula is a positive polynomial of degree at most 266 and its product with the bounded first prefix has strictly smaller absolute value. The determinant degree is at most 1+128·266=34,049, including the exterior factor X. Clearing fixed rational denominators and dividing by content specifies the integer polynomial. The cutoff on B and its dependence on the height inputs are exactly those in the anchor note.

Run `python degree.py` for the weight calculation, the positive rational soundness margin, and small exact coordinate and pole fixtures.
