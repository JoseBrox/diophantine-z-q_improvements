# Exact global denominator-parity coverage at 16 and 104–107 variables

2026-12-08. **Partial exactness, not a defining polynomial for Z.** This is a complementary alternative to all-depth fixed-place integrality, and replaces the older odd-denominator *height charge* by exact exclusion at every odd denominator depth, including the dyadic and normalization primes. It combines this exclusion with the translated-window or paired-scalar sparsity theorems, in the same polynomial. No abc, OM, WM or uniform mass assumption is added. Every inherited elliptic group, modular height, trace-height, prime-pattern, mixed-class and Bhargava–Burungale point-realization qualification remains in force. No numerical sufficient anchor is asserted.

Parents: [16-variable contact-window receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/cc4de7d8d7b6acf5d73e9ef3154256e3cd71ce07/papers/elliptic_divisibility/contact_window16_20261207), [paired scalar quartics](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/c6b98a4c8a5a6fff3c381c2537ec84f075a07fb0/computation/paired_scalar_twists_20261208), [twist-height-gap proof](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/4c9fe33c3490483b4d0acfad722ebc9e289f5bc2/papers/elliptic_divisibility/twist_height_gap_20261208). Carbon's mixed-carrier architecture and the previous lead/shared-reference constructions are retained. The [native lemma](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236) is used with its four actual converse hypotheses and its unconditional negative-odd-valuation implication.

## 1. Statement

Fix any finite set S of rational primes, possibly empty. Write K=product of the odd primes in S and e2=1 if 2 is in S, zero otherwise. For any rational x=a/b in lowest terms, b>0, put l_p=v_p(b).

There is a polynomial at 16 total variables (unrestricted degree) and there are quartic polynomials at each width 104,105,106,107, with the following simultaneous properties:

* Every integer has a lift.
* On every accepted rational, for **every** prime p with l_p>0,

      l_p mod 2 = 1_{p in S}.

  In particular, with S empty, **every reduced nonsquare denominator is excluded exactly**, with no exceptional primes, no height cutoff and no added assumptions for the local implication. With arbitrary S, the denominator squareclass is supported on S; if a prime of S divides the denominator then its depth is odd. This is a necessary condition, not a sufficient one for acceptance.
* For 16 variables fix any even m>=466 and positive integer D0. For sufficiently large permitted anchor, the accepted noninteger count up to naive height H is

      O(H^(14679/(4 m D0)) (1+log H)^s),

  with fixed s; thus it can be made O(H^delta) for any prescribed delta>0. The exterior odd-contact bounds and the earlier two-squarefree-translate rejection are preserved. The three-contact counting bound, previously restricted to bounded denominator squareclasses, now applies to **all** accepted nonintegers.
* For quartic width 98+a, a=6..9, put k=2^(a-1). The accepted noninteger count is

      O(H^(112/(15(k+1))) (1+log H)^s).

  At widths 104,105,106,107 these exponents are respectively 112/495, 112/975, 112/1935, 112/3855. The three-scalar-factor charge and the squarefree-scalar-numerator exclusion from the paired-scalar parent remain valid. The two added registers trade some sparsity for this new exact local property. They do not prove the joint source-growth endpoint.

The old even-degree normalizations give all-depth integrality at S but do not give this moving-prime parity restriction. The two alternatives are not asserted to be their conjunction. The S=empty version leaves square denominators; the general version leaves square denominators with primes outside S and other denominators of the specified parity profile. No global exactness follows.

## 2. Unrestricted: a monic odd-degree menu without leaked normalization primes

Retain the 14-coordinate diagonal receiver, original scalar tag k=3 and tau=1+G0^2, G0=product_{h=0}^{465}(x-h). Use the parent notation

    J=x^4+x^2+1, Q=1+2x^2,
    C=Q+x(x-1)(x-2)(x-3),
    F_m=product_{h=0}^{m-1}(x-h),  m even >=466.

Put P5=x(x^2-1)(x^2-4), the product of five consecutive integers. For each sigma=+/-1 and r in {1,3,5,7}, define

    A_{sigma,r}=sigma P5+r,
    R=2^(3-e2+i) K J(J+8) Q^(1-i) C tau F_m A_{sigma,r},
    i in {0,1}.

These sixteen menu choices are fixed constants, not variables. The new factor has leading coefficient sigma, is nonzero at every rational input (a rational root would be an integer, but P5 is a multiple of 8 on integers and r is odd). All other factors except F_m are nonzero on Q as in the pinned contact-window proof. Keep the integer-only exceptional branch F_m=0.

**Exact local implication.** For any noninteger with v_p(x)=-l<0, all monic factors are led by their highest term. The degree of R is d=951+m-2i, odd. At odd p the leading coefficient has valuation 1_{p in S}, independently of sigma,r,i, so

    mu=v_p(R)=1_{p in S}-d l.

At 2, v_2(Q)=1-2l even at l=1; the leading valuation of R is 4-e2 in either branch and

    mu=4-e2-d l.

All these valuations are strictly negative, and at 2 strictly less than -12. In both cases mu is odd precisely when l mod 2 differs from 1_{p in S}. The r menu now occurs in a lower coefficient of a polynomial, not as a multiplicative constant; this is why even the primes 3,5,7 are covered without exception.

Use exactly the two ordinary native coordinates E,U and finite roots p0,q0 in the pinned direct-native receiver. On its nonzero cyclic charts put

    t=4D0+15, u=1/g_j, w=g_j/g_c,
    L1=1-R^(-t)u^2, L2=1-R^(-t)w^2, L3=1-R(w/u)^2,
    B*=2^12 R (L1 L2 L3)^2.

Guard all denominators and L1 L2 L3 nonzero. Require p0^2=(1-E^2)/B*, q0^2=(U^2-E^2(1-B*)^2/U^2)/B*, U!=0. At an odd mu the three nonconstant terms in the L_i all have odd valuation, so their valuations are the corresponding minima with zero, with no possible cancellation. Thus

    v_p(B*)=v_p(2^12)+mu+
      2[min(0,2v_p(u)-t mu)+min(0,2v_p(w)-t mu)
        +min(0,mu+2(v_p(w)-v_p(u)))].

At the forbidden pole depths this is negative and odd. The native lemma excludes it, even when a finite square-root witness is zero. Every main-branch rational character therefore satisfies the claimed profile at every denominator prime, and the explicit exceptional branch is integral.

**Integer projection.** At any integer outside F_m=0, F_m>0 (m even); J,J+8,Q,C,tau are positive odd integers. Since P5 is divisible by 8 on integers, choose sigma making sigma P5>=0, then choose i so 3-e2+i+v_2(F_m) is even. This exponent is at least two. The odd unit of the product other than A_{sigma,r} is fixed; exactly one r in the four-unit menu makes the odd unit of R equal to 7 mod 8. The new R is now a fixed positive integer of even dyadic depth and class 7. The actual ordered real/finite preparation of the pinned contact-window proof applies: first choose j deep at all positive odd-depth primes of R, at 2 and the old preparation places, with positive g_j large at the real place. Fix j. Choose c in a sufficiently divisible nonzero multiple progression of j, with g_c close to sqrt(R) g_j^2. The real target is in the image near the identity for sufficiently large g_j, and the permitted progression is dense in that circle. At this target L3=0, while L1,L2 approach 1 as g_j grows; take a punctured open neighborhood avoiding all guards, giving 0<B*<1. The finite preparation makes all three L_i units at the specified places; it is possible by formal multiplication after j is fixed. At all remaining places v_p(B*) is even, since R is integral and the odd-depth places have already been prepared. The reduced denominator is square, and at 2 B* has class 7 and depth at least 14. These are precisely the four converse hypotheses; the native lemma gives rational E,p0,U,V,q0 with U!=0, also in its square-complement case. Finish the parent's ordinary prime supplier and comparison witnesses only after these points are fixed. The native argument is unchanged by those subsequent choices. This proves the integer projection, including the explicit integer exceptions. No real inequality is added to the polynomial.

**Contacts and height.** Use the parent's fixed exterior exception set, enlarging it by the primes of K, the prime divisors of Res(A_{sigma,r},f) for f=J,J+8,Q,C,tau, and of A_{sigma,r}(h) for h=0,...,m-1, all eight choices of sigma,r. All forty new resultants are nonzero: reduction mod 101, with G0 reduced successively in the small quotient, certifies each gcd is 1. The old ten resultants have the same certificate. The evaluations are nonzero by the odd residue. All these exclusions are fixed before x,D0,L. On any of the original five types of exterior numerator support the input is p-integral, all other factors including the new A are units, and mu=v_p(R) is the corresponding positive depth. The optional Q factor is still a unit there. At an exterior positive odd mu the native valuation identity forces v_p(u),v_p(w)>(t/2-1/4)mu>2D0 mu. The two cyclic points are formal; the isometric formal logarithms cancel the common entry depth and give v_p(c)-v_p(j)=v_p(w)>2D0 mu. Multiplying the disjoint exterior prime powers gives the original contact-window inequality

    2D0 sum_h log O_E(a-hb) <= log Bmax
       <= (21/8) h(tau)+O(1) <= (21/8)*932 log H+O(1),

and likewise the original enlarged charge including J_a,(J+8)_a,C_a,num(tau). Here O_E retains full positive odd depths, and the right-hand bounds are the retained uniform comparison inequalities on false input. Indeed tau has reduced denominator b^932, so is nonintegral when b>1. The forced anchor 67^(2L+1) divides the reduced index and allows the same ineffective finite-height exclusion and absorption. The two-squarefree-translate and squarefree J_a/(J+8)_a exclusion arguments of the parent therefore still apply after fixing D0 sufficiently large for those domains.

Each position occurs three times among the cyclic windows of length three. One window has total charge at most 3/m times the full charge. The monic split cubic f(x)=product_{h in that window}(x-h) has squareclass represented by b times the product of its three translated numerators. By the exact local condition |sf(b)|<=2K, regardless of height. The window squareclass is therefore at most C H^(14679/(4mD0)); the fixed exceptional primes cost only a constant since squareclasses are squarefree. All roots of the cubic are distinct integers and hence no false input is a root. The fixed split-cubic twist-height packing lemma in the pinned height-gap package gives the claimed count, with a fixed logarithmic power. The window choice and the cubic twist are external counting tools, not extra coordinates.

**Literal coefficient prescription.** Replace only R in the pinned direct-native polynomial recipe by the displayed menu. Keep the parent finite algebra (rank <=2048), its original separator/selector and all guards. Clear every new rational expression by numerator-denominator pairs. In each of the four zero/nonzero root cases adjoin T_i^2=N_i D_i with physical root T_i/D_i in a nonzero branch, or require N_i=0 as a squared residual in a zero branch. Use the same normalized separator recurrence and existing selector determinant det(I-Y g M_Omega), where the guard g contains all inverted and selected nonzero numerators; at g=0 the determinant is one. With g!=0, separation and Galois invariance give a rational character from a rational determinant zero; conversely a character gives Y=1/(g chi(Omega)). The algebra rank is at most 8192 in each main branch. Sum the squared zero conditions and the squared determinant, take the product over root cases, sixteen menu choices and inherited menus, multiply by F_m, and clear fixed rational coefficient denominators. This fully specifies a finite polynomial family at 14+2 coordinates including the input. The sufficient anchor is ineffective. The coefficient recipe is not a degree-optimized numerical member.

## 3. Quartic: odd degree seven with two quadratic registers

Restore the paired-scalar parent (F,J,gamma and the chain of length a) exactly. Write X=x1, s=x37=X^2, A=2401, B=2268945*2^20, Y2=(A+B s)^2, and D_B=B^2. All s,Y2 are retained registers; no Y register is added. Let r be the unique element of {1,3,5,7} with Kr=7 mod 8. Define

    P4=(s-1)(s-4)=X^4-5s+4,
    Z^2=s(s-9)^2,
    R=scale*(Z P4+r0),
    scale=4K, r0=r       if e2=0,
    scale=8K, r0=2r      if e2=1.

These use precisely two ordinary registers Z and R (named semi_C and semi_R in the compiler). The signed cubic Z is algebraic but is an ordinary quartic register, not a quantified sign or a finite union. Since X is rational, the first relation gives exactly Z=+/-X(X^2-9), including the zero cases. In the retained registers P4 is affine. Even the square of Z can be written quadratically by using X^4=(Y2-A^2-2ABs)/D_B. The two literal residuals are

    D_B Z^2 - s Y2 + (A^2-81D_B)s + (2AB+18D_B)s^2,
    D_B R - scale Z Y2 + scale(2AB+5D_B) Z s
       + scale(A^2-4D_B) Z - scale D_B r0.

No sign menu bit, cubic residual or extra power register is hidden. The use of a signed cubic square rather than a signed linear coordinate plus a separately stored degree-six factor is what fits both dyadic parity profiles with two registers.

The rest of the seven projective pole residuals use the ten original native coordinates M0,K0,T,P0,Z0,p0,q0,X0,U0,V0:

    R K0=M0^2,          T(1-K0)=1,
    R P0=p0^2,          R Z0=q0^2,
    X0=1-P0 Z0,        U0 V0=T^2-R,
    (X0+P0-Z0)U0=(X0-P0+Z0)V0.

These are literally the original seven residuals with stored R; there is no division by a projective ordinate. Total width 98+a, 81+a quadratic residuals, for a=6..9. It is the paired-scalar semilocal width plus two registers, not the more sparse version with the same width.

**No R=0 fibers.** At an integer, ZP4 is one of the two signs of P7=X(X^2-1)(X^2-4)(X^2-9), a product of seven consecutive integers, hence divisible by 16. Neither r nor 2r can cancel it. At a noninteger pole, the exact valuation of ZP4 is -7l because s has valuation -2l, both s-1,s-4 have that same valuation and v_p(Z)=-3l. It dominates the integral r0, so R!=0 on all rational zeros of the two new rows.

**Soundness on both signs and zero boundaries.** At a denominator prime

    v_p(R)=1_{p in S}-7l      (p odd),
    v_2(R)=2+e2-7l           (p=2).

These are negative, odd precisely at the forbidden parity profiles. At any such odd mu, if K0!=0 then its valuation is odd by RK0=M0^2; if K0=0 the following inequality is also immediate. Consequently v_p(1-K0)<=0, and the T row forces T!=0 and v_p(R/T^2)<=mu, still negative odd. In particular v_p(T^2-R)=mu is finite odd and U0,V0 are nonzero. If P0 or Z0 is nonzero, its valuation is odd; thus 1+P0,1-P0 and 1+Z0,1-Z0 have equal respective finite valuations, also for zero P0 or Z0. The last row is

    (1+P0)(1-Z0)U0=(1-P0)(1+Z0)V0.

It forces equal valuations of U0,V0, contradicting their odd product valuation. This proves the exact profile, without relying on necessity of a nonzero-native witness or a local converse. It also covers p=2, all shallow depths and either Z sign.

**Completeness and actual rational preparation.** At an integer choose the sign of Z so ZP4=|P7|. (If P7=0 either available sign works.) R is then a positive integer in dyadic class 7. Since 16 divides P7, it has depth 2 when e2=0 and depth 4 when e2=1; no unit menu depending on X is needed. Write P as the product of p^(floor(v_p(R)/2)+1) over odd primes with odd positive valuation of R. If e2=0 set L0=4P, m0=2P; if e2=1 set L0=8P,m0=0. Take d0=4L0+1 and m the largest integer <=sqrt(R)d0 with m congruent m0 mod L0. This m is positive (R>=4 and d0>4L0), and M0=m/d0 has the desired depths at all the indicated primes. R is nonsquare by its class 7, so the approximation is strict. Put K0=M0^2/R and T=1/(1-K0), b0=R/T^2. Then

    0<b0=(R-M0^2)^2/R < 4 L0^2/d0^2 < 1.

At each prepared odd prime, v_p(K0)>0 and b0 is integral. At other odd primes b0 has even valuation. When e2=0, v2(M0)=1, so K0 is a unit of class 7, v2(1-K0)=1 and v2(b0)=4. When e2=1, v2(M0)>=3, so v2(K0)>=2, 1-K0 is a unit, v2(b0)=4. In both cases b0 has class 7 and square reduced denominator. The four hypotheses of the native converse hold at the actual rational argument, without an unproved approximation assumption.

Take its native solution e^2+b0 p^2=1, uv=e(1-b0), u^2-v^2=b0 q^2. Since b0 is nonsquare, e!=0, and uv!=0 because b0<1. By sign symmetries take e,u,v positive. Use the pinned projective lift

    P0=(1-e)/(1+e), Z0=(u-v)/(u+v),
    p0=R p/(T(1+e)), q0=R q/(T(u+v)),
    U0=T u, V0=T v/e, X0=1-P0 Z0.

All denominators are nonzero; substitution gives the seven quadratic rows (including p=q=0 if supplied). The independent gate uses only X and these new/native coordinates. The original integer lift with restored F and chain is unchanged; combine the two lifts. No additional prime-pattern, curve-rank or simultaneous-realization hypothesis is introduced.

**Counting and coefficients.** Since the existing F,gamma,chain,scalar and comparison equations are unchanged, the full false-input inequality of the pinned twist-height-gap proof applies:

    d1 d2 d3 <= C H^(56/(5(k+1))),  k=2^(a-1),

where d_i are the squarefree classes of Y,Y-1,32Y+343. Some pair has product <= C' H^(112/(15(k+1))). Each pair has the fixed split-cubic map proved there. This gives the stated counting exponent and the earlier restricted exclusion when a reduced scalar numerator is squarefree; the count is of distinct inputs, not witnesses. The new exact parity condition is independent of that height argument.

The coefficient compiler starts from the immutable [lead semilocal source JSON](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/computation/input_twist_scalar107_20261207/system-semilocal-107.json), blob db6f826392d6798c2df26e00bf00bb502c0d563a. It restores F and replaces the chain just as in the paired-scalar builder, retains semi_C and semi_R, and replaces exactly their two defining rows by the displayed quadrics. It checks the input-square and Y2 identities, coordinate consumers, counts and quadratic degrees. Sum the squares of all residuals, with the original parameter C=193^N, sufficiently large fixed positive even N. This is a single integer polynomial of exact degree four (coefficient of X^4 is one), content one, with full coordinate support. At N=20 the 104/105/106/107 fixtures have respectively 87/88/89/90 residuals and 1012/1015/1018/1021 nonzero monomials, maximum coefficient 608 bits for the checked K=1,1055 and e2=0,1. N=20 is not certified sufficient. Both coefficient expansions (triangular pairs and full ordered pairs on exponent vectors) agree for all sixteen checked fixtures.

## 4. Verification and limitations

Run the independent exact arithmetic checker with Python and SymPy (the repository's prescribed SymPy version is 1.14.0):

    python -B check.py

It passed 69,807 counted assertions: fifty resultant certificates (ten old, forty new), 111 integer factor profiles, 888 unrestricted integer normalizations, 201 fixed-divisor profiles, 30,720 exact unrestricted pole/menu profiles, 1,106 signed-cubic and 8,848 scalar-row substitutions, 1,280 quartic pole profiles, 10,880 preserved negative-odd profiles, 640 zero-M0 boundaries, 200 quartic dyadic preparations, 200 exact rational finite-real preparations, 14,440 three-factor valuation profiles, and 243 positive-charge implications. These are finite exact tests in addition to the symbolic proof, not a verification of the full inherited arithmetic inputs or of actual elliptic witnesses.

With the above pinned source JSON in a local path, run

    node build.mjs /path/to/system-semilocal-107.json 20 1 0 --write
    node build.mjs /path/to/system-semilocal-107.json 20 1 1
    node build.mjs /path/to/system-semilocal-107.json 20 1055 0
    node build.mjs /path/to/system-semilocal-107.json 20 1055 1

The compiler authenticates the Git blob and writes each width's full residual coefficient specification if requested. The sum-of-squares expansion is specified by those residuals, not an asserted sufficiently large numerical fixture. The census file records the exact checked results.

Both projection transfers have been audited at the altered interfaces. The retained group, modular and aggregate heights, comparison, prime supplier and BB inputs are not independently reproved. A fixed rational function with this odd degree has even pole valuation at every even-depth denominator prime away from its leading coefficient support; the native negative-odd implication alone cannot exclude these. In particular no claimed improvement is a uniform even-depth moving-prime theorem. The two constructions have ineffective anchor thresholds, and the global growth premise for the separate joint-source 107-variable circuit is still unproved. Local git checkout still fails DNS (retested), so full repository verification and document rebuild/inspection were not performed. The material is on a separate research branch; no publication manifest or defining-record table has been changed. Both global master targets remain open.


### Explicit remaining local obstruction

For S empty and any odd prime p take the local input X=p^(-2), of even pole depth. In the unrestricted normalization choose sigma=+1. Its leading coefficient is 16, so R has even valuation and square unit residue modulo p, hence is a square in Q_p. For example take nonzero u=w=1 in the isolated native gate; the three L_i are nonzero since R has negative valuation. Then B* is also a local square, and E=0, U=1, V=0, p0=q0=1/sqrt(B*) solve its three equations, including U!=0. In the quartic choose Z=X(X^2-9); then R has even valuation and leading unit 4 modulo p, so it too is a local square. Set M0=K0=0,T=1,P0=Z0=1,p0=q0=sqrt(R), X0=0,U0=1,V0=1-R. These solve all seven projective rows and the two new normalization rows over Q_p. This is a genuine local solution of each **isolated added gate**, not an assertion that the full comparison receiver has a rational zero. It shows concretely why the even-depth moving-prime problem survives the new exact coverage.
