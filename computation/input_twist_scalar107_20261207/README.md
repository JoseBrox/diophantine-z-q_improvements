# Twist-enriched sparse quartics, exact fixed-prime exclusion, and joint source growth

2026-12-07. Research checkpoint, **not an unconditional definition of Z**. Parent: the [quotient-compressed native circuit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b42f6d449f33595e09585b3d2aeeeedba3c7c648/computation/native_quotient_compression_20261207/README.md), itself retaining Carbon's mixed-carrier architecture and the variable-bounds chat's scalar tags and native contact pole. The fixed-curve twist count is transferred from the [16-coordinate fixed-depth construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/912d739bccc21e243c7fabcb8f8c100ddc186e68/papers/elliptic_divisibility/fixed_depth_twist16_20261207/README.md), with a sharper elementary counting exponent. All inherited arithmetic inputs remain: the elliptic group and comparison inputs, modular and aggregate heights, Gaussian prime supplier, and BB-dependent native-pole converse. No extra mass-growth conjecture is used for the sparse and semilocal conclusions.

## 1. Input polynomial and literal quadratic compilation

Write X=x1, x37=X^2, Y=2401+2268945*2^20 X^2, r=Y(Y-1)(32Y+343). The old scalar row is F6=2731722 r; the original comparison tag is gamma6=1+F6*(1+2X(X-1))/159859578816. Introduce precisely two coordinates, inputF6=F6 and inputTwist=J_X, and replace the old scalar F everywhere (except its renamed defining row) by

    J_X = (420X)^4+9(420X)^2+1,
    F = F6 J_X,
    gamma = 1+F*(1+2X(X-1))/159859578816.

The rows defining J_X and F are quadratic because X^2 is already stored. F is positive of degree 10; gamma has degree 12. The old inverse J=1/F remains (do not confuse it with J_X). The old inputerror rows recover gamma as displayed.

For integer X, J_X is a square unit at 2,3,5,7 and is 1 mod 4. Thus the original squareclasses of F6 at those primes, integrality of gamma and the canonical multiple-of-four label condition are preserved. At 193 and 337 the polynomial t^4+9t^2+1 has no roots modulo p, checked exhaustively. For arbitrary rational X at a prime dividing 420, the valuation of J_X is zero if 420X is integral (the same no-root check at 2,3,5,7), and 4 v_p(420X)<0 otherwise. Outside these primes it is 4v_p(X)<0 at every pole. Hence whenever v_p(X)<0, v_p(J_X)<=0. The parent's prime-by-prime integrality reflection for gamma6 transfers to gamma, since gamma-1=J_X(gamma6-1). The old odd valuation of F at 193 holds even on nonintegral X (J_X has even valuation there).

The polynomials r and J_X are coprime: their reductions modulo 101 have Euclidean remainder degrees 6,4,2,0. Enlarge the fixed exterior exceptions by primes of their resultant and fixed leading coefficients, keeping the anchor 193 separately. Outside this set, odd numerator valuations of J_X or r occur at disjoint supports, exactly with their original depths in F. At input poles outside the fixed exceptions F has negative even valuation. In particular every prime of the old scalar radical outside the enlarged exceptions is still consumed; the old radical is at most a fixed multiple of the new radical M. Since the old degree-six scalar has positive degree, its height bound also gives a bound for h(X) (by the rational-map height comparison). Thus the inherited modular height estimate implies

    h(F)+h(gamma) << 1+M log(2M)

with a constant independent of the anchor exponent N. The enlargement of exceptions only changes constants. The special input 0 is an integer; use the same parent integer lift.

## 2. Sparse exceptions at fixed width

Retain the scalar rows in the pinned quotient circuit with a power-chain length a and k=2^(a-1). Delete the ten separate growth-pole coordinates and their eight rows for the sparse version. The two added input coordinates give width 88+a. Every other row is retained. The successful-slot parity argument at an odd scalar place of depth mu yields v_p(j)-v_p(h), v_p(c)-v_p(j) >= v_p(C_anchor)+k|mu|+1, with C_anchor=193^N. In particular the 193 anchor and exterior divisibility by M^(k+1) survive. The old ordinary comparison and mixed aggregate give for I=|num(gamma-n)|>0

    B^2 << 1+I^(7/6)+M log(2M),   I <= 2 B exp(h(gamma)).

Here B includes the absolute indices used by the retained mixed base, and the constants are independent of N. The scalar term is absorbed by the anchor for sufficiently large fixed even N. Since gamma reflects integrality, every accepted noninteger has I>0. Therefore

    log B <= (7/5)h(gamma)+O(1) <= (84/5)h(X)+O(1).

At a prime of positive odd depth in J_X outside the fixed exceptions the scalar charge into j is at least k times that depth. Let d be the positive squarefree representative of J_X in Q*/Q*^2. The denominator of the monic quartic evaluated at z=420X in lowest terms is the fourth power of the reduced denominator of z; thus d is also its numerator's squarefree part. The preceding local inequalities give

    d <= C0 H^eta,  eta=84/(5k),  H=max(|a0|,b0).

Only the squarefree representative is used, so reduction/cancellation at the finitely many fixed primes costs a constant.

For counting, put z=420X, U=z^2 and consider the fixed elliptic curve E*: V^2=U(U^2+9U+1). The point (U,z sqrt(J_X)) is defined over Q(sqrt(d)); equivalently (dU,d sqrt(d) V) is on E_d: y^2=x(x^2+9d x+d^2) over Q. Its canonical height on the fixed E* is <=log H+O(1). Uniform separation and bounded torsion follow from Northcott on E* in degree <=2: any nonzero height of such a point is bounded below by a positive constant, and differences remain in the same quadratic field. The lattice of E_d(Q) has rank <=2 omega(d)+8, by two-isogeny descent (Silverman, Arithmetic of Elliptic Curves, X.4.9). Indeed the dual curve has coefficients -18d,77d^2 and both squareclass images are supported on -1 and primes dividing 2*7*11*d. At good primes the valuation of x in either curve is even whenever it is nonzero, directly from the equation. The isogeny exact sequence bounds the rank by the sum of the two squareclass dimensions.

A packing argument in the canonical-height norm bounds the number of inputs for a fixed d by C1(1+C2 sqrt(log H))^(2 omega(d)+8). This is uniform in d since the norm and separation are on E*. Each abscissa has at most two rational X preimages. For d<=C0 H^eta, omega(d)!<=d and Stirling's elementary estimate imply uniformly omega(d)<=(eta+o(1))log H/loglog H. Thus for every fixed eta>0 and epsilon>0 the total number of accepted nonintegers of naive height at most H is

    O_{eta,epsilon}(H^(2 eta+epsilon)).

In particular a=19 (width 107, k=262144) has 2eta=21/163840 and gives O(H^(1/7500)) false inputs. At a=6 (width 94) the exponent 2eta=21/20, and at a=7 it is 21/40. These are counts of distinct inputs, not witnesses. They do not prove the exceptional set finite. No claim is made that this particular fixed polynomial works for arbitrarily small epsilon beyond its stated exponent.

For integer completeness keep the mixed parent's preparation order, first fixing X and all new scalar primes, then the cyclic points, then the ordinary slope supplier. The original integrality and local-squareclass hypotheses of the scalar preparation were checked above. For every integer F is positive integral, and at each new odd prime of F the same local prescription applies, including primes removed from the height radical. The fixed primes 2,3,5,7 still have the original squareclasses. The reference and growth-index progressions can be chosen arbitrarily deep to meet the larger fixed powers, and the scalar and real preparations use the same open conditions. The shift F(T+17)=-6(A+F+1/F)^2 has the same parity and real separation properties. No separate growth native witness is required for the sparse version. This is a relative completeness proof using precisely the parent's arithmetic realization, not a proof of that realization.

## 3. Exact semilocal detector with 12 more coordinates

For any prescribed finite S containing 2 choose a positive odd integer kappa congruent to 7 mod 8 and with valuation one at every odd p in S (CRT). Define

    Q=1+2X^2, C0=Q+X(X-1)(X-2)(X-3),
    R=16 kappa Q C0,   R K=M0^2,   T0(1-K)=1.

C0 and R are two stored coordinates; C0 is a quadratic expression in X and X^2, and Q is affine in X^2. The third through fifth new coordinates are M0,K,T0. C0 is monic integral and positive on every integer, since the four-consecutive-integer product is nonnegative. A rational zero would be integral. Thus R is never zero on Q. The last row forbids K=1 and gives T0 nonzero. Add the seven projective pole coordinates with rows

    R P0=p0^2, R Z0=q0^2, X0=1-P0 Z0,
    U0 V0=T0^2-R,
    (X0+P0-Z0)U0=(X0-P0+Z0)V0.

This is the parent's projective pole with argument b=R/T0^2=R(1-K)^2 (the fixed factor 7 has been absorbed into kappa). All nine new rows are quadratic. Their local soundness includes all zero projective-coordinate branches: at any odd valuation of R, P0 and Z0 have odd or infinite valuation, so 1+P0 and 1-P0 have equal finite valuations and likewise for Z0. The ratio row factors, and forces equal valuations of nonzero U0,V0 if 2v(T0)>v(R), contradicting the odd valuation of their product. Therefore b cannot have negative odd valuation.

If p in S is odd and v_p(X)=-l<0, then v_p(R)=1-6l is negative odd. At 2 it is 5-6l, also negative odd for all l>=1. Since R K=M0^2, K has odd valuation if M0!=0, and otherwise is zero. In either case v(1-K)<=0. Hence v(b)=v(R)+2v(1-K)<0 is odd, impossible. This proves exact S-integrality on all rational zeros, with no asymptotic or height restriction.

For integer X, R is a fixed positive integer. Its dyadic depth is 4 and its unit is 7 mod 8, since QC0=Q^2 mod 8. Choose M0 rational sufficiently deep at 2 and at every prime of positive odd v(R), so K is small there. At the real place choose M0 in a small punctured neighborhood of sqrt(R). Weak approximation on Q (only one new rational free M0) gives these conditions simultaneously; R is nonsquare globally by its dyadic class, so K=1 is impossible. Then b=R(1-K)^2 lies in (0,1), has square reduced denominator, and class 7 with depth 4 at 2. By the same BB native converse and projective lift, all nine rows are realized. The separate pole is independent of the mixed comparison witnesses and needs no change of their preparation. The sparse soundness/count from section 2 is unchanged.

At a=6 the total is 106, at a=7 it is 107. In the 107 case we therefore obtain exact S-integrality, every integer admitted, and O(H^(21/40+epsilon)) nonintegers for any fixed epsilon>0. This is not exactness outside S. The fixture kappa=1055 is for S={2,5,211}; any specified S is allowed with an appropriate fixed kappa. The two alternatives (very sparse 107 and exact-semilocal 107) are incomparable.

## 4. Joint source-growth version

Alternatively keep the parent's 10-coordinate native contact pole with a=9, and add the two input registers; total width 107. All four source odd-contact charges survive, since the parent only requires D=F+1/F nonzero and positive at real integer preparation. The conditional threshold is eta_source>1/257 (separate from the input counting exponent). The new direct input-pole valuation of D outside the fixed exceptions is -10l, so the input charge on actually detected source contacts is at least 5k l rather than 3k l. The conditional mass route is therefore available simultaneously with the sparse count. Neither global source mass nor universal input support is proved.

## 5. Reproduction and limits

Run node build.mjs 20 1055 --write and python3 -B check.py. The builder is derived from the pinned quotient source, authenticates the parent Git blob, verifies the coordinate ledger and computes the exact full polynomial twice. N=20 is a coefficient fixture, not a certified sufficient exponent. All five expansions have degree four and primitive content one (coefficient of X^4 is one), with full coordinate support. See census.json for monomial and coefficient counts. The finite checker checks the input polynomial identity, congruences, coprimality certificate and all-depth parity on finite profiles. The symbolic proofs, not those bounded tests, supply the stated conclusions. These partial constructions do not change the unconditional literal-definition record.

Lead-session local replay: 2,048 input-pole profiles, 8,500 semilocal valuation profiles, 301 integral values and 401 semilocal dyadic integral values passed, together with the no-root and resultant checks. The five exact coefficient expansions agreed independently. Full checkout verification is not claimed.
