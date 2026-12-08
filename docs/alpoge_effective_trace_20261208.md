# Effective elliptic trace and signed-slope heights from the Alpöge bundle

Assume the supplied EffectiveMordell.Plane and PlaneGenus statements in their standard mathematical interpretation (archive statements_only.tar.gz, SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796). This is within the owner's "conditional on Alpöge's" regime, not a claim that the Lean theorem bodies have been proved. Work over the fixed K=Q(sqrt(2)), d=3-sqrt(2), d'=3+sqrt(2), D=d², D'=d'². The following eliminates the ineffective family-height constants used in the ordinary-abc routes, without changing their point charts or variable counts.

## 1. Effective abscissa trace bound, all finite points

For A=(x,y) on E:y²=x³-Dx over K, let t=x+bar(x) in Q. Set P(U)=U³-DU, Q_t(U)=(t-U)³-D'(t-U). Then the actual pair (x,y+bar(y)) satisfies the plane equation

    F_t(U,V)=V⁴-2(P+Q_t)V²+(P-Q_t)²=0.

This equation is geometrically irreducible of genus at least two for every rational t, including exceptional trace values. Over algebraically closed constants, P and Q_t have simple cubic roots. Their finite root sets cannot coincide: equality forces equality of the sums of roots, hence t=0, then d=±d', which is false. Thus their squareclasses in the rational function field in U are independent (each nontrivial, product nonsquare). The compositum of the two quadratic extensions has degree four. The element sqrt(P)+sqrt(Q_t) has four distinct conjugates as functions, hence minimal polynomial F_t, monic in V and irreducible. The branch sets of the two double covers of P¹ each contain four points, including infinity; their union has at least five points. At each union point the inertia group in the biquadratic cover has order two, even at shared branch points: over algebraically closed constants in characteristic zero the completed local field has only one nontrivial squareclass. Riemann–Hurwitz gives 2g-2=-8+2r, hence g=r-3≥2. The actual point V=0, if any, is allowed by the plane height conjecture; no division by V at that point is made.

F_t has total degree at most six, and its individual coefficients, viewed as fixed K-polynomials in t, have degree at most six. For an explicit integer C_f, compute the coefficient polynomials, pad to degree six, and bound the height of each coefficient vector by the sum of the heights of its entries plus log(7); take any integer upper bound for the maximum. All these coefficients lie in a fixed quadratic field and the upper bounds can be certified by algebraic arithmetic. Then h(coeff F_t)≤6h(t)+C_f. The supplied Plane statement with field degree 2, plane degree 6 and discriminant 8 gives

    h(x) ≤ 180^(4*10^9) (1+6h(t)+C_f+log 8) + 180^(8*10^16).

The PlaneGenus statement supplies the bridge from the smooth normalization's genus just computed to HasLargeHeight. Thus we can take an explicit integer M_f so that h(x)≤M_f(1+h(t)). No rank-one assumption is needed for this geometric application.

## 2. Effective signed-slope bound, all nonzero abscissas

For A with nonzero abscissa write S=y/x, T=(S-bar(S))/sqrt(2). The chart D f²+S² f=1 gives b=2Df+S² and b²=S⁴+4D. For the conjugate, bar(b)²=(S-sqrt(2)T)⁴+4D'. Set P(U)=U⁴+4D, Q_T(U)=(U-sqrt(2)T)⁴+4D'. Again use

    V⁴-2(P+Q_T)V²+(P-Q_T)²=0,

now at (U,V)=(S,b+bar(b)). The quartics have distinct simple-root sets: equality would force T=0 by the cubic coefficient, and then D=D', false. Both have four finite branch points, neither branches at infinity. The same biquadratic argument gives geometrically irreducible degree-at-most-eight plane curve of genus at least two for every rational T. The coefficient heights are bounded by 8h(T)+C_s, with computable C_s by the same coefficient-vector rule. Plane gives

    h(S) ≤ 240^(4*10^9) (1+8h(T)+C_s+log 8) + 240^(8*10^16).

Since x satisfies x²-S²x-D=0, the elementary root-height bound gives h(x)≤2h(S)+C_D with an effective fixed C_D. For example, at each place use the monic equation to bound max(1,|x|_v) by the maximum of coefficient magnitudes, with a factor 2 at archimedean places; sum and normalize. This covers S=0. Hence h(x)≤M_s(1+h(T)) for explicit integer M_s.

## 3. From coordinate heights to effective index bounds

Retain the actual rank-one description A=[m]R0+T0 with 2-torsion T0 and non-torsion R0 as in the receiving constructions. The standard height comparison on the fixed elliptic curve can be made effective directly: the degree-four duplication map is (x²+D)²/[4x(x²-D)], a rational map with no common homogeneous roots. Bound the height difference |h(x(2A))-4h(x(A))|≤C_dup by the coefficient norms and homogeneous resultant/Bezout identities, place by place. Include O via the projective x-map. Telescoping gives |2 hat h(A)-h(x(A))|≤C_dup/3. To obtain a rational positive lower bound for hat h(R0), compute successive doublings until a certified lower bound for h(x(2^k R0)) exceeds C_dup/3+1. Termination follows from the retained non-torsion premise and canonical height positivity. Then hat h(R0)>1/(2*4^k), and m²≤4^k(h(x(A))+C_dup/3). This is a finite terminating algorithm on fixed curve data; no ineffective family theorem is used. Combining with either of sections 1–2 yields integer constants M such that m²≤M(1+h(t)) or m²≤M(1+h(T)).

## 4. Effective split-form abc and parameter selection

For a fixed monic integral polynomial G(t) with n distinct rational integer roots, n=6 or 8 in our applications, one can make the contact radical bound effective from the actual AbcInequalityRationals statement in the bundle. Here is a completely constructive Belyi proof, avoiding an unspecified constant in the standard binary-form consequence.

Take the distinct roots, apply a rational affine map of their interval onto [0,1], and repeatedly choose an interior value r=a/(a+b) in lowest terms, a,b positive integers. Compose with the polynomial C v^a(1-v)^b, C chosen to make its value at r equal to one. It has finite critical values in {0,1}, maps [0,1] to itself, merges 0 and 1 and sends r to 1. Every step decreases the cardinality of the image set; every previous critical value remains in {0,1}. Thus a terminating construction yields a rational Belyi polynomial phi=P/q, integer P and positive q, of degree d, taking all the fixed roots to {0,1}. Its total distinct preimages of 0,1,infinity are d+2 by Riemann–Hurwitz, including infinity.

For t=a/b reduced, b>0, N=product(a-r b), use homogeneous P_h(a,b) and q b^d. The gcd of these two divides q times |p_d|^d, where p_d is the leading coefficient of P: for p|b compare v_p(b) to v_p(p_d); if the former is larger, the leading term uniquely minimizes v_p(P_h), otherwise bound v_p(q b^d) directly. Take L=2(1+sum |p_i|); if |a|≥Lb the leading term dominates by a factor at least 1/2, otherwise q b^d≥max(|a|,b)^d/L^d. Hence h(phi(t))≥d h(t)-log(L^d q |p_d|^d).

Factor P and P-q over Q into primitive integral factors and contents. Remove the n linear factors corresponding to the chosen roots. Let U_h be the product of the remaining distinct factors homogenized, of total degree d+1-n, and let C_1 be an integer upper bound for the sum of logarithms of the absolute contents of P,P-q,q and the coefficient one-norm of U_h. For phi(t) not 0 or 1, the radical of the primitive abc triple for phi(t) is at most exp(C_1) rad(bN) exp((d+1-n)h(t)). The explicit abc exponent 1+1/(j+1) with j chosen so d/(j+1)<eps (for eps=1/100 or 1/1000) therefore gives

    log rad(N) ≥ (n-1-eps)h(t)-log rad(b)-C_0,

where one may take C_0=C_1+L^d q |p_d|^d+tower(3,12j+90)+n(1+sum |p_i|+q). The last summand covers the finitely many rational preimages of 0 or 1 that are not roots of G, by the rational root theorem. The formula is intentionally coarse, but all integer operations are specified. The contact height bound is valid for N≠0; the fixed excluded prime set costs at most the sum of its primes.

This proves that the binary-form constants in the 49/47 ordinary-abc constructions can be made effective from the bundle. The full numerical anchor is supplied by the separate parameter-selection note. For the Vojta-improved 48/46 and degree-96513 constructions, the Vojta exceptional-set constants are not yet effectivized: this height argument alone does not certify their B. No reduction of an ordinary pole parameter or proof of the nine-variable realization follows from these bounds.
