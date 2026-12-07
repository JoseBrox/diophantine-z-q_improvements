# Affine input-power reuse and shared scalar semilocal pole

2026-12-08. Continuation of the [twist-scalar checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/computation/input_twist_scalar107_20261207/README.md). Parent source Git blob 31b9e4f5ce231233801f4a1cd7fd608417ed854c. Credit Carbon's mixed-carrier architecture, the variable-bounds chat's native-pole and twist ideas, and the previous lead compression. **Partial exactness only; no new unconditional literal-definition record.** Retain all the parent's elliptic, height, Gaussian prime supplier and BB native-realization premises.

## 1. One fewer register for the same twist polynomial

Put z=X^2 (already stored as x37), Y=A+Bz with A=2401 and B=2268945*2^20, Y2=Y^2 (already stored), L=420. The input twist J_X=1+9L^2 z+L^4 z^2 satisfies

    B^2 J_X = B^2-A^2 L^4 + (9 L^2 B^2-2 A B L^4) z + L^4 Y2.

The right side is affine in stored coordinates. Keep inputF6=F6=2731722 Y(Y-1)(32Y+343), rename the original scalar F row accordingly, and replace the old two twist rows by the single quadratic row B^2 F=inputF6*(B^2 J_X), using this affine right side. Divide fixed common integer content. The inverse J=1/F and all other rows are unchanged. This is an exact lift/projection with no exceptional denominator since B is fixed nonzero. No change to F=F6 J_X, gamma, scalar mask preparation or fixed exceptions. This saves one register and one residual in every variant.

Without the ten growth-pole coordinates the sparse width is 87+a, with a the number of powers in the scalar chain and k=2^(a-1). The parent counting proof applies unchanged: for sufficiently large fixed even N, all integers are admitted and the accepted nonintegers of naive height at most H number O(H^(168/(5k)+epsilon)) for each fixed epsilon>0. At width 107 take a=20, k=524288; the exponent before epsilon is 21/327680, strictly smaller than 1/15000. Choose epsilon to fit the strict margin. At width 93 take a=6. With the source-growth pole retained the width is 97+a: at 106 the previous 257 anchor is retained, and at 107 take a=10, giving the sufficient (still unproved) uniform source mass exponent >1/513 simultaneously with the input twist charge. The best mass-only 107 circuit at b42f6d4 still has the weaker sufficient >1/1025.

## 2. A new semilocal factor without a register

Instead of the old degree-six product Q C0, use the strictly positive polynomial

    R = 16 kappa (1+6 X^2+2 X^6),

where kappa is positive odd, 7 mod 8, and v_p(kappa)=1 at every prescribed odd prime in the finite set S. Write F6=f0+f1 z+f2 z^2+f3 z^3, f3>0. By the same affine reuse,

    B^2 f3 R = 16 kappa [(f3-2 f0)B^2+2 f2 A^2
       + ((6 f3-2 f1)B^2+4 f2 A B)z
       -2 f2 Y2+2 B^2 inputF6].

This is an affine form in existing coordinates, divided by a fixed positive integer. No new R or intermediate C0 register is needed. The coefficient generator uses these identities and primitive row normalization.

Use the same semilocal pole rows as in the parent, but replace the private M0 by the existing scalar ratio Z_ab, whose physical value is

    Z_ab = D^(2^a) x(W_j)/(193^(2N) x(W_c)), D=F+1/F.

Set R K=Z_ab^2, T0(1-K)=1, and retain the seven projective pole coordinates with R P0=p0^2, R Z0=q0^2, X0=1-P0 Z0, U0 V0=T0^2-R, and (X0+P0-Z0)U0=(X0-P0+Z0)V0. Substitute the affine R in each row and clear its fixed denominator. All seven equations (including the two K,T0 rows) are quadratic; nine extra coordinates total. There are no hidden rational parameters or new inverses. The overall width is 96+a, a four-register saving over the old semilocal variant at fixed a.

## 3. Exact S-integrality and actual integer realization

For any rational witness R>0 and T0 nonzero. If v_p(R) is odd, v_p(K) is odd (or infinite in the zero case), so v_p(1-K)<=0. The original projective parity proof, including zero projective coordinates, excludes negative odd valuation of b=R/T0^2=R(1-K)^2. In particular for a pole v_p(X)=-l<0 with l>=1 at odd p in S, the unique leading term gives v_p(R)=1-6l<0 odd. At 2, the terms of 1+6 X^2+2 X^6 have valuations 0,1-2l,1-6l, uniquely minimized by the last. Thus v_2(R)=5-6l<0 odd, also at depth one. Multiplying by (1-K)^2 cannot repair that negative odd valuation. Every accepted rational X is integral at S (and at 2). The input-height count is unchanged.

For integer X, R is a fixed positive integer. For even X, 6X^2 and 2X^6 are zero modulo 8; for odd X their sum is zero modulo 8. Therefore R has dyadic depth 4 and class 7. Let the finite preparation set include 2,7, the old scalar places, and every odd-depth prime of R. Choose the reference and j as in the parent and make j arbitrarily close to the real identity along the permitted nonzero divisible progression. For fixed X and N, the positive real constant L0=D^(2^a)/193^(2N) is fixed. With j so chosen, the real target x(W_c)=L0 x(W_j)/sqrt(R) is arbitrarily large, hence is a valid abscissa on the real identity component. Fix j before c. Choose c a divisible multiple of j sufficiently deep at the finite preparation places, so that Z_ab has arbitrarily positive depth there and the parent's relative scalar tests and dominance at 7 hold. In that same divisible progression use real density to choose c in a sufficiently small punctured neighborhood of the target, so Z_ab is arbitrarily close to sqrt(R). The real identity circle is dense in every such progression by nontorsion. This gives 0<b<1. The puncture can be avoided; R is globally nonsquare by its dyadic class, so the exact zero is impossible for rational Z_ab. At odd-depth primes R is integral and K can be made arbitrarily small, so b has positive odd depth there; elsewhere its depth is even. At 2, K has positive valuation, so b has depth 4 and class 7. The actual pole input meets the native converse's four hypotheses. This choice of c precedes aggregate/slope selection. Unlike an arbitrary additional real restriction on an already-fixed c, it is compatible with every finite preparation. The parent's real/fixed small-weight boxes suppress the scalar factor after c,j are fixed: Z_ab itself need not approach zero over R because it is multiplied by the variable scalar weight c_s. No simultaneous approximation on a new genus-one surface is asserted.

Thus the 102-variable member (a=6) has exact semilocal integrality at every prescribed finite S and admits all integers; it is still not globally exact. At 107 variables (a=11) k=1024, and the count is O(H^(21/640+epsilon)) for each fixed epsilon>0, improving the previous semilocal exponent 21/40 by a factor of sixteen. All parameters are fixed before the input; the sufficient N remains ineffective.

## 4. Reproduction

Run node build.mjs 20 1055 --write, python3 -B check.py. The six quadratic systems and census are stored. Both exact expansion algorithms agree; all have degree four, full support and primitive content one (coefficient of X^4 is one). The 608-bit maximum coefficients in all six N=20 fixtures are not claims of a certified defining parameter. See census.json for monomial counts. The finite checker independently verifies the two affine identities, dyadic and odd-depth behavior, and parity obstruction. The inherited global theorem review and arbitrary moving-prime exactness remain open.

Lead exact replay: independent BigInt rational arithmetic checked 741 affine row-evaluation profiles, 8,500 semilocal pole profiles and 401 dyadic integer profiles. Both expansions agreed at all six widths/variants. The [129-variable weight obstruction](../../negative_results/computation/quartic129_weight_scaling_20261208/README.md) was independently checked with two integral linear certificates. Full inherited arithmetic and full repository CI are not certified by these computations.
