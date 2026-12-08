# Paired scalar twists and an affine semilocal pole: 102–107 variable partial quartics

2026-12-08. **Partial exactness, not a defining polynomial for Z.** This package continues the lead's [twist-enriched sparse quartics](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/computation/input_twist_scalar107_20261207/README.md), itself based on Carbon's mixed-carrier architecture and the [quotient-compressed native circuit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b42f6d449f33595e09585b3d2aeeeedba3c7c648/computation/native_quotient_compression_20261207/README.md). We do not change any inherited elliptic group, modular height, aggregate/ordinary comparison, Gaussian prime-supplier, or BB native-converse premise. No abc, weighted odd-mass, or uniform source-growth assumption is added to the partial-exactness statements. The anchor remains ineffective.

Two changes are independent: count using the three *existing* scalar factors in pairs, rather than storing another quartic factor, and use the existing squared input and squared scalar to evaluate an affine semilocal pole. At the old semilocal count of 107 coordinates the power-chain length increases from 7 to 11.

## 1. Statement

Let S be any fixed finite set of rational primes, and let a be the power-chain length, k=2^(a-1). In the semilocal versions, for all sufficiently large fixed even N the quartic projection includes every integer, is integral at every prime in S, and has

    O_{S,a,epsilon}(H^(224/(15k)+epsilon))

accepted nonintegers of naive height at most H, for every fixed epsilon>0. The width is 96+a. In the pure sparse versions the width is 86+a, with the same count but no extra semilocal predicate. All parameters are fixed independently of H. In particular:

| version | a | width | exponent before epsilon |
|---|---:|---:|---:|
| semilocal | 6 | 102 | 7/15 |
| semilocal | 7 | 103 | 7/30 |
| semilocal | 8 | 104 | 7/60 |
| semilocal | 9 | 105 | 7/120 |
| semilocal | 10 | 106 | 7/240 |
| semilocal | 11 | 107 | 7/480 |
| pure sparse | 21 | 107 | 7/491520 |

The previous semilocal 107-coordinate exponent was 21/40; the new exponent is 36 times smaller. Even the 102-coordinate semilocal version improves that previous exponent. These are counts of distinct inputs, not witnesses. They do not prove that the exceptional set is finite or empty.

The same counting theorem applies directly to the **unchanged** joint source-growth 107-variable quotient-compressed circuit at a=11. It has exponent 7/480, keeps the conditional source-mass endpoint theta>1/1025, and needs no added scalar factor. That mass endpoint is still unproved. The pure sparse and semilocal versions do not retain that extra growth predicate.

## 2. Restore the old scalar and charge its three factors

Use X=x1, X^2=x37, A=2401, B=2268945*2^20, Y=A+B X^2 and Y2=Y^2. Restore the old scalar and label

    r1=Y, r2=Y-1, r3=32Y+343,
    F=2731722 r1 r2 r3, J=1/F,
    gamma=1+F(1+2X(X-1))/159859578816.

Drop inputF6,inputTwist and the two rows inputTwist,inputFproduct, renaming inputF6's defining row to F and its output to F. This is the original mixed-carrier scalar, with the old integrality reflection gamma in Z iff X in Z and old integer preparations. It is positive and nonzero on Q. The chain stores D^2,D^4,...,D^(2^a), where D=F+1/F, and its final register is used in the two original scalar comparisons. This extension of the chain has the identical symbolic valuation proof for every fixed a>=6; no numerical degree bound on D as a rational function is used in that proof. Remove the growth pole for the pure sparse and semilocal alternatives.

The exact row comparison against the [pinned old quotient system](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b42f6d449f33595e09585b3d2aeeeedba3c7c648/computation/native_quotient_compression_20261207/system-107.json) was performed by matching named monomials, omitting only the chain and the explicitly added/deleted blocks. All 72 common rows agree exactly, including F; the old system blob is 291ba8f7752d760f1a4ad5431e5ab24d9ca5d611.

Let E0 include the fixed scalar exclusions, 2,3,5,7 and the primes dividing B*2731722. Outside E0 the three factors have disjoint positive supports: r1-r2=1, r3-32r1=343 and r3-32r2=375. At a pole of X at any such prime their valuations are all 2 v_p(X), even. Let d_i be the positive squarefree integer representing the squareclass of r_i. At an exterior positive odd valuation mu of any r_i, v_p(F)=mu, and the inherited successful-slot bound gives

    v_p(j)-v_p(h) >= N v_p(193)+k mu+1.

This is precisely the scalar tag inequality in section 3 of the pinned native circuit and section 2 of the lead's twist-enriched transfer; the comparison is on all rational zeros, not just prepared witnesses. The labels h,j,c are nonzero integers in that arithmetic proof and are not new quantified coordinates. In particular v_p(j)>=k mu. Hence, writing Bmax for the inherited maximum absolute index,

    d1 d2 d3 <= C_E Bmax^(1/k).

The fixed primes contribute at most the cube of their product because each d_i is squarefree; all other odd support has been charged with full positive depth. This uses no lower bound for odd mass. The constant is independent of the anchor.

On any false input the retained height and comparison inequalities give

    Bmax^2 << 1+I^(7/6)+M log(2M),
    I=|num(gamma-n)|>0, I<=2 Bmax exp(h(gamma)).

Here M is the exterior scalar radical. The forced 193^(N+k+1) M^(k+1) divisor of |j| absorbs the M log(2M) term uniformly for sufficiently large fixed even N, since k>=32. The ordinary comparison, modular height estimates and this uniformity are inherited premises, not new claims about elliptic heights. Because gamma reflects integrality, I>0 on every noninteger input. The inequalities imply

    log Bmax <= (7/5)h(gamma)+O(1) <= (56/5)h(X)+O(1),

using degree eight of the restored label. Thus, for H=H(X),

    d1 d2 d3 <= C H^eta,  eta=56/(5k).

The product of the three pairwise products d_i d_j is (d1 d2 d3)^2, so some pair has d_i d_j<=C^(2/3) H^(2eta/3). The squarefree representative d_ij of r_i r_j divides d_i d_j and is therefore at most this bound. This is a union of three counting domains, not a new Diophantine choice or additional equation.

## 3. Three fixed elliptic curves and the uniform count

Write r_i=A_i+B_i X^2, so

    (A1,B1)=(2401,B),
    (A2,B2)=(2400,B),
    (A3,B3)=(32*2401+343,32B).

For i<j fix the curve

    E_ij: v^2=u(u^2+(A_i B_j+A_j B_i)u+A_i A_j B_i B_j).

Its cubic is separable: A_i B_i A_j B_j is nonzero and the discriminant of the quadratic factor is (A_i B_j-A_j B_i)^2!=0. At an input X, the point

    u=B_i B_j X^2, v=B_i B_j X sqrt(r_i r_j)

lies on E_ij over Q(sqrt(d_ij)), and maps to a rational point on its d_ij-quadratic twist. This is an identity of polynomials; the square-root symbols are used only in the external counting proof. The abscissa determines at most two rational inputs X. X=0 is an integer and causes no exception. The canonical height of this point on the fixed E_ij is at most log H+O(1), by the standard canonical/naive height comparison.

For a positive squarefree d, the twist has rank <=2 omega(d)+C_ij by descent through the rational two-torsion (Silverman, *The Arithmetic of Elliptic Curves*, X.4.9, descent via two-isogeny). To see the uniform constant, for E:v^2=u(u^2+alpha u+beta) the twist and its dual have second coefficients d^2 beta and d^2(alpha^2-4beta). The two descent images lie in squareclasses supported on the sign, the primes of d and the fixed primes of 2 beta(alpha^2-4beta). The sum of their dimensions bounds the rank. This is an upper bound and uses no rank conjecture or Sha finiteness.

On the fixed E_ij, Northcott finiteness in degree <=2 gives a positive lower bound for the nonzero canonical heights of such points, and a uniform bound on torsion in that degree. For each d the difference of two points is still in the same quadratic field, so the free-part canonical-height lattice has a uniform positive separation. Volume packing of disjoint balls gives at most C0(1+C1 sqrt(log H))^(2 omega(d)+C_ij) points of height <=log H+O(1). For d<=C H^rho, the inequality omega(d)!<=d and Stirling give omega(d)<=(rho+o(1))log H/loglog H, uniformly. The packing bound is H^(rho+o(1)), and summing over at most C H^rho squarefree d gives O(H^(2rho+epsilon)) for each epsilon>0. Take rho=2eta/3 and the union of the three pairs to obtain the asserted exponent 4eta/3=224/(15k). This proof requires only the scalar height and depth implications, hence also applies to the unchanged joint growth system.

For an additional restricted exactness consequence, if even one of the three reduced numerators of r_i is squarefree, it contributes at least c H^2 to d_i: the homogeneous positive numerator A_i b^2+B_i a0^2 for X=a0/b in lowest terms has size >=min(A_i,B_i)H^2, and its gcd with b^2 divides the fixed B_i. Squarefree reduced numerator contributes every one of its primes to the squareclass. Since eta<2, the product bound forces H bounded on such false inputs, uniformly in N. The forced 193-anchor and the upper bound for Bmax then exclude them entirely for sufficiently large fixed N. This is still only a restricted domain, not a uniform squarefree-mass theorem.

## 4. Semilocal pole with no stored scalar

Add 2 to S and choose a positive odd kappa congruent to 7 mod 8, with v_p(kappa)=1 for each odd p in S (CRT modulo 8 and those p^2). Instead of the two stored old semilocal scalar coordinates, use

    R=4 kappa (1+2 X^2(X^2+3)).

It is positive and never zero. Crucially R is **affine in the existing registers** x37,Y2 since

    B^2 R=4 kappa [(B^2-2 A^2)+(6 B^2-4AB)x37+2Y2].

This identity follows from Y2=(A+B x37)^2. The ten new rational coordinates M0,K,T,P0,Z0,p0,q0,X0,U0,V0 satisfy just seven quadratic rows (with the R abbreviation expanded and denominators cleared by B^2):

    R K=M0^2,
    T(1-K)=1,
    R P0=p0^2,
    R Z0=q0^2,
    X0=1-P0 Z0,
    U0 V0=T^2-R,
    (X0+P0-Z0)U0=(X0-P0+Z0)V0.

No separate R, no separate C, and no new coordinate for Y2 are counted. The row multiplication is by a fixed nonzero integer, not a change of R's squareclass or valuation. The source system is equivalent by substitution; the equation for Y2 is retained exactly.

Soundness. If v_p(R) is odd, P0 and Z0 either vanish or have odd valuation, so 1+P0 and 1-P0 have equal finite valuations, and likewise for Z0. The last row factors as (1+P0)(1-Z0)U0=(1-P0)(1+Z0)V0. If b0=R/T^2 had negative odd valuation, T^2-R would have odd finite valuation; U0,V0 would be nonzero and the ratio row would force equal valuations, contradiction. This proof includes p0=0,q0=0 and does not divide by the projective coordinates. If X has a pole of depth l>=1 at an odd p in S, v_p(R)=1-4l. At 2 it is 3-4l. These are negative odd even for l=1. From R K=M0^2, either K=0 or v_p(K) is odd, so v_p(1-K)<=0. The T row gives v_p(b0)=v_p(R)+2v_p(1-K)<0 odd. Contradiction. The exclusion at S is exact at every depth, including on all added zero-coordinate fibers.

Completeness. For each integer X, R is a fixed positive integer of dyadic depth two and unit 7: 1+2X^2(X^2+3) is 1 mod 8 for both parities of X. The original pole required depth at least four; do **not** choose M0 deep at 2. Choose v_2(M0)=1 instead. Then K=M0^2/R has valuation zero and unit 7, so v_2(1-K)=1 and b0=R(1-K)^2 has depth four and squareclass 7. At each odd prime with odd v_p(R)>0 choose 2v_p(M0)>v_p(R). All those K are small, so b0 is integral at those primes. At all remaining primes other than 2 its valuation is even, since b0/R is a square. Thus the reduced denominator is square.

An explicit simultaneous real and finite preparation is available. Put L=4P where P is the product of p^(floor(v_p(R)/2)+1) over those odd primes. Take D0=4L+1, and m the largest integer <=sqrt(R)D0 congruent to 2P mod L. The rational M0=m/D0 has exactly the required dyadic depth and all prescribed odd-place depths. It is positive and 0<sqrt(R)-M0<L/D0, since R is a nonsquare by its dyadic class. Hence 0<b0=(R-M0^2)^2/R<4L^2/D0^2<1. Set K=M0^2/R and T=1/(1-K); K!=1. This construction does not use a simultaneous realization assumption on an auxiliary surface.

All four hypotheses of the [pinned native-pole lemma](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236) now hold at the actual b0. The primary lemma (read in this run) invokes Bhargava–Burungale Theorem 2.3; its point-existence input remains inherited, not reproved here. In its native solution e^2+b0 p^2=1, uv=e(1-b0), u^2-v^2=b0 q^2, e is nonzero because b0 is nonsquare. By sign symmetries take e,u,v positive. Use

    P0=(1-e)/(1+e), Z0=(u-v)/(u+v),
    p0=R p/(T(1+e)), q0=R q/(T(u+v)),
    U0=T u, V0=T v/e, X0=1-P0 Z0.

All denominators are nonzero and substitution gives all seven rows, including native p=q=0 where available. In particular U0 V0=T^2(1-b0). This is the pinned projective lift with R and T as above. The added block depends only on X and independently chosen rational M0 and native witnesses, not on the mixed comparison points. Finish the parent's integer preparations with the restored original F, in their original order, and combine the independent blocks. Thus every integer, including zero, has witnesses under exactly the retained realization premises.

## 5. Coefficient specification and verification

Run:

    node build.mjs 20 1055 --write
    python3 -B check.py

The source compiler authenticates the exact lead fixture blob db6f826392d6798c2df26e00bf00bb502c0d563a, restores the old F row, checks the Y2 identity, rejects unaccounted removed coordinates, rebuilds the amplifier and four affine-pole rows with integer coefficients, and uses the sum of squares of all residuals. Every expanded polynomial has degree four and primitive content one (coefficient of x1^4 is one), with full coordinate support. All seven coefficient censuses were computed in this run twice (triangular pairs and full ordered pairs on exponent vectors), agreeing exactly. The 107 semilocal fixture at N=20 has 90 rows, 1,035 monomials and maximum coefficient length 608 bits; the pure sparse 107 fixture has 93 rows, 1,001 monomials and the same maximum coefficient length. N=20 and kappa=1055 (S={2,5,211}) are fixture parameters, **not** a sufficient anchor or a global definition. Arbitrary S is handled by the stated CRT choice, and arbitrary fixed epsilon by the counting estimate.

The independent Python checks executed: 5,490 pair-curve identities; 4,750 disjoint/even support profiles; 31,152 pole profiles (including M0=0); 9,792 dyadic profiles; 50 actual rational M0 preparations satisfying all four native hypotheses; 245 projective parity-factor boundary profiles; and 3,660 affine-pole eliminations. These finite checks supplement the symbolic proofs, not a proof of the inherited global inputs. A second named-row comparison against the older pinned quotient system matched all 72 common rows exactly.

Local git still cannot resolve github.com, so the full checkout verifier, manifest update for publication, and PDF rebuilding/inspection have not been performed. This is a separate dated research branch rather than an update of published defining records. The remaining even-depth moving-prime obstruction and quantitative uniform source-mass problem are unresolved. The 16-variable global definition and the 107-variable global quartic definition remain open.
