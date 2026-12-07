# Joint all-odd-contact native growth and input-depth amplification (107 variables)

2026-12-07. Research checkpoint, **not an unconditional definition**. Retain the global premises of the original mixed carrier and the variable-bounds chat's [native growth pole](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/22c3f35e54784f7416ebd8fc8ac7341a12474886/computation/mixed_native_growth107_20261207/README.md), including the scalar masks, elliptic comparison and height arguments, Gaussian prime supplier and Bhargava–Burungale-dependent native-pole converse. Credit Carbon for the mixed-carrier architecture and prior compression, and the variable-bounds chat for the single native growth pole replacing three quaternion tests. The original source is pinned by Git blob in build.mjs.

## One changed quadratic row

Use the native builder with a=9, so Dpow9 = D^512, D=F+1/F, C=193^N. In the growth block retain Y=g_j eta_j, H=Y(4 x_j-9), HG=H^2+1, the native pole rows for 7R/g_c^2, and replace only

    G2 = G^2

by

    G2 = G^2 + D^512,   R = G2 G.

The added term is a stored coordinate already used by the scalar amplifier. H and G are nonzero on rational witnesses; G2 is positive because D^512 is a nonnegative rational power and G is nonzero. Thus R is nonzero. All 91 equations remain quadratic, 107 variables including input. The original scalar and ordinary equations are unchanged.

## Exact charge at every odd source contact, independently of residue class

Let b be the positive odd depth at one of the four disjoint source contacts (denominator of g_j; numerator of g_j; positive valuation of eta_j; positive valuation of 4x_j-9) outside the fixed exceptions in the parent and primes dividing the leading coefficient of F. As in the pinned native proof, v_p(G)=-d with d=5b on the first support and d=b on each other support. The two summands of G2 have valuations -2d and 512 v_p(D). The first is 2 mod 4 and the second 0 mod 4, so cancellation is impossible and

    v_p(R) = -d + min(-2d,512 v_p(D)) <= -3d, and is odd.

For p != 7 the projective pole parity gives 2 v_p(g_c) < v_p(R), including the exceptional projective fibers. Write a_c=-v_p(g_c). The same formal-logarithm comparison as in the pinned native proof gives v_p(c)-v_p(j)=a_c-b on the first three supports (doubling if needed) or v_p(c)-v_p(j-epsilon)=a_c-b on the translated support. The latter has j-epsilon nonzero by H!=0. In particular v_p(c)>=a_c-b>b/2, and the inherited unconditional local charge log B >= L_all(j)/2 survives unchanged. No assertion about even source depth is made.

If t=-v_p(X)>0, the degree-six input F has unit leading coefficient away from the newly fixed exclusions and v_p(D)=v_p(F)=-6t. Now

    a_c-b > (d+max(2d,3072t))/2 - b
          >= max(b/2,1536t-b/2) >= 768t,

since d>=b. This applies to every positive input depth t, even or odd. For R_j the four odd-source-contact supports and L_R=sum_{p in R_j} max(0,-v_p(X)) log p, summing gives log B >= log|c| >= 768 L_R. In contrast with the quaternion amplifier, no residue-class exclusion is imposed on these moving supports. This is coverage *at odd source contacts*, not global coverage of all input primes.

## Two sufficient endpoints (no uniform coverage theorem)

The native scalar argument retains A=257 and 193^(N+257) M^257 | |j|, where M is the exterior scalar radical. The old false-comparison bound log B<=K(1+M log(2M)) and log B>=L_all(j)/2 show that a uniform L_all(j)>=kappa |j|^theta with theta>1/257 is sufficient. This remains unproved.

Alternatively the preceding [joint input-depth argument](../mixed_growth107_input_depth_20261207/README.md) gives, on false input comparison I != 0, log B <= (56/5) h(X)+O(1) with the fixed-anchor family uniformity. Hence on the restricted domain L_R >= theta h(X), theta>7/480, the two inequalities force bounded h(X) and then bounded B, contradicting the growing fixed anchor for sufficiently large even N. This restricted-domain endpoint requires no source-mass hypothesis. The remaining global question is whether every false input can be excluded without assuming either uniform odd-source mass or coverage. Arbitrary local even-depth data alone cannot establish that; see the sibling semilocal receiver's local obstruction.

## Ordered integer completeness relative to retained premises

Keep the native preparation order. For fixed integer input choose j0 divisible as in the native proof, then make the dyadic formal depth a0 even and arbitrarily large, with local parameter t_j=-x_j/y_j of squareclass -1 by choosing an odd multiplier mod 8. This retains all required finite divisibility conditions. There v_2(H)=2-5a0 is negative even and H is a dyadic square, hence G=H(1+H^-2) is a dyadic square with arbitrarily negative valuation. Since the input D is already fixed, ensure v_2(D^512/G^2)>=3. Thus R=G^3(1+D^512/G^2) is a dyadic square. Along the fixed progression choose the real point near the identity with H>0, which gives R>0. Fix j before c. Choose c a divisible multiple of j sufficiently deep at every prime of odd valuation of 7R, at 2 and at the old finite preparation places, and near the real identity. Then 7R/g_c^2 is in (0,1), has square reduced denominator, class 7 over Q_2 and v_2>=4. Apply exactly the native-pole converse and its projective lift from the parent, and finish the inherited scalar/ordinary construction. No new approximation theorem is used.

## Reproduction and limits

The standalone builder consumes the exact pinned parent-system.json, and the two BigInt coefficient expansions (triangular pairs and full ordered pairs) agree. At N=20: 107 variables, 91 quadrics, 1016 monomials, degree 4, 608-bit maximum coefficient, content one, full support. This N=20 fixture is **not** certified defining. This run also checked 60802 integer valuation profiles for the new row in JavaScript; check_valuations.py reproduces the grid. The global premises and missing mass/coverage theorem are not proved by these checks.

    node build.mjs 20 9 --write
    python3 check_valuations.py
