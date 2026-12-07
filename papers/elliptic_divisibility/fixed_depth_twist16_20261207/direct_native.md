# Direct native sign-cancellation variant: exact semilocal integrality and subpolynomial exceptions in 16 variables

2026-12-07. **Stronger successor to the accompanying fixed-depth/twist normalization.** On the same pinned 14-coordinate diagonal receiver and the same two ordinary native coordinates, replace the reciprocal normalization by a direct numerator pole. This combines exact integrality at every prescribed finite prime with the unrestricted subpolynomial false-input count, without any bound on the real size of the input. It uses no abc, OM or WM assumption. The inherited group, modular height, trace-height, prime-pattern, mixed-class and BB native-converse qualifications are unchanged. This is still partial exactness, not a new unconditional defining-variable record. In particular it does not supersede the distinct definite quaternion receiver's moving even-depth support.

## 1. Statement

For any finite set S of rational primes and any delta>0 there exists a polynomial in 16 total rational variables, including its input x, whose projection contains all integers, is contained in the ring of rationals integral at every prime of S, and contains at most O_delta,S(H^delta) nonintegers of naive height at most H. In particular its projection intersects Z[S^{-1}] exactly in Z. All parameters are fixed before the input; the sufficient anchor remains ineffective.

Moreover for any epsilon>0 the same polynomial may be chosen so that, for every accepted noninteger x=a/b in lowest terms, the sum

    log O_E(J_a) + log O_E(A) < epsilon h(tau)

holds, with J_a=a^4+a^2 b^2+b^4, tau=1+G0(x)^2, G0=product_{i=0}^{465}(x-i), A the reduced numerator of tau, and O_E the full odd-exponent factor outside a fixed finite set E. The finite set can depend on S but not on the native exponent or the anchor. Consequently squarefree J_a, for example, is ruled out for all false inputs with a sufficiently large fixed anchor. The possible exceptional set at denominators containing new primes remains uncontrolled globally.

## 2. Literal replacement and coefficient prescription

Use exactly the degree-946 integer polynomial R and fixed constants in [the accompanying normalization](README.md), adding 2 to S:

    J=x^4+x^2+1, Q=1+2x^2,
    C=Q+x(x-1)(x-2)(x-3),
    R=4 kappa J(J+8) Q C tau,

where kappa has valuation one at every odd p in S, is positive odd and congruent to 7 mod 8. Retain all parent guards and menus and the same explicit integer branch G0=0. As in that note, R is nonzero for every rational x. On the nonexceptional branch write x(W_j)=g_j^2 and x(W_c)=g_c^2 on the nonzero rational cyclic charts of the pinned parent. Put

    t=4D+15,
    u=1/g_j, w=g_j/g_c, z=g_j^2/g_c=w/u,
    L1=1-R^(-t) u^2,
    L2=1-R^(-t) w^2,
    L3=1-R z^2,
    B*=2^12 R L1^2 L2^2 L3^2.

There are no new ordinary coordinates in these abbreviations. Guard L1 L2 L3 != 0, as well as the displayed denominators. In place of B0 in the previous prescription use B*. Add the two ordinary coordinates e,U, U!=0, and demand finite roots of

    p^2=(1-e^2)/B*,
    q^2=(U^2-e^2(1-B*)^2/U^2)/B*.

This is precisely the native system with V=e(1-B*)/U. Use the same two independent finite-root adjunctions, four zero/nonzero branches, polynomial guard, normalized separator and determinant prescription of section 2 of README.md. In particular no positive-real inequality, valuation, index or square-root witness is hidden as an additional rational coordinate. Rank at most 8192 in each main branch; the zero radicands do not require any extra coordinates. The actual polynomials are finite coefficient specifications with ineffective L, not a numerically sufficient member or a numerical degree optimum.

## 3. Exact soundness at S and full odd-depth extraction on J,A

At any prime p write mu=v_p(R), delta_p=v_p(2^12). If mu is odd, each of the three nonconstant terms in L1,L2,L3 has odd valuation, since t is odd and u,w,z are rational. None can have valuation zero, and

    v(L1)=min(0,2v(u)-t mu),
    v(L2)=min(0,2v(w)-t mu),
    v(L3)=min(0,mu+2(v(w)-v(u))).

All are finite nonpositive. Therefore v(B*)=delta_p+mu+2 sum_i v(Li) is odd. The native lemma excludes negative odd valuation at every prime, including 2, with no exceptions for zero square-root witnesses.

If x is nonintegral at an odd p in S, write l=-v_p(x)>=1. The preceding degree calculation gives mu=1-946l, strictly negative odd. At 2 it gives mu=3-946l<=-943, again negative odd and strictly less than -12. In both cases v(B*)<=delta_p+mu<0, impossible. This is **exact semilocal integrality**, not just a height fraction or an asymptotic exclusion. It does not depend on the comparison height bounds or the anchor.

At odd p outside the fixed E defined in README.md, on either disjoint support p|J_a or p|A with odd depth mu>0, the other factors are units and v_p(R)=mu. Native soundness gives mu+2 sum v(Li)>0. Since the valuations of the three factors are nonpositive, each is greater than -mu/2. For z'=u,w this implies

    2v(z')-t mu > -mu/2,
    v(z') > (t/2-1/4) mu > 2D mu.

Both cyclic points are formal. The isometric local logarithm on the two nonzero multiples gives v_p(c)-v_p(j)=v_p(w)>2D mu, cancelling the common entry depth exactly as in the parent and README.md. Hence

    log B >= 2D[log O_E(J_a)+log O_E(A)].

With the same fixed tag k=3 and uniform upper bound log B <= (21/8)h(tau)+O(1) on noninteger tuples, choose D with strict coefficient margin and then L large enough to absorb the constant by the forced anchor. This proves the claimed necessary inequality. All nonintegrality outside S that survives must have small exterior odd parts. The same fixed-curve quadratic-twist argument of section 5 of README.md applies unchanged, since it needs only the bound on J_a; it proves the O(H^delta) estimate without adding an arithmetic conjecture. If J_a is squarefree then log O_E(J_a)>=4 log H_x-O_E(1), so the strict inequality and h(tau)<=932 log H_x+O(1) exclude that domain after choosing a sufficiently small epsilon and large anchor.

## 4. Integer witness order: use a real zero, not the reciprocal limit

On each integer outside the exceptional branch R is a fixed positive integer. Its dyadic depth is 2 and its dyadic squareclass is 7, by the congruence argument in README.md. The prime list with positive odd v(R) is finite. Include it, 2 and all original scalar and fixed preparation places.

First choose j sufficiently deep at the required finite places to make 2v_p(u)>t v_p(R) wherever required and meet the original scalar reference conditions. At the real place choose W_j arbitrarily close to the identity, with g_j arbitrarily large and positive. The permitted finite index progression still has dense image in the real identity circle. Fix this j.

Next take c in a sufficiently divisible nonzero multiple progression of j so that at the same finite places v_p(w) and v_p(z)=v_p(w)-v_p(u) are as large as needed. This is possible by formal multiplication, even though j is now fixed. In particular impose 2v_p(w)>t v_p(R) and v_p(R)+2v_p(z)>0 at every odd-depth prime of R and at 2; all three L_i are then units there. The original finite scalar ratios are likewise made sufficiently small.

At the real place choose c in this progression with g_c positive and close to

    g_c = sqrt(R) g_j^2.

This is a real target, not a rational constraint. For sufficiently large g_j, its abscissa is in the image of the real identity component near its origin. At that target u=1/g_j and w=1/(sqrt(R) g_j) are arbitrarily small, so both inherited real scalar point tests and the relative test can be made arbitrarily small. The sign of the real branch of W_c can be selected as needed; the scalar ratio of formal parameters tends to zero in magnitude. The last factor L3 has a zero there, whereas L1,L2 are close to 1. The positive real function B* is therefore strictly between 0 and 1 throughout a sufficiently small punctured neighborhood of this target. Choose an open subinterval avoiding the zero and all guards. Real density for the fixed nonzero index progression supplies actual c there. This is compatible with every finite condition, and does not require the target to be rational.

At the prepared odd-depth primes R is integral and all three L_i units, so v_p(B*)=delta_p+v_p(R)>0. At every other prime v_p(B*) is even; hence its reduced denominator is square. At 2 the depth is exactly 14 and the class is 7. The actual argument is positive below one by the real preparation. The four hypotheses of the native converse are all verified. The pinned native lemma gives rational e,p,U,V,q with U!=0; the possible zero roots are admitted by the finite compiler.

Only now fix the aggregate and the ordinary slope/prime pattern and finish the parent's comparison witnesses; the new native argument depends only on the already fixed x,j,c. This is the ordered witness construction. Choosing j first and then c on the required divisible progression is valid here: unlike the preceding reciprocal limit, the real target is achieved by choosing c near a prescribed nonidentity real point for that fixed j. The parent's fixed-place scalar conditions involve only the reference, source and relative parameter depths, and the real smallness just checked. No global realization at an arbitrary point of a new algebraic curve is presumed.

## 5. Comparison and remaining obstruction

The crucial change is the third factor 1-R(g_j^2/g_c)^2. Its valuation is nonpositive whenever v_p(R) is odd, so it cannot hide any negative odd depth; at the real place it permits arbitrarily small positive B* with both cyclic points in the required disks. This avoids the large-real-value obstruction of a direct numerator without a sign-cancellation factor. The earlier normalization H0=R/(R^2+26R+1) folded positive and negative valuations together and thus could only bound S-denominator mass, not reject it directly. The direct variant proves the stronger result at the same coordinate width.

This still cannot guarantee a negative odd valuation at an arbitrary new prime dividing the denominator of x to even depth. In fact for p outside the fixed leading-coefficient support the even-degree R has even valuation at every input pole. The distinct odd-degree native test captures odd denominator depths but lacks the present exact all-depth semilocal guarantee. No universal finite-pole coverage follows. The set of remaining false inputs can be infinite even though it has subpolynomial counting function. The sufficient fixed anchor and all inherited arithmetic qualifications remain as before; no claim of the literal 16-variable defining polynomial or the quartic target is made.

Verification: run python3 -B check.py for the normalization/resultant/twist checks and python3 -B check_direct.py for the direct three-factor valuation, exact dyadic and real-neighborhood checks. These are bounded exact checks in addition to the symbolic proof, not a verification of the retained external arithmetic or of global integer exactness.
