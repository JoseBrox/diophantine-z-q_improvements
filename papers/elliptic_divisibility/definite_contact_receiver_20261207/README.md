# A definite two-coordinate receiver with no coefficient-depth penalty

Date: 2026-12-07. Partial 16-variable exactness, not a global definition. Use the high-precision 14-coordinate receiver at [e5f487d](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/elliptic_divisibility/high_precision_receiver_20261207/README.md), including its finite algebra selector, rational cyclic carrier, fixed exceptions, height bounds and ordered mixed pole realization. This complements the late quaternion clipping lemma: use an early, always negative coefficient, with rational contact functions whose depth is known exactly in a translated or torsion-multiple formal disk. No claim is made that the selected contacts capture every input prime.

Let W_i=[i]P, P=(9/4,-21/8), E:y^2=x^3-2x, x_i=g_i^2; c,j are nonzero integer labels, not rational variables. Fix D>0 and let tau_a=1+3X^2, where X is the parent's shifted rational input. Write r=|c|/gcd(|c|,|j|), B=max(1,|n|,|c|,|j|). Take a=-3 and a fixed negative rational function b of x_j as specified below. Append the trace criterion
[
 T=1+\frac{\tau_a^D(b^2+b^{-2})}{g_c},\qquad T^2-4=-3U^2+bV^2+3bW^2.
]
Only V,W are new ordinary rational variables: U is one finite monic quadratic root in the parent's rational-character selector, after the same localization/denominator procedure. This doubles the finite-algebra rank bound on the main branch (2048 to 4096), not the ordinary width. The trace is just a rational expression, not a register. In both families all new denominators are nonzero on the carrier (no identity or torsion, and b<0); guard the rational-function expressions as usual. The total is 16. The pure-quaternion norm identity realizes reduced trace T and norm one in (-3,b). At every finite division place T is integral, and at the real division place |T|<=2. The real inequality is
[
 |g_c|\ge (2/3)\tau_a^D .
]
This sign is forced on all rational tuples, not selected existentially. In particular no additional positivity witness or squareclass-changing sign guard is needed.

At p outside the fixed exceptions, odd and not 3, with (-3|p)=-1 and v_p(b) odd, let t=(-v_p(X))_+. Because 1+3X^2 is a norm from Q(sqrt(-3)), its valuation at such an inert prime is exactly -2t (including integral X). The two terms b^2,b^-2 have distinct valuations, so
[
 -v_p(g_c)\ge 2D t+2|v_p(b)|.
]
There is no coefficient-depth subtraction or cancellation; all even input pole depths are included at these primes. Here are two concrete families.

## 1. Off-component rational translates

For fixed m=1,...,M put R_m=[m]P+(0,0), q_m=x(R_m)=-2/x([m]P)<0, and b=-product_m(x_j-q_m). These are explicit fixed rational constants; all factors are strictly positive in every real tuple. Outside the fixed primes of bad reduction, denominators, y(R_m), and differences q_m-q_l, a pole of x_j contributes an even valuation and hence does not ramify. At an odd valuation of b there is a unique m with d=v_p(x_j-q_m)>0, and v_p(b)=d. The reduction of W_j is epsilon R_m for exactly one sign epsilon. The local parameter at that point can be taken to be x-q_m, since 2y(R_m) is a unit. Translation to the origin and doubling preserve this depth, and [2](W_j-epsilon R_m)=[2(j-epsilon m)]P is formal of depth d. The index j-epsilon m is nonzero: otherwise W_j-epsilon R_m is the nonzero rational two-torsion, which does not reduce to the origin at an odd good prime. Also [2]W_c is formal of depth at least 2D t+2d. Applying the same good-prime formal logarithm to the two multiples of [2]P proves
[
 v_p(c)-v_p(j-\epsilon m)\ge 2D t+d.
]
This is an absolute-index charge (not a reduced-index charge with j); in particular summing gives log|c|>=sum (2Dt+d)log p over the actual ramified contact primes. It captures arbitrary even input depths there.

## 2. Order-four torsion contacts at finitely many levels

Let L>=1 be fixed, x_k=x([2^k]W_j) for k=0,...,L-1, and b=-product_k(x_k^2+2). The duplication formula
[
 x(2W)=\frac{(x(W)^2+2)^2}{4x(W)(x(W)^2-2)}
]
computes all x_k by rational functions of x_j, with no new ordinary coordinates. Every factor is positive over R. At a good odd p, if v_p(x_k^2+2)=d>0, the abscissa is a unit, the denominator in the duplication formula is a unit, and [2^(k+1)]W_j has abscissa of valuation 2d. It reduces to (0,0). Applying duplication again gives [2^(k+2)]W_j formal of depth d. All earlier levels have unit x_i^2+2, since an earlier contact would give reduction order 4 at that level and subsequent reduction to two-torsion or identity. At level k+1 the factor is a unit; each later factor has valuation -4d, because multiplication by 2 is a unit on the formal group. Thus at most one contact occurs, and in its presence v_p(b)=d-4d max(0,L-k-2); in its absence all factor valuations are even. In particular an odd v_p(b) gives a contact of odd depth d and |v_p(b)|>=d. Comparing the logarithms of [2^(k+2)]W_j and [2^(k+2)]W_c proves
[
 v_p(r)\ge 2D t+2|v_p(b)|-d\ge 2D t+d .
]
This charges both the contact mass and the entire input denominator depth into the reduced index, not just into c. No first-entry-depth assumption is used.

The tempting choice a=-1 in this torsion family gives no moving odd-prime division places: a contact with (-1|p)=-1 implies (-2|p)=1, so p=3 mod 8. For the CM curve at such inert p the group has order p+1, with 2-part exactly 4. Every W_j is a double, so its reduction cannot have order divisible by four. This is a genuine obstruction to that coefficient choice, not a global coverage theorem. The choice a=-3 avoids it; actual rational cyclic contacts with (-3|p)=-1 are present in the checker. For any fixed M,L one may also multiply the two b-families, excluding the finitely many primes where a fixed R_m reduces to a point killed by [2^(L+1)] (and the earlier fixed chart/collision primes). Such primes are finite since [2^(L+1)]R_m is a fixed nontorsion rational point. On a translate contact all torsion factors are units; on a torsion contact all translate factors are units. Thus the same two local inequalities apply to their union. One trace suffices.

## 3. Ordered integer completeness

For integer input prepare the old W_j at the finite scalar and fixed places and in its real reference arc. This point can be fixed first. Its coefficient b is then fixed, strictly negative, with finite quaternion ramification. Choose W_c among divisible multiples of W_j with arbitrarily deep formal neighborhoods at that finite ramification set and the old scalar places, and real recurrence arbitrarily near the identity. This is possible in one index progression, because each fixed local subgroup has finite index and every nonzero multiple of the generator is dense in the real identity circle. These choices satisfy the scalar requirements with c deeper than j; choosing c after j rather than the reverse avoids the foreign-reference obstruction. At all finite division places T tends to the central trace 1, whose nonzero discriminant is -3, a local nonsquare at every division place. This holds also at 2 and 3 by openness. At the real division place T tends to 1 from one side, with |T|<2 for sufficiently large |g_c|. Thus the quadratic embedding criterion gives rational trace witnesses simultaneously. The old aggregate, slopes and ordinary prime supplier are prepared afterwards, as in the parent. There is no required approximation of later witnesses by the coefficient b. All finite algebra guards and arithmetic inputs of the parent are retained.

## 4. What this proves and what remains missing

Let R be the actual exterior odd ramification set of one of these coefficients, and A=log(1+3X^2), L_R=sum_{p in R}(-v_p(X))_+ log p. The finite inequalities give 2D L_R<=log|c|<=log B (and log r for the torsion-only family). The fixed CM real elliptic-logarithm bound gives log^+|g_c|<=K log(2+B)+O(1). The dependence linear in log B for fixed CM logarithms follows from Ably, *Formes lineaires de logarithmes de points algebriques sur une courbe elliptique de type CM*, Ann. Inst. Fourier 50 (2000), Theorem 2.1, [DOI](https://doi.org/10.5802/aif.1745): apply to the fixed logarithm of P and a real period (the period is a logarithm of the identity), and the coefficients c and the closest period multiple; the linear form is nonzero by nontorsion and its coefficients are O(|c|). Near the origin the x-coordinate has a double pole. Hence
[
 D(A+2L_R)\le(K+1)\log B+O(1).
]
The high-precision false-comparison upper bound in the parent has arbitrarily small leading coefficient of H=h(1+X^2) in log B, with logarithmic error. For any fixed theta>0, these 16-coordinate tests exclude all sufficiently large false tuples satisfying A+2L_R>=theta H, after choosing D and the ordinary precision with strict margin and deleting the bounded-height nonintegers by the parent finite guard. This criterion does not require coefficient-height penalties. But it is a *restricted* exactness statement; the actual ramification may omit every large even-depth denominator prime. No lower bound on A+2L_R for all false witnesses is proved. In particular the rational-carrier local squareclass obstruction of the preceding review still applies. These finite menus do not prove global 16-variable exactness.

## 5. Exact finite check

Run python -B papers/elliptic_divisibility/definite_contact_receiver_20261207/check.py. Actual Fraction arithmetic on the rational elliptic curve checks 155 shifted contacts, including 81 ramified cases and 2025 even-input-depth valuation profiles, plus 39 pole cases. The three-level torsion test checks six contact depths (all six ramified for a=-3), 112 pole cases, and 150 even-input-depth profiles. The same six contacts have no ramification for a=-1, consistent with the group-order obstruction. These finite checks were executed; the general depth identities and ordered realization are proved above. Full repository integration and inherited global arithmetic review remain outstanding. Credit Carbon for the broader mixed-carrier architecture and the variable-bounds chat for the high-precision receiver; this coefficient construction and local analysis are the lead continuation.
