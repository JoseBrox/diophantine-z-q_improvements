# Fourth-power anchor, eight contacts, and an effective Alpöge specialization

## 1. Eleven variables, degree at most 125185 under ordinary abc

Retain every arithmetic premise, point chart, comparison function, pole and selector of the [signed linear-slope family](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/papers/conditional_few_variables/six_test_sum_20261125/linear_slope_anchor_20261208.md). Replace only the scalar height anchor and contact map. With the ordinary slope S_A=s0+rho*s1 of the difference point A and T=2*s1, put

    M=B+X^4+T^4, a=M+16, x=a-z, y=a+z,
    G8(t)=product_(r=1,4,7,8)(t^2-r^2),
    A_c=G8(x), H_c=G8(y),
    P_c=H_c*(H_c-A_c)+3*A_c, Q_c=A_c*H_c, c=P_c/Q_c.

Here B>0 is a fixed multiple of eight. Guard P_c Q_c!=0 as in the previous determinant. Both slots of the anchor are nonnegative, so h(X^4+T^4)<=h(M). With kappa=1001/1000 the positive-power lemma of v58 yields

    h(X),h(T) <= gamma H+C_h, gamma=1001/997, H=h(M),

including a zero summand by the elementary power identity. The parent's signed linear-slope height gives m^2<<1+h(T), for the integer index m of A.

For rational x,y outside the contact roots write h_x=h(x), d_x=log rad(den x), and similarly for y. Use epsilon=1/100 in the ordinary-abc binary-form estimate for the eight roots and infinity. It gives the same simple and multiple masses as the [52-variable contact proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/denominator_radical52_20261125/README.md): at least (6-2epsilon)h_x-2d_x-O(1) simple mass and at most (1+epsilon)h_x+d_x+O(1) multiple mass, and likewise at y. All constants independent of B.

At a simple x-root, let k=v(H_c). If k<=0, k is even and k-1 is the unique negative odd minimum of the valuations of H_c/A_c, -1, 3/H_c. If k>=1, the unique negative minimum is -k; only multiple y-contacts can be lost. At a simple y-root, if v(A_c)<=1 the term 3/H_c has unique minimum -1; otherwise charge the loss to multiple x-contacts. Exclude the fixed root/difference/coefficient primes, including 3. Averaging the two simple-minus-multiple bounds gives

    R >= (5/2-3epsilon/2)(h_x+h_y) - (3/2)(d_x+d_y)-O(1),

where R is the log of the positive odd radical of u=1/c outside the fixed exceptions. The elementary denominator cancellation inequality is

    d_x+d_y <= d_M+h_x+h_y-H+O(1), h_x+h_y>=H-O(1).

For completeness, at each prime with denominator depths i,j,k for x,y,x+y respectively one has 1_{i>0}+1_{j>0} <=1_{k>0}+i+j-k. The archimedean triangle inequality gives log(den(x)den(y)/den(x+y))<=h_x+h_y-h(x+y)+log2. Since x+y=2(M+16), the claimed form follows. As d_M<=H, the result is

    R >= (1-3epsilon/2) H - C_R.

Thus there is a consumed prime independently of the pole whenever B is sufficiently large. The unchanged paired formal comparison and guard-outside-norm gate give X=m mod p^2 at every consumed prime, including local integrality, not just at unit input primes. To check the nonunit case, once both pairs are formal the physical ratio differs from X by valuation at least two (the slope error has positive valuation and the numerator slope has negative valuation). Multiplication by the respective integer reference indices and replacement of the physical parameter by its logarithm preserve absolute precision two: the relative error of the log ratio has order at least four times the minimum of the two formal depths, and the exact multiplied ratio is an integral index. Subtract the two multiplied comparisons; reference indices differ by one. Therefore for X!=m,

    R <= (h(X)+log(1+|m|))/2.

The absorption coefficient 1-3epsilon/2-gamma/2 = 96309/199400 is positive. As m^2<<1+H, H is bounded independently of B on false tuples. Contradict H>=log B for sufficiently large fixed B. The exterior X factor covers zero.

### Ordered realization

For fixed nonzero integer X=m use the exact same A=[m]R0, canonical reference/point preparation and the prime-pattern theorem with the 16 distinct positions +/- (a+r), r=+/-1,+/-4,+/-7,+/-8, instead of 12. All positions, their differences and finite avoidance are fixed before the prime selection. At each selected prime exactly one contact polynomial vanishes simply; c has valuation -1. The unchanged selected-slot comparison and pole preparation therefore apply. Away from the finite preparation set and selected primes, integral slope makes A_c,H_c units and c integral. At nonintegral slope, c is asymptotic to 16a/z, with leading coefficient a unit outside the temporary finite set (include its numerator and denominator primes). The canonical slope has square reduced denominator, so these valuations of c are positive even. At fixed places and positive real slope infinity, c tends to zero and the old normalizer tends to one. The dyadic class of 16a/z is a square: for odd m, T has depth 2 by the parent dyadic lemma, so a=1 mod8; for even nonzero m, T has negative valuation, and a/T^4 belongs to 1+8 Z_2. The canonical z is a dyadic square. Thus the pole still lies in (0,1), has square reduced denominator and dyadic class seven with sufficiently large positive even depth. Foreign odd positive c primes are handled by the unchanged residue-one product argument. The same BB theorem supplies both pole parameters and the terminal root, after the reference and contact choices.

### Degree ledger

The center a has degree four. H_c,A_c have weight <=32 and H_c-A_c <=29 (the difference is odd in z, and every highest-degree term contains z). Hence w(P_c)<=61, w(Q_c)<=64. Use literally the old four paired-test numerator/denominator weight pairs (8,2),(10,6),(2,0),(6,4) and exponents 1,1,2,2. The four cleared factors have weights 69,71,65,73, giving N,L<=278. Then J0,T0<=556, J'<=629, K0<=693; the terminal radicand has weight <=2*693+2*(2*64+4)=1650. Its square root has weight 825 and the positive matrix envelope degree 826. With unchanged point envelopes of total degree 18, guard degree 8+61+64=133 and rank 128, the old determinant prescription gives

    degree <= 1+128*(1+133+18+826)=125185.

The count stays 11 including X, six ordinary slopes, z, two BB parameters and one selector. This is a degree ceiling for a complete coefficient prescription, not an expansion.

## 2. A computable defining shift under Alpöge's supplied package

The previous proof used two ineffective constants, the contact binary-form abc constant and the signed slope-height bound. Both can be replaced by computable data without changing *any* equations, variables, or degree. The two precise extra inputs are the supplied AbcInequalityRationals.Statement and EffectiveMordellSharp.Arithmetic.IntegralPoints.AllDegrees.Mordell (with the PlaneGenus bridge of EffectiveMordell.Statement if needed). These are assumed, not kernel-certified. The inherited group, comparison, prime supplier and pole realization premises are still required; their finite fixed soundness exclusions are retained as fixed effective data.

### Effective binary-form constant

Here is a constructive algorithm for the eight-root form, avoiding an unspecified Belyi constant. Affinely normalize the eight rational roots into [0,1] with extrema 0,1. Whenever the current finite rational image set contains r=a/(a+b) in (0,1) (a,b positive coprime integers), compose with the polynomial t^a(1-t)^b/[r^a(1-r)^b]. It maps the interval to itself, the two extrema to 0 and r to 1; the finite image set loses at least one element. All critical values of each new polynomial are 0 and 1, and all earlier critical values belong to the current marked set. Thus the final rational polynomial f has degree d, maps all eight roots and infinity to 0,1,infinity, and has no other branch values. Write f=F/q with F integral and q positive integral. There are exactly d+1 distinct finite roots of F(F-q), since the critical multiplicities over 0 and 1 total d-1. Remove the eight marked roots from the squarefree polynomial to form an integer residual polynomial L of degree d-7. Record the finite primes from fixed coefficient denominators and contents of the resulting factorization.

For reduced t=A/b, outside f(t)=0,1, use the supplied explicit abc constant K_n=tower(3,12*n+90) at n>=100d. The largest term of the coprime triple from f(t) dominates its naive height. Its radical is supported on b, the marked numerator N=product(A-r*b), the homogenization L_h(A,b), and the fixed primes. The residual log size is <=(d-7)h(t)+log(1+sum|coeff L|). Moreover h(f(t))>=d h(t)-C_f with computable C_f: if ell is the leading coefficient of F, the gcd of F_h(A,b),q*b^d divides q*|ell|^d (compare v_p(b) to v_p(ell)); if |t|>L0=2+2sum|coeff F|, the leading term dominates by a factor at least 1/2, and otherwise b>=exp(h(t))/L0. Thus one may take C_f=log(2*q*|ell|^d*L0^d). Applying abc and subtracting the residual and fixed supports gives

    log rad(b*N) >= (7-epsilon)h(t)-C_0

with an explicit computable C_0, since d/(1+1/(n+1)) >= d-epsilon. For f(t)=0 or 1 not among the marked roots, use the rational root theorem on F and F-q to bound h(t) explicitly and enlarge C_0. This covers all nonzero contact-polynomial arguments. No effectiveness of the general binary-form theorem is assumed.

For clarity an explicit bookkeeping option is C_1=sum_r log(1+|r|), E the fixed excluded primes. The simple/multiple estimates above then give C_2=3C_0+2C_1+sum_(p in E) log p for the averaged bound. The denominator inequality with x+y=2(M+16)>0 costs at most 2log2 and the lower bound h_x+h_y>=H-2log2. One may take C_R=C_2+5log2. Any larger rational bound also works.

### Effective signed slope-height bound, same linear T

Let D=11-6rho, D'=11+6rho and T rational. The point slope s=S_A and its conjugate s'=s-rho*T satisfy

    b^2=f(s)=s^4+4D,  b'^2=g(s)=(s-rho*T)^4+4D'.

The roots b,b' are in K, by the curve identity (choose b=2*x(A)-s^2 and similarly). The monic quartics f,g are squarefree and distinct for every T (if equal their cubic coefficients give T=0 and then D=D', impossible). Over algebraically closed constants their classes in the rational function field are independent: each has a simple zero and they have unequal supports, so neither nor their product is a square. The fiber product is a degree-four connected cover of the s-line, with exactly 8-k branch positions, k the number of common roots (0<=k<=3). At each branch position the inertia has order 2, including shared roots, and at infinity there is no ramification (both degrees even). Riemann-Hurwitz gives genus 5-k>=2. Its primitive plane generator beta=b+b' satisfies

    (beta^2-f(s)-g(s))^2-4 f(s) g(s)=0.

This polynomial is monic of degree four in beta and is geometrically irreducible: beta distinguishes the four generic pairs of signs, since f!=g and neither square root is zero generically. Alternatively b-b'=(f-g)/beta, recovering both. Its total degree is at most 8. This verifies the actual genus and irreducibility hypotheses of the supplied plane-height conjecture uniformly, including every rational T and every affine point beta=0.

The coefficients of this plane equation are fixed polynomials in T of degree at most eight over K. The usual polynomial evaluation bound, computed from their coefficients, gives individual absolute log heights <=8h(T)+C_3 with explicit fixed C_3. Applying the supplied AllDegrees.Mordell at degree 8 over K=Q(sqrt2) gives

    h(s)<=8^(2^420)*(8h(T)+C_3+fieldTerm(K)).

The field term is explicit, and the alternative EffectiveMordell.Plane gives a larger explicit bound. Since x(A)^2-s^2*x(A)-D=0, the elementary monic root bound gives h(x(A))<=2h(s)+h(D)+log3 (or a larger explicit constant). The canonical-height comparison can be made effective by the fixed degree-four duplication map (x^2+D)^2/[4x(x^2-D)]; resultant Bezout identities for its homogeneous forms give a computable bound |h(x(2Q))-4h(x(Q))|<=C_dup, for the projective x map including O. Telescoping gives |2 hhat(Q)-h(x(Q))|<=C_dup/3. To obtain an effective positive lower bound for hhat(R0), compute successive doubled x coordinates until h(x([2^j]R0))>C_dup/3+1; the search terminates since R0 is non-torsion. Divide the resulting positive lower bound by 2*4^j. Thus the exact group description gives m^2<=C_m(1+h(T)) with computable C_m. This replaces the ineffective graph-height input of the previous degree bound, without changing T or the polynomial.

### Explicit shift algorithm

The positive fourth-power height bound of v58 uses the supplied K_999 and has its displayed explicit additive constant C_h (increase to cover zero summands). Take rational upper bounds for all constants in the preceding sections, using integer approximations to logarithms if desired. Set gamma=1001/997, delta=1-3epsilon/2-gamma/2>0. Pick a computable C_m' >= C_m(1+gamma+C_h) so that m^2<=C_m'(1+H). For a false input the inequalities imply

    delta H <= C_R+C_h/2 + log(1+|m|)/2
            <= C + log(1+H)/4,
    C=C_R+C_h/2+log(1+sqrt(C_m'))/2.

Use log(1+H)<=sqrt H and sqrt H/4<=delta H/2+1/(32delta), yielding H<=2(C+1/(32delta))/delta. Choose an integer L exceeding this bound and C_R/(1-3epsilon/2), and take B=8*2^(2L+2). Its log exceeds both bounds; it is positive and divisible by 8. This is a finite coefficient algorithm relative to the explicit conjectures and retained effective fixed-exclusion data, not a numerically evaluated integer or a claimed small coefficient. The degree and coordinate count are unchanged. No effective prime-search bound is needed for existence of integer witnesses once B is fixed.

## Scope

Ordinary abc alone gives the ineffective 11-variable degree-125185 family. Under the indicated parts of Alpöge's package the same degree bound holds with an effective coefficient prescription. The supplied Lean statements are treated as mathematical assumptions; no proof of the statements or Lean kernel certification is asserted. The entire inherited arithmetic foundation has not been independently reverified. The result does not resolve the nine-variable realization or eliminate a pole parameter.
