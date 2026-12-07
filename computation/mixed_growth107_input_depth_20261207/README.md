# Joint input-pole and source growth at width 107

2026-12-07. Research continuation, **not an unconditional defining quartic**. We use the [translated amplifier at 66c8e26](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/66c8e26d3ef2b127df2cc28133c32d5ff4cd8c86/computation/mixed_growth107_ordinate_amplifier_20261207/README.md), including its retained arithmetic premises and its ordered integer preparation. The mixed architecture is due to Carbon; the signed translated contact comes from the variable-bounds chat and the preceding lead review. The new result is a direct input-height route that does not require the uniform positive-power mass hypothesis on the restricted domain described below.

## 1. Two new exact quadratic systems

Write g=g_j, x_j=g^2, D=F+1/F, C=193^N. Keep the two original trace scales x_j for a=-1,5, and L=(2g+3)^2 for a=-2, with central traces 0,-3,2/3 respectively. Keep the private norm registers. Change the middle quaternion coefficient to -(g+3/2), negating exactly the two Q terms in its trace row. Outside the fixed exceptions the Hilbert symbol for a fixed unit a depends only on the parity of the valuation of the second coefficient; this sign change preserves the three detected sets. At the real place at least one of the first and middle algebras is now division: (-1,g) if g<0 and (-2,-(g+3/2)) if g>0.

**input129:** keep the scalar anchor with D^256. Replace the shared growth row by
$$g_c K=x_j^2+2+D^{256}.$$
D^256 is already stored, so this is quadratic.

**full65:** instead repurpose the D^256 register as
$$V=D^{128}(2x_j+3g),\qquad g_c K=x_j^2+2+Vg.$$
Use D^128 instead of D^256 in the two scalar ratios and odd tag. Exactly the same modulo-four argument as in the pinned parent gives the scalar anchor
$$193^{N+65}M^{65}\mid j,\ r=|c|/\gcd(|c|,|j|).$$
For input129 the anchor remains 193^(N+129) M^129. The two variants each have 107 rational registers (including the input) and 87 residual quadrics. At L=0, g=-3/2, the middle trace row forces K=0 over Q, whereas both new right sides are strictly positive at g=-3/2 (V=0 for full65). Thus L is nonzero on any accepted tuple; no new inverses or guards are needed.

## 2. Direct all-depth input-pole charge

Exclude the fixed bad primes, including coefficient denominators, 2,3,7,113 and prime divisors of the leading coefficient of F. The input rows give the same degree-six polynomial F and degree-eight polynomial gamma as the parent. At any remaining input pole t=-v_p(X)>0, v_p(F)=-6t and v_p(D)=-6t, including even t. Denote by R the union of the detected signed denominator, signed numerator, and shifted contact sets of the parent (with the stated fixed exclusions). These sets are disjoint. At a p in R, at least one trace is integral because its quaternion is division; its central trace is integral as well.

For input129, if v_p(g)=-b with b positive odd, v(x_j^2+2)=-4b and v(D^256)=-1536t; equality would force b=384t even, impossible. The trace scale has valuation -2b, so the target formal depth satisfies
$$-v_p(g_c)\ge\max(2b,1536t-2b).$$
The formal logarithm cancels the entry depth, proving
$$v_p(r)\ge\max(b,1536t-3b)\ge384t.$$
If v_p(g)=b>0 is odd, the constant term 2 is a unit and D^256 strictly dominates. At a detected numerator prime the trace scale is x_j of valuation 2b. Translation by (0,0), followed by doubling, gives the source formal depth b, hence
$$v_p(r)\ge1536t+b.$$
The -2 character is necessarily split at a numerator prime by eta_j^2=g_j^4-2; there is no missing numerator test. At a shifted contact v_p(g+3/2)=d>0 odd, the base numerator is a unit (113/16 modulo p), L has depth 2d, and D^256 dominates. The difference W_j-epsilon P has formal depth d, with nonzero index j-epsilon. Comparing it with W_c gives
$$v_p(c)\ge v_p(j-\epsilon)+1536t+d\ge1536t+d.$$
The shift sign epsilon is determined by the reduction of the ordinate. Thus summing over the disjoint detected input-pole primes gives
$$\log B\ge\log|c|\ge384\sum_{p\in R}(-v_p(X))_+\log p=384L_R.$$
This holds for every accepted rational tuple and **does not depend on a mass hypothesis**. Away from input poles the old denominator mass is still entirely preserved (the tie -4b=256v(D) is impossible for odd b). At numerator and shifted contacts with v(D)=0 a new cancellation can occur, so preservation of their full mass is NOT claimed for input129.

For full65 write v=v_p(D). The extra numerator term Vg has valuation -3b+128v at a denominator contact, 2b+128v at a numerator contact, and d+128v at a shifted contact. None can tie the old leading valuation -4b,0,0 respectively because b,d are odd. This preserves **all** the parent signed and shifted mass, with the additional bound, at input poles:
$$
\begin{array}{c|c}
\text{contact}&\text{index lower bound}\\ \hline
v(g)=-b & v_p(r)\ge\max(b,768t)\\
v(g)=b & v_p(r)\ge\max(b,768t-b)\ge384t\\
v(g+3/2)=d & v_p(c)\ge\max(d,768t).
\end{array}
$$
In particular the same direct height inequality holds. The proof uses the actual depth of W_j or W_j-epsilon P, not an assumed unit entry depth. The alternative 65 anchor retains the sufficient old mass exponent eta>1/65, rather than >1/129.

## 3. Restricted exactness independent of mass

For either variant, the unchanged ordinary comparison and mixed aggregate give, for a false comparison I=|num(gamma-n)|>0,
$$B^2\ll 1+I^{7/6}+M\log(2M),\qquad I\le 2B\exp h(\gamma).$$
The constants are independent of N, as in the parent. Absorb the scalar term using the 65 or 129 anchor; the remaining inequality gives
$$\log B\le\frac75 h(\gamma)+O(1)\le\frac{56}{5}h(X)+O(1).$$
The last inequality is the ordinary polynomial height upper bound for gamma of degree eight with fixed rational coefficients. Consequently, for any fixed theta>7/240, every sufficiently large false tuple satisfying
$$L_R\ge\theta h(X)$$
is impossible. Bounded-height false tuples are eliminated by the fixed anchor 193^N for sufficiently large even N, since the upper-bound constant is independent of N. The claim is restricted to that actual coverage inequality on tuples; it is not asserted that every noninteger input satisfies it. No arbitrary-degree finite deletion guard is inserted in a quartic.

Input129 additionally gives a real charge. On either sign branch of g, the real division trace implies |K|<=70 x_j (use |g|>=2^(1/4) and L<25 x_j). Positivity and AM-GM give
$$|g_c|\ge (x_j^2+D^{256})/(70x_j)\ge D^{128}/35.$$
Using the fixed CM real elliptic-logarithm bound already used in the definite receiver (Ably, AIF 50 (2000), Thm 2.1, [DOI](https://doi.org/10.5802/aif.1745)), one obtains 128 log D <= K_E log B+O(1). Since F is positive of degree six, this also gives 768 log^+|X| <= K_E log B+O(1). We have not proved that the fixed constant K_E is small enough to close the quartic for every archimedean-dominated input. The explicit finite-place coverage threshold above does not depend on K_E.

## 4. Ordered integer realization

Retain the parent scalar and ordinary preparation. Fix X integer, then W_h, W_j, using g_j>0. All the new numerators, scales and quaternion coefficients are now fixed; the scale L is positive. Choose W_c among divisible multiples of W_j, sufficiently deep at the scalar and at all finitely many actual division primes, and arbitrarily near the real identity. This makes K small at each division place, including the real division place introduced by the sign change. Every central discriminant is a nonzero square multiple of its first quaternion coefficient, so remains nonsquare locally under these open conditions. For a globally split algebra the companion matrix always suffices. The quadratic embedding theorem therefore realizes all three traces, independently with the same K. The scalar parity and mask arguments are unchanged (in full65 the new scalar power is even); choose W_c deep enough also for the aggregate at scalar places and at 7. The old real slope difference remains <=-17. All these choices precede the ordinary prime selection. This is integer completeness relative to the same inherited inputs, not an independent proof of those inputs.

## 5. Exact replay and open gap

Run node build.mjs and python -B check_valuations.py from this directory. The copied parent is authenticated by its Git blob, and the builder verifies support, degree, content and every output coefficient at N=20. The input129 fixture has 1063 monomials, and full65 has 1066; both have 608-bit maximum coefficients. The exact BigInt expansion and 61,470 input valuation profiles plus 132,225 arbitrary-depth no-tie profiles were executed during construction. These finite checks support, but do not replace, the symbolic proof. Neither fixture has certified global soundness. A uniform lower bound for L_R/h(X), or a different global growth theorem, is still needed. This is a new direct route to bypassing mass, not another claimed decrease of the original exponent threshold.
