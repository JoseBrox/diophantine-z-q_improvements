# Short scalar chains and simultaneous fixed-place / square-denominator quartics

## Results

All claims are relative to the retained comparison, group, height, prime-supplier and native-pole inputs of the [paired scalar source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c6b98a4c8a5a6fff3c381c2537ec84f075a07fb0/computation/paired_scalar_twists_20261208/README.md), as before. No abc, WM, OM, or uniform growth assumption is added. Every integer is admitted. No global definition is asserted.

* Semilocal only: width 92+a, a>=3, exact at every prime in any prescribed finite S. This gives **95** coordinates at a=3, **98** at the previous minimum a=6 (four fewer than 102), and at 107 coordinates a=15 instead of 11.
* Parity plus semilocal: width 103+a, with a=3,4 giving **106,107** coordinates. This is a genuine conjunction: every admitted input has square reduced denominator coprime to every prime of S. It leaves even denominator depths at moving primes outside S.
* On both tracks the inherited false-input count, with the shortened-chain proof below, is O(H^(112/(15*(k+1)))*(1+log H)^t), k=2^(a-1). In particular the semilocal width-107 exponent is 112/245775; the joint width-106 and 107 exponents are 112/75 and 112/135. Parameters fixed before input. t is a fixed constant for each polynomial. The semilocal-only and joint versions are incomparable in strength.

## 1. Shortening the scalar chain

There is no lower-bound need for a=6 in the sparse parent. The earlier threshold was chosen for the conditional growth exponent, which is not used in this package. The [native scalar proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/22c3f35e54784f7416ebd8fc8ac7341a12474886/computation/mixed_native_growth107_20261207/README.md) gives, with e odd and e>=delta>0, mu=v_p(F) odd and nonzero, b=v_p(C_anchor)+k*|mu| and a_i=-v_p(g_i), the four scalar term valuations

    0, -2e+4a_h, -e-4b+4(a_c-a_j), -3e-4b+4(a_j-a_h).

These occupy all four residue classes modulo four for every integer k. At the successful slot each is >-delta/2, so a_h>0 and both successive depth differences are >=b+1. The formal-logarithm step does not depend on k. The scalar term and cover arguments at ordinary primes are the same: modulo-four noncancellation is independent of k, and canonical small-weight boxes use fixed D^(2^a) and positive powers of c_s, not a lower bound on a. The ordered divisibility preparation at scalar primes likewise works for every fixed positive tag. Replacing the Dpow chain changes only its length and its two final-register consumers, checked by the compiler.

Consequently the divisor 193^(N+k+1) M^(k+1) of |j| remains valid for a=3 and a=4 (indeed this argument works for a>=1). The ordinary comparison and mixed aggregate estimates, which depend on the scalar term noncancellation and successful-slot implication and not on a mass hypothesis, remain

    Bmax² << 1+I^(7/6)+M log(2M), I<=2 Bmax exp(h(gamma)),

where I=|num(gamma-n)| is nonzero for noninteger input. For M>=1, M log(2M)<=2M². Since Bmax>=193^(N+k+1)M^(k+1), the sum 1+M log(2M) is at most 3*193^(-2N)*Bmax². Thus the same uniform absorption works, for each fixed shortened chain, for sufficiently large even N; no inequality k>=32 is required. This recovers log Bmax<=(56/5)h(x)+O(1). The exterior squarefree product divides |j| to power k+1 by the +1 in the depth bound. The [three-pair twist estimate](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c9fe33c3490483b4d0acfad722ebc9e289f5bc2/papers/elliptic_divisibility/twist_height_gap_20261208/README.md) then applies exactly as before. At a=3 its exponent is <2, so use a>=3 for a nontrivial count. This is not a reduction of the amplifier on a circuit asserted to prove global growth.

## 2. Six-coordinate quadratic finite-place gate

Use the unconditional semilocal theorem and coefficient algorithm of [PR #2 comment 7477050814](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7477050814). For any finite nonempty prime set S, its fixed positive coefficients a0,b0,c0,Ns,Cs,Bs give exactly the S-integral projection of

    (1+Ns*x^2)*Y^2 + (Cs+Bs*x^2)*Z^2 = c0*(u^2-a0)*(b0-u^2).

For reproducibility the full deterministic CRT coefficient algorithm is implemented as construct(S) in build-chatelet.mjs. Its correctness uses all-depth Hilbert-symbol exclusion at S and the global Chatelet surface criterion. In brief: at p in S, the right side is always in the unramified nonsquare class; at a pole of x the first coefficient has odd valuation, and the second is a local square. This forbids the norm. At integral x the norm is locally soluble also at 2; at the extra bad primes outside S the norm splits. At the remaining primes all four pairs of quadratic characters of u²-a0 and b0-u² occur by the separable quartic Weil bound; at least one of the two left coefficients has even valuation. At the auxiliary prime q, v_q((Cs+Bs*x²)/(1+Ns*x²))=1, and both values of the unique nonconstant Brauer class occur. Local points and the adjustment at q therefore give a Brauer-Manin point. The classical CTCS80 Theorem B and Remarque 7.4 give an affine rational point, as explained in the corrected [Poonen, sections 3–4](https://math.mit.edu/~poonen/papers/nonsquares.pdf). The primary PDF's Brauer basis and affine/proper equivalence were rechecked. This is not an appeal to a general Hasse principle. See the pinned comment for the detailed dyadic and coefficient-cancellation proof and its independent local checker. No extra arithmetic premise beyond those classical results is needed for this auxiliary surface.

Retain x37=x² already present in the quartic base. Introduce precisely six coordinates u,Y,Z,U,V,W and four quadratic rows

    U=u², V=Y², W=Z²,
    (1+Ns*x37)*V+(Cs+Bs*x37)*W-c0*(U-a0)*(b0-U)=0.

This is exact substitution both ways, without extra denominators or a degree-eight residual. The resulting single quartic is the sum of squares of all residuals; each is quadratic. The same six-register gate replaces the old ten-register native semilocal block at width 86+a+6=92+a. For the joint version retain instead the eleven-register signed-quintic parity gate with K=1,e=0, then append these six coordinates. This gives width 86+a+11+6=103+a. The two independent blocks are rationally realizable on every integer and share only the input and already-fixed x37. No simultaneous approximation on a fiber product is invoked.

The pure parity compression of the preceding README can likewise use the short-chain a=3, giving a width-100 partial receiver with count exponent 112/75; the original compiled width-103 to 107 figures for a=6..10 remain unchanged. The new builder compiles the semilocal-only or joint versions.

## 3. Exact coefficient replay

    node build-chatelet.mjs /path/to/system-semilocal-107.json 20 3 2,3,5,7 semilocal --write
    node build-chatelet.mjs /path/to/system-semilocal-107.json 20 4 2,3,5,7 joint --write

The source is authenticated by the pinned parent Git blob db6f826392d6798c2df26e00bf00bb502c0d563a. The two independent expansion algorithms agree on all 15 fixtures (three prime sets {2}, {3}, {2,3,5,7}; semilocal a=3,6,15, joint a=3,4). The monomial counts for those widths, in order, are 978,987,1014,1043,1046, with respective row counts 79,82,91,87,88. All are degree four, full support, primitive content one, maximum coefficient bits 608 at the N=20 fixture. This N is not certified sufficient. Trial factorization in the CRT routine is a finite coefficient algorithm, not claimed efficient for arbitrarily large S. Neither the finite checks nor the sparse exponent proves finiteness of the remaining false set.

The full inherited arithmetic audit, local checkout verification and global even-depth exclusion remain outstanding. No new defining-variable record is promoted. Credit the variable-bounds chat and Carbon for the parent receiver, the lead's earlier four-variable semilocal construction for the independent gate, and this continuation for the six-register quadratic transfer, shortened-chain argument and simultaneous partial exactness.
