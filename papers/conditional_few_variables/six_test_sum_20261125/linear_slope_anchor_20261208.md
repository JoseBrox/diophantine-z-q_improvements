# Linear slope anchor: eleven variables, degree at most 137729 (conditional on ordinary abc)

## Statement and lineage

Retain exactly the arithmetic hypotheses of the [179969-degree parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md), including ordinary rational abc, the rank-one carrier, compatible Gaussian prime supply and the prepared BB pole. The following replacement gives an eleven-variable family defining the literal integers for every sufficiently large fixed positive integer B divisible by 8. No new conjecture is needed. The cutoff remains ineffective. The determinant degree ceiling is 137729, not the measured degree of an expanded polynomial.

## 1. Linear coordinate height controls the free index

In the parent reciprocal-slope chart write S_A=s0+rho*s1, rho^2=2, and use T=2*s1=(S_A-conj(S_A))/rho. For all actual finite nonzero-abscissa A=[m]R+torsion, we prove

    m^2 <= C (1+h(T)).

This extends the [weighted trace theorem](../../trace_heights/weighted_trace_20261114_v27.tex) to this signed linear combination. Use its independent conjugate generators R_1,R_2 on E0:Y^2=X^3-X, obtained by the pointed scaling isomorphisms. Their independence over End(E0)=Z[i] modulo torsion is the lemma in that manuscript. The two summands in T on E0^2 are nonzero constant multiples of Y/X in the two coordinates. The poles of Y/X are precisely O and (0,0), both torsion (orders one at each); this follows from the uniformizers at these two points. If m=0 the bound is immediate. Otherwise on an elliptic direction (endomorphisms alpha,beta, not both zero) through the point pair, a common pole of two nonconstant summands implies beta*m*R_1-alpha*m*R_2 is torsion: eliminate the common parameter from the two equalities giving torsion pole locations. This contradicts independence. If a direction component is zero its summand is finite constant. Thus every such direction has an uncanceled pole, and no positive-dimensional abelian translate through an actual tuple can have constant restriction. Indeed any such translate contains an elliptic direction by complete reducibility. This argument does not require the two coefficients to have the same sign.

Apply the same von Buhren Theorem 1.1 as the parent height proof to the integral reduced graph closure in E0^2 x P^1_T, over the fixed splitting field. The symmetric ample cubic product embedding satisfies the section-surjectivity condition by the exact sequence and Segre argument of the cited manuscript; the fixed finite-rank group contains all point pairs. Every actual pair is in the domain, so a translate in the graph fiber would contradict the preceding pole argument. The theorem bounds the product canonical height by O(1+h(T)); pointed isomorphisms and the positive canonical height of R give the assertion. This proof includes T=0 and does not infer a linear trace estimate from an unproved cancellation assumption. In particular it uses the same published arithmetic theorem as the parent, not a stronger conjecture.

## 2. New scalar and uniform abc absorption

Replace only the height anchor by

    M=B+X^6+T^6,  a=M+16,   B>0,  B=0 mod 8.

The contact formulas, paired comparison tests, G, reciprocal gate and terminal monic equation are exactly the 179969-degree parent's formulas. Keep all its guards and outer X factor. The three rank-four point tables and their scalar generator weights are unchanged.

Set H=h(M), S=h(a-z)+h(a+z), D_*=d_(a-z)+d_(a+z), with d_r=log rad(den(r)). The positive power lemma in [v58](../../elliptic_heights/signed_mixed_power_height_20261117_v58.tex), applied to |X| and |T| with e=6 and abc exponent 1001/1000, gives

    h(X),h(T) <= gamma H+O(1), gamma=1001/2997.

In fact h(X^6+T^6)<=H: adding a positive integer to a nonnegative rational increases the numerator and leaves its reduced denominator unchanged. Zero input or zero T gives the simpler sixth-power bound. All constants are uniform in B. At any denominator prime of M which is not a denominator prime of X, T^6 supplies a negative valuation divisible by 6. At other primes use 1<=e/6+5/6 for e>=1. Thus d_M<=H/6+(5/6)h(X).

The two contact inequalities (1),(2) of the [symmetric six-contact parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/symmetric_six_degree.md) hold unchanged: they depend only on a=M+16 and M>0, not on the height anchor. In particular with epsilon=1/1000, delta=3epsilon/(2(1-epsilon)),

    (1+delta) R_c >= (3/2-12delta)H-(3/2+delta)d_M-O(1).

The inherited paired formal-group proof gives X=m mod p^2 at every consumed prime p, with local integrality, so if X!=m,

    R_c <= (h(X)+log(1+|m|))/2.

Even the weaker R_c<=h(X)+log(1+|m|) suffices here. Substituting it and the new d_M bound gives

    [3/2-12delta-(3/2+delta)/6
      - ((5/6)(3/2+delta)+1+delta)*gamma] H
      <= (1+delta)log(1+|m|)+O(1).

The bracket is strictly positive (see check_linear_anchor_20261208.py). This lower contact bound also proves that at least one consumed prime exists independently of the terminal square equation for large B. Thus there are no hidden t=0 or gate-denominator fibers: the unchanged parity argument of the 179969-degree parent applies. Section 1 gives m^2=O(1+H), hence H bounded on any erroneous tuple, independently of B, contradicting H>=log B for sufficiently large B. Therefore every rational solution has integer input.

## 3. Integer completeness, including dyadic normalization

Use the identical parent canonical points for X=m!=0 and the parent formal prime-supply ordering. The six-root lists are distinct since a>16; the scalar center is fixed before reference/slope preparation. The only modified requirement in the parent's completeness proof is the dyadic squareclass of a. We check it explicitly.

Normalize v_rho(rho)=1. As in section 3 of the symmetric six-contact parent and section 4 of models/compression_20261202/README.md, the primitive R has odd-coset slope valuation 3: the abscissa is a unit and the ordinate has depth 3. For nonidentity even multiples [2l]R, the formal parameter of 2R has depth 3. The integral formal group [2] series has linear term 2w and all other terms degree at least 2, so the linear term is uniquely minimal at any depth d>=3, with valuation d+2<2d. Odd multiplication preserves depth by the same reasoning. Thus v_rho(S_[2l]R)=-(3+2v_2(l)), an odd negative integer. Since v_rho(s0+rho*s1)=min(2v_2(s0),1+2v_2(s1)) with distinct parities, T=2s1 has v_2(T)=2 for odd m, and v_2(T)<=-1 for nonzero even m. If m is odd then a=B+16+m^6+T^6 is 1 mod 8. If m is even, T^6 dominates the remaining integral terms and a/T^6 is in 1+8 Z_2. Both cases make a a nonzero dyadic square. All other real, nonselected-prime and selected-prime preparations are those of the symmetric-six and paired-slope parents; in particular the leading term 36a/z at large z is a dyadic square times the prescribed class of z, and the canonical z is a dyadic square. The same pole theorem therefore supplies both ordinary pole witnesses and its terminal square root. The exterior factor supplies zero. No new finite choice or variable is required.

## 4. Degree and exact coefficient prescription

Use the same four raw weight pairs (8,2),(10,6),(2,0),(6,4), exponents 1,1,2,2 and the same field clearing as the parent. Now deg(a)<=6; the two contact polynomials G6(a+-z) have degree <=36 and their difference has degree <=31 (each term contains z). Hence w(P_c)<=67 and w(Q_c)<=72. The factor bounds are 75,78,72,80; their sum is 305. Then

    w(J0),w(T0)<=610; w(J')<=689; w(K0)<=761;
    w(rad)=2*761+2*(2*72+4)=1818;
    w(q)<=909; terminal envelope degree 910.

The point envelopes total 18 and the guard degree is 8+67+72=147. The same rank-128 bounded-prefix separator has weight <=928. Consequently the original determinant formula with precisely these substitutions is a complete finite rational coefficient prescription of degree at most

    1+128*(1+147+928) = 137729.

Clear fixed rational denominators and normalize content. No numerical sufficient B or fully expanded polynomial is asserted.

## Scope of verification

The exact arithmetic ledger and dyadic residue cases are reproduced by check_linear_anchor_20261208.py. Executed locally: exact margin 1435058/2994003, exact degree ledger, 32 actual slope valuations and 160 dyadic-square fixtures passed. The main new mathematical proof is the linear slope height argument, with the original published family height theorem, and the uniform abc/contact calculation above. The inherited group, prime-pattern and BB hypotheses are not independently re-proved. No 10-variable construction is asserted. The repository-wide check is outstanding because the container's git network access failed.
