# Quotient compression: 102–107 variable joint native growth circuits

2026-12-07. **Conditional families, not new unconditional defining polynomials.** This package improves the [joint native-depth circuit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4ff6fb7fd06cb21e1367ee80c8da08626b686a3c/computation/mixed_native_joint_depth107_20261207/README.md), keeping its arithmetic assumptions, exclusions, label charts, scalar masks, comparisons, height estimates, prime supplier and Bhargava–Burungale-dependent native-pole converse. Credit Carbon for the mixed-carrier architecture and prior register compression and the variable-bounds chat for the single native pole charging all four odd-contact supports. The new quotient rechart and square absorption remove two coordinates at fixed scalar strength; they do not prove the missing uniform mass/coverage statement.

## 1. Complete row replacement

Write x_i=g_i^2, eta_i^2=x_i^2-2 and W_i=(x_i,g_i eta_i)=[i]P for P=(9/4,-21/8). Let D=F+1/F, C=193^N, N positive even, a in 6..11, k=2^(a-1). The retained scalar amplifier stores D^2,D^4,...,D^(2k); in particular D^k already exists.

Instead of the five growth registers Y,H,G,G2,R of the earlier joint circuit, use three H,G,T with these quadratic rows:

    H eta_j = g_j(4 x_j-9),
    H G = H^2+1,
    T (G+D^k) = g_c.

Use the same seven projective registers P0,Z0,p0,q0,X0,U0,V0, now with the pole rows

    G P0 = 7 p0^2,
    G Z0 = 7 q0^2,
    X0 = 1-P0 Z0,
    U0 V0 = T^2-7G,
    (X0+P0-Z0) U0 = (X0-P0+Z0) V0.

Since x_j^2=2 and g_c=0 cannot occur on the rational parent charts, eta_j and g_c are nonzero. The middle equation excludes H=0 and G=0. The third excludes T=0 and G+D^k=0. H nonzero also excludes j=+/-1. Thus the growth argument is precisely

    b0 = 7G/T^2 = 7G(G+D^k)^2/g_c^2.

The new H is the old contact H divided by eta_j^2; its squareclass is unchanged. The new effective growth numerator G(G+D^k)^2 is not claimed to be identical to the earlier G(G^2+D^(2k)); the valuation and preparation arguments below establish the necessary replacement properties directly. None of the rational indices is a new quantified coordinate. All retained rows are the same as in the pinned native builder with a extended to 11. The width is 96+a, row count 80+a. The standalone compiler consumes the exact 107-coordinate original mixed growth parent, verified by its Git blob, and rejects unaccounted uses of removed coordinates.

## 2. All four supports, including completely split primes

Keep the fixed exceptions of the joint native-depth source. Write d=4x_j-9. At a prime p on one of the four disjoint odd-depth supports, let b>0 be its odd depth. On the denominator support, valuations of g_j,eta_j,d are respectively -b,-2b,-2b. On each of the numerator, ordinate and translated supports precisely the corresponding factor has valuation b and the other two are units. Consequently v(H)=-b,+b,-b,+b respectively. In all four cases v(G)=-b. Because k is even, v(D^k) cannot equal -b, and

    r = v(G(G+D^k)^2) = -b+2 min(-b,k v(D)) <= -3b,

with r odd. In particular cancellation and the denominator G+D^k=0 are impossible at these places. The projective-pole parity proof applies to G,T verbatim: for odd v(7G), the factors 1 +/- P0 and 1 +/- Z0 have equal finite valuations in pairs, even if P0 or Z0 vanishes. Factoring the last equation shows that 2v(T)>v(7G) would make v(U0 V0) both odd and even. Equality is impossible by parity. Hence 2v(g_c)<r for p != 7. The argument includes all projective boundary witnesses.

Set a_c=-v(g_c). By the inherited isometric formal-logarithm comparison, v_p(c)-v_p(j)=a_c-b on the first three supports (doubling if necessary), and v_p(c)-v_p(j-epsilon)=a_c-b on the translated support, with epsilon in {+1,-1}. These comparisons cancel the common entry depth, not an assumed entry depth one. Thus v_p(c)>=a_c-b>b/2, uniformly over all four supports. The denominator contact's stronger weighted bound from the five-register version is lost; the full unweighted odd-contact mass bound log B>=L_all(j)/2 survives.

If t=-v_p(X)>0, outside the fixed input leading-coefficient exceptions v(D)=-6t. Now

    a_c-b > max(b/2,6kt-b/2) >= 3kt.

Therefore log B>=3k L_R, where L_R sums the input denominator depths times log p over the four actual odd-source-contact supports. Arbitrary even input depth is covered at those primes; even source contact depth remains uncharged.

## 3. Sufficient endpoints, uniformity and completeness

The scalar anchor argument is unchanged: A=k+1, 193^(N+A) M^A divides |j| and |c|/gcd(|c|,|j|), where M is the exterior scalar radical. The inherited upper bounds on a false comparison are log B<=K(1+M log(2M)) and log B<=(56/5)h(X)+O(1) with the parent fixed-anchor uniformity. Thus a uniform L_all(j)>=kappa |j|^theta with theta>1/A suffices, as in the parent. Alternatively a uniform coverage fraction L_R>=theta h(X) with theta>(56/5)/(3k) suffices on that restricted domain. No assertion of either global premise is made. Larger A is useful because the corresponding mass exponent is weaker. At a=9 we reproduce the earlier 257 anchor and 768 charge in 105 coordinates; at a=11, A=1025, charge 3072 and sufficient coverage fraction >7/1920 in 107. At a=6 the corresponding numbers are A=33 and charge 96 in 102 coordinates.

For integer completeness keep the ordered preparations of the pinned parent. Prepare j as a divisible multiple of the reference label, with arbitrarily deep even dyadic formal depth a0>=4 and parameter -x_j/y_j of squareclass -1 by the same odd-multiplier progression. The quotient H is the parent's old H divided by eta_j^2, so is a dyadic square, now of depth v_2(H)=2-a0<0 even. Hence G=H(1+H^-2) is a dyadic square. Along the fixed progression choose the real point near the identity with y_j>0 and x_j>9/4; H and G are then positive. Fix j before c. D^k is a positive rational constant for the fixed input, so G+D^k is nonzero. The effective numerator G(G+D^k)^2 is positive and has dyadic squareclass one. Choose c a divisible multiple sufficiently deep at the finite odd-valuation primes of 7G (equivalently of 7G(G+D^k)^2), at 2, and all old finite preparation places, and near the real identity. Then 7G/T^2 belongs to (0,1), has square reduced denominator, class 7 over Q_2 and v_2>=4. Apply exactly the parent's native-pole converse and projective lift with R=G and denominator T, and finish the inherited scalar/ordinary construction. This does not move c after selecting ordinary primes, or require a new simultaneous approximation theorem.

## 4. Exact compiler census

| a | width | quadratic rows | monomials at N=20 | A | charge |
|---:|---:|---:|---:|---:|---:|
| 6 | 102 | 86 | 1005 | 33 | 96 |
| 7 | 103 | 87 | 1008 | 65 | 192 |
| 8 | 104 | 88 | 1011 | 129 | 384 |
| 9 | 105 | 89 | 1014 | 257 | 768 |
| 10 | 106 | 90 | 1017 | 513 | 1536 |
| 11 | 107 | 91 | 1020 | 1025 | 3072 |

Every expansion is degree four, full coordinate support, coefficient of x1^4 one, content one, maximum coefficient 608 bits at N=20. Both exact expansion algorithms (ordered pairs and triangular pairs) ran on every width. The valuation grid checked 120600 profiles including 9600 input-pole profiles in this session. The included Python checker independently reproduces that finite grid. No full repository CI or global mass theorem is inferred from these finite checks.

    node build.mjs 20 6 --write
    node build.mjs 20 9 --write
    node build.mjs 20 11 --write
    python3 check_valuations.py

The census includes all six widths. The displayed N=20 polynomials are fixtures, not certified defining members. The 102–107 conditional circuits do not replace the unconditional record.
