# Arbitrarily long translated-contact windows in the direct native 16-variable receiver

2026-12-07. **Partial exactness, not a literal definition of Z.** This is a follow-up to the [direct native detector](../fixed_depth_twist16_20261207/direct_native.md) at immutable base 912d739bccc21e243c7fabcb8f8c100ddc186e68, itself based on the 14-coordinate diagonal receiver in PR #2. The new normalization allows simultaneous exact semilocal integrality, subpolynomial false-input counts, and arbitrary fixed finite windows of translated numerator contacts. No abc, OM or WM assumption is added. All inherited arithmetic qualifications (rank and group, modular and aggregate trace-height estimates, ordinary-prime supplier, mixed-class realization and Bhargava–Burungale native converse) remain in force. The sufficient anchor is ineffective.

## 1. Statement

Fix a finite set S of primes, an even integer m >= 466, and positive epsilon and delta. There is one polynomial with sixteen total rational coordinates (including x) whose projection contains all integers, is integral at every prime in S, and has at most O_{S,m,delta,epsilon}(H^delta) accepted nonintegers of naive height at most H.

Write x=a/b in lowest terms, b>0, H_x=max(|a|,b), and retain the parent input label

    G0(x) = product_{i=0}^{465}(x-i),
    tau = 1+G0(x)^2 = A/b^932.

For a nonzero integer n, let O_E(n) denote the product of p^v_p(n) over odd valuations outside the fixed exception set E, with the full odd depths retained. Define the homogeneous quartics

    J_a = a^4+a^2 b^2+b^4,
    Jplus_a = J_a+8b^4,
    C_a = (b^2+2a^2)b^2+product_{i=0}^3(a-i b).

The same polynomial can be chosen so that every accepted noninteger satisfies

    log O_E(J_a) + log O_E(Jplus_a) + log O_E(C_a)
      + log O_E(A) + sum_{i=0}^{m-1} log O_E(a-i b)
      < epsilon h(tau).

The set E is fixed before the input, the native exponent and the anchor. It depends only on S and m. In particular, after choosing epsilon sufficiently small and the anchor sufficiently large, a single such polynomial also rejects every noninteger with two distinct squarefree translated numerators |a-i b|, |a-j b| for i,j in the chosen window, regardless of the denominator. The same holds if any one of J_a,Jplus_a is squarefree. These exclusion domains and the semilocal and sparsity conditions now coexist within the same 16-coordinate budget. This does not claim that every remaining input has two squarefree translates.

## 2. Dyadic normalization preserving exact finite-place exclusion

Add 2 to S. Set K=product_{p in S, p odd} p. For each r in {1,3,5,7} take the least positive s congruent to r mod 8 and coprime to K. Such s exist by CRT. Use these four s and i in {0,1} as a fixed eight-element menu; they are constants, not variables. Put

    F_m = product_{h=0}^{m-1}(x-h),
    J = x^4+x^2+1,  Q = 1+2x^2,
    C = Q+x(x-1)(x-2)(x-3),
    R_i = 2^(2+i) K s J(J+8) Q^(1-i) C tau F_m.

In the parent direct pole, replace R by R_i. This changes degree from 946 to 946+m-2i; the leading coefficient in either branch is exactly 8 K s. The parity switch is accomplished by replacing Q by 2, not simply multiplying a fixed detector by 2. This preserves the negative odd valuation at every nonintegral input at 2 in **both** branches.

J,J+8,Q,tau are positive on Q. The monic integral C has no rational root, since it is strictly positive on all integers (the consecutive product of four integers is nonnegative). F_m has only the displayed integer roots. Add the explicit exceptional branch F_m=0, accepting exactly those integers without witnesses. On other inputs R_i is nonzero. For integer x outside this branch, F_m>0 since m is even. Each of J,J+8,Q,C,tau is an odd positive integer there, and R_i>0. Choose i congruent to v_2(F_m) mod 2. Then v_2(R_i)=2+i+v_2(F_m) is even and at least two. Exactly one of the s-menu classes makes the dyadic odd unit of R_i equal to 7 mod 8. This normalization works for every nonexceptional integer, irrespective of how large v_2(F_m) is.

For any rational x with v_p(x)=-l<0, all monic factors are led by their highest term. At an odd p in S, Q's leading coefficient 2 is a unit, v_p(Ks)=1, and

    v_p(R_i)=1-(946+m-2i)l.

At 2, v_2(Q)=1-2l for every l>=1, including l=1, and

    v_2(R_i)=3-(946+m-2i)l.

Both are strictly negative odd for every l>=1 and every menu choice; at 2 the depth is greater than 12. Thus the menu does not create an alternate branch evading the fixed-prime test. The normalization is polynomial in the actual rational input and uses no denominator or valuation as a coordinate.

## 3. Native surface, both projections and all branches

Use the parent with scalar tag k=3 and sufficiently large permitted fixed anchor L. Keep its 14 coordinates, guards, root menus and comparison conditions. On its nonzero cyclic point charts write x(W_j)=g_j^2, x(W_c)=g_c^2 on E_r:y^2=x^3-2x. Take a fixed positive integer D, and use the exact direct-native predicate

    t=4D+15, u=1/g_j, w=g_j/g_c, z=w/u,
    L1=1-R_i^(-t)u^2, L2=1-R_i^(-t)w^2, L3=1-R_i z^2,
    d=2^12 R_i (L1 L2 L3)^2.

All denominators and L1,L2,L3 are guarded nonzero. With just two additional ordinary coordinates e,U, U!=0, require finite roots of

    p^2=(1-e^2)/d,
    q^2=(U^2-e^2(1-d)^2/U^2)/d.

They yield e^2+d p^2=1, UV=e(1-d), U^2-V^2=d q^2 with V=e(1-d)/U. Use the [pinned Glazer native lemma](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236). It forbids every negative odd valuation of d, also for zero finite-root witnesses. If mu=v_p(R_i) is odd, all three nonconstant terms in L_h have odd valuation, and hence

    v_p(d)=delta_p+mu+2[min(0,2v_p(u)-t mu)
                     +min(0,2v_p(w)-t mu)
                     +min(0,mu+2(v_p(w)-v_p(u)))],

where delta_p=v_p(2^12). All three minima are nonpositive and there is no cancellation. At a fixed prime of negative input valuation section 2 gives mu< -delta_p, so d has negative odd valuation. Thus every rational character on every main branch is integral at S. The explicit exceptional branch is integral as well. This exact semilocal conclusion is independent of the height bound.

For integer completeness take the menu choice in section 2. The real and finite preparations of the pinned direct-native proof apply to this new fixed positive integer R_i, as follows. Include all positive odd-depth primes of R_i, the prime 2, and all old finite preparation places. First choose j sufficiently deep at these places that 2v_p(u)>t v_p(R_i) where needed and the old scalar reference conditions hold. Choose W_j close to the identity at the real place with positive g_j arbitrarily large, using density in the permitted finite index progression. Fix j. Choose c in a sufficiently divisible nonzero multiple progression of j so that 2v_p(w)>t v_p(R_i) and v_p(R_i)+2v_p(z)>0 at the prepared places, as well as the old scalar conditions. At the real place choose g_c close to sqrt(R_i) g_j^2. This target is in the image of the real identity circle for sufficiently large g_j. In a sufficiently small punctured neighborhood L3 is nonzero but small, L1,L2 approach 1 as g_j grows, and d lies in (0,1). The old real reference and relative point tests tend to zero in this preparation. Real density in the fixed c progression supplies actual cyclic points in this open neighborhood. None of these preparations requires R_i to have rational square root.

At every positive odd-depth prime of R_i all L_h are units, giving nonnegative valuation of d. At the other finite primes the valuation of d is even because R_i is integral. The denominator of d is therefore a square. At 2 all L_h are units and the class of d is 7, with v_2(d)=12+v_2(R_i)>=14. The native converse gives actual rational e,p,U,V,q with U!=0 (including its square-complement case). Finish the ordinary comparison prime supplier and remaining witnesses *after* fixing these cyclic points, exactly in the parent order. The new predicate then cannot change. All integers outside F_m=0 have a lift; the exceptional branch covers the others. No additional real inequality or local test is counted as a coordinate.

## 4. Enlarged disjoint charge

Let E contain 2, the primes dividing K and all four menu constants, the primes <=m, the prime divisors of all six pairwise resultants of J,J+8,Q,C and all four resultants of these polynomials with tau, and the prime divisors of their evaluations at h=0,...,m-1 (including tau(h)). All ten resultants are nonzero: a single modular reduction modulo 101 proves this by polynomial gcd, with the tau remainder computed by repeated reductions of G0. Every evaluation is a nonzero integer by the preceding positivity. This is a literal specification of E without requiring factorization; in particular no variable prime support is excluded.

At p outside E dividing one of J_a,Jplus_a,C_a,A,a-hb, the input is p-integral: the quartics are monic, A is coprime to b, and each translated numerator is coprime to b. All these supports are pairwise disjoint outside E, by the resultants/evaluation exclusions and the difference of two contact positions. Even the optional Q factor is a unit on them. Thus v_p(R_i) is exactly the corresponding positive valuation, independently of i,s. If that valuation mu is odd, the native exclusion makes v_p(d)>0, and each of the three minima in section 3 is greater than -mu/2 (p!=2). In particular

    v_p(u),v_p(w) > (t/2-1/4)mu > 2D mu.

Both cyclic points are formal. As in the pinned diagonal proof, their formal logarithms have ratio c/j and the isometric logarithm cancels the entry depth, yielding v_p(c)-v_p(j)=v_p(w)>2D mu. Hence 2D times the total logarithmic odd-depth charge in section 1 is at most log r <= log B, where r=|c|/gcd(|c|,|j|) and B=max(1,|n|,|c|,|j|).

On a noninteger input the parent label tau is nonintegral because its reduced denominator is b^932, so the parent comparison is false. Its [uniform input-height bound](../reduced_index_certificates_20261206/input_height.md) gives log B <= (21/8)h(tau)+O(1) with constant independent of allowed L. Choose D with 2D epsilon>21/8. The required divisor 67^(2L+1)|r forces h(tau) arbitrarily large on any false tuple as L increases, absorbing the constant. This establishes the strict inequality in section 1.

If two distinct translated numerators are squarefree, their respective exterior odd factors lose at most the fixed product of the primes of E. Moreover |h-h'|b <= |a-hb|+|a-h'b|, and |a|<=|a-hb|+h b. Thus their combined logarithmic odd charge is at least log H_x-O_m,E(1). Since h(tau)<=932 log H_x+O(1), sufficiently small epsilon and then a sufficiently large anchor exclude this entire domain. If J_a or Jplus_a is squarefree, its exterior charge is at least 4 log H_x-O_E(1) by positivity and the leading/constant monomials. (The polynomial need not rely on squarefreeness of C_a.) This yields the other claimed exclusion. The inherited fixed-curve quadratic-twist count from section 5 of the previous README uses only log O_E(J_a)<epsilon h(tau), which has been preserved. Choosing epsilon additionally small as a function of delta gives the stated subpolynomial count. No uniform squarefree-mass conjecture is used.

## 5. Coefficient specification and verification

Follow section 2 of the [pinned normalization README](../fixed_depth_twist16_20261207/README.md) for the exact parent finite-algebra selector, the two extra independent square-root adjunctions with denominator clearing, all nonzero guards, and the four zero/nonzero radicand branches. In each nonzero-root branch adjoin T_i^2=N_i D_i with physical root T_i/D_i; a zero branch instead includes N_i^2 as a residual. Apply its normalized separating-element recurrence to the two new roots and the parent's separator. Clear by the indicated product and use det(I-Y g M_Omega), where Y is the existing selector and g includes all new cleared guards and selected nonzero numerators. Add squares of the selected zero conditions to the squared determinant. With g=0 the determinant is one; with g!=0 separation and Galois invariance give a rational character from any rational determinant zero. Conversely a rational character lifts by Y=1/(g chi(Omega)). The rank is at most 4*2048=8192 per branch. Multiply these branch polynomials over all eight fixed choices (i,s), all four radicand cases and inherited parent menus, then multiply by F_m for the integer exceptions. Clear rational coefficients by fixed nonzero integers. This completely specifies a finite coefficient family in 14+2 coordinates, including the input. The old exceptional branch is contained in F_m=0. No new symbol is a coordinate. This is not a degree-optimized or explicitly sufficient numerical member: the anchor threshold remains ineffective.

Run python3 -B check.py. Independently executed finite checks: 10 modular resultant certificates; 576 exact integer normalizations; 11,376 fixed-prime denominator profiles across all eight menu choices; 160 exterior support profiles across all five support types; 275,520 signed native valuation profiles; and 10 exact rational real-neighborhood checks. The latter are not asserted to be actual elliptic multiples; their realization is the symbolic recurrence argument. Full checkout and the repository-wide verifier/PDF rebuild could not be run because local git cannot resolve github.com. No change to a literal defining-variable record is justified. The even slope at arbitrary new denominator primes still permits even negative depths; the global 16-variable target and unconditional 107-variable quartic target remain open.
