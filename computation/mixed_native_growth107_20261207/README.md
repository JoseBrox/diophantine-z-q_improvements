# A native pole charges every odd-depth contact, with 104–107 coordinates

Date: 2026-12-07. **Conditional families only; neither master target is established.** This is a separate research branch based on e5f487d52362004a8e08d50c88d489b663c5bc78, whose original mixed_growth107_20261207/system.json has blob 31b9e4f5ce231233801f4a1cd7fd608417ed854c. Credit Carbon for the mixed-carrier architecture, the previous scalar-tag amplifier and two register compressions for the base, and the [combined contact checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/commit/0427ea53f0b4e79e794fc5f1b3d7e7b2c8c3517e) for the four disjoint source supports. The latter used three quaternion tests and consequently missed some residue classes. Here a single projective native pole replaces all three tests. Retain all the parent's rational-carrier, quadratic-field carrier, ordinary comparison, height, prime-supplier and native-pole inputs.

## 1. Complete row recipe and counts

Use the parent notations: x_i=g_i^2, eta_i^2=x_i^2-2, W_i=(x_i,g_i eta_i)=[i]P, P=(9/4,-21/8), i=h,j,c, with nonzero integer indices. D=F+1/F is the parent scalar (not the growth scalar), C=193^N, N positive even. In the scalar tags store D^2,D^4,...,D^(2^a) with a=6,7,8,9. Use

    x_h T_h = c_s,
    C^2 x_c Z_c = D^(2^a) x_j,
    tag = c_s D^(2^a),
    C^2 x_j Z_j = tag x_h,
    Zsum = Z_c^2+Z_j^2,
    S = 1+T_h^2+c_s Zsum.

Compress the ordinary norm link by n0=Worda^2-2 Wordb^2, n1=S n0, (ordinaryS-rawinv)n1=2 u_o^2 Worda. Any such witness lifts to the old ordinary trace equations by Psi=S Word, n=S^2 n0, without dividing even if S or Word vanishes. Conversely canonical integer witnesses have S nonzero (at a prepared scalar place it is 1 modulo p), so divide the old equation by S to obtain the new one. These are precisely the two earlier register savings. All ordinary residuals except this norm link are retained.

Remove the 13 original quaternion growth registers and their seven rows. Instead introduce five growth registers Y,H,G,G2,R and seven projective pole registers P0,Z0,p0,q0,X0,U0,V0:

    Y = g_j eta_j,
    H = Y(4 x_j-9),
    H G = H^2+1,
    G2 = G^2,
    R = G2 G,
    R P0 = 7 p0^2,
    R Z0 = 7 q0^2,
    X0 = 1-P0 Z0,
    U0 V0 = g_c^2-7R,
    (X0+P0-Z0) U0 = (X0-P0+Z0) V0.

Every residual is quadratic. In particular H G=H^2+1 excludes H=0 without an inverse register and then G,R are nonzero. The parent x_j/g_j and eta_j relations exclude g_j=0, eta_j=0, and H nonzero also excludes j=+/-1. The distinguished input remains x1; no elliptic index is a rational variable. Count: 94 old base coordinates, minus two compressions, plus a-6 power registers, plus 12 growth registers, giving 98+a. There are 82+a quadratic residuals. The literal polynomial is the sum of their squares, with the exact integral normalizations and coefficient powers of C specified by build.mjs. No additional quantifier or choice of a prime occurs in the coefficient recipe.

## 2. Soundness of the entire growth block

Use the projective pole lemma from [projective_native_20261206](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/pole_parameters/projective_native_20261206/README.md), with argument 7R/g_c^2. The needed direction has a direct proof. If v_p(7R) is odd, the first two pole rows give v_p(P0),v_p(Z0) odd or infinite, so 1+P0 and 1-P0 have equal finite valuation, as do 1+Z0 and 1-Z0. The final row factors into (1+P0)(1-Z0)U0=(1-P0)(1+Z0)V0. If 2v_p(g_c)>v_p(7R), the UV row has finite odd valuation, whereas the factored row forces equal valuations of the two nonzero factors U0,V0. This is impossible; equality of 2v_p(g_c) and v_p(7R) is also impossible by parity. Thus 2v_p(g_c)<v_p(7R), including all exceptional projective fibers. No rational division by any of the projective coordinates is needed in this direction.

Write d=4x_j-9. Outside the parent's fixed exceptions and {2,3,7}, define four pairwise disjoint supports: negative odd valuation of g_j; positive odd valuation of g_j; positive odd valuation of eta_j; positive odd valuation of d. For each write b>0 for the absolute depth of that contact. On the first support v(g_j)=-b, v(eta_j)=v(d)=-2b, so v(H)=-5b. On the other three supports exactly one of g_j,eta_j,d has positive valuation b, the other two are units. Indeed x_j=0, x_j^2=2 and x_j=9/4 are distinct roots/contacts in the indicated residue characteristics. Thus v(H)=b on these three supports. Since G=H+1/H, the two valuations are distinct at every one of these places and v(R)=-15b or -3b respectively, in particular odd. This charges **every** prime in each support, with no quadratic residue-character restriction. The projective lemma implies target formal depth a_c=-v(g_c)>15b/2 or >3b/2 respectively.

On the first three supports [2]W_j has formal depth b, by unit doubling on the formal group in the first case, and by the duplication formula x(2W_j)=((3x_j^2-2)/(2g_j eta_j))^2-2x_j at the simple two-torsion reductions in the next two. Thus v_p(c)-v_p(j)=a_c-b, by the isometric formal logarithm on [2]W_j and [2]W_c. For the translated support W_j reduces to epsilon P for a unique epsilon in {+1,-1}; the chord formula for W_j-epsilon P gives depth b, since the slope numerator is a unit (p not 2,3,7) and the denominator has depth b. Compare the logarithm on that point with W_c to get v_p(c)-v_p(j-epsilon)=a_c-b. In all four cases the common entry depth cancels on the cyclic preimage of the formal subgroup, and v_p(c)>=b/2. More precisely the lower bounds on the index difference are (13b+1)/2 and (b+1)/2. In particular this argument does not assume entry depth one or a bound on the reduction order. The sign of either root of the source abscissa is irrelevant; all four depths depend only on the absolute source index.

Let L_all(j) be the sum of b log p over these disjoint supports, outside the fixed exceptions. Then log B >= log |c| >= (1/2)L_all(j), with B the parent's maximum index. This dominates the former signed/ordinate/translated *unweighted* supports (and controls their fixed weighted versions up to constants), now including completely split primes. Even depths are still not controlled.

## 3. Scalar transfer and conditional endpoint

At consumed scalar places the retained masks and ordinary/projective gate give odd e>=delta>0, v(c_s)=-e, odd mu=v(F) nonzero and v(D)=-|mu|. For k=v(C)+2^(a-1)|mu| and a_i=-v(g_i), the four scalar term valuations are

    0, -2e+4a_h, -e-4k+4(a_c-a_j), -3e-4k+4(a_j-a_h).

They are pairwise distinct modulo four. The successful-slot bound v(S)>-delta/2 applies to every term, so a_h>0 and both successive depth differences are >=k+1. As in the previous signed amplifier, entry-depth cancellation gives, with A=2^(a-1)+1 and M the exterior scalar radical,

    193^(N+A) M^A divides |j| and |c|/gcd(|c|,|j|).

The zero strata of the new ordinary norm row lift to the old predicate; the consumed places never have vanishing factors by the parent valuation proof. The old false-comparison upper bound log B<=K(1+M log(2M)) continues to hold with K independent of N, on the inherited height and ordinary comparison premises, since A>=33. The old small-weight boxes still suppress the scalar (the two odd terms have first and third powers of c_s, respectively). Thus it is sufficient that

    L_all(j) >= kappa |j|^theta  (uniformly for sufficiently large |j|),
    kappa>0, theta>1/A.

Indeed (1/2)L_all(j) >= (kappa/2)193^((N+A)theta) M^(A theta), which exceeds the false-comparison bound for all M>=1 once N is sufficiently large even. It is enough to have this lower bound on scalar-admissible indices. No such theorem or effective N is established. The exact bounds are:

| width | rows | A | sufficient theta |
|---:|---:|---:|---:|
| 104 | 88 | 33 | >1/33 |
| 105 | 89 | 65 | >1/65 |
| 106 | 90 | 129 | >1/129 |
| 107 | 91 | 257 | >1/257 |

In particular the 106-wide circuit covers all four odd-depth supports and attains the previous 107-wide separate 129-power anchor with no residue restrictions. The 107-wide circuit simultaneously reaches a 257-power anchor. Neither result proves the mass bound.

## 4. Integer projection: real and dyadic preparation

The new growth-pole witness must be constructed at the actual source and target, not on unrelated rational fibers. Start with the parent's canonical integer label and prepare h. Take a nonzero j0 multiple of h satisfying all the relative scalar depth requirements for j, and also lying in the dyadic formal subgroup of depth at least four. This is possible by divisibility (8P already has depth four; further multiples can be used). All later integer multiples retain the required finite depths. The integral formal logarithm at 2 has t/log(t) in 1+8 Z_2 for t of depth at least four: each higher term after division by t has valuation at least (n-1)v(t)-v_2(n)>=3, using the integral invariant differential. Choose a power of 2 multiplying j0 so the new depth is even, and then an odd multiplier in the appropriate residue class modulo 8 so that t=-x_j/y_j has squareclass -1 in Q_2. This is possible because the logarithm multiplies exactly by the integer multiplier, and its unit runs over all odd residues modulo eight. Restricting the multiplier to this progression retains all earlier finite conditions.

Over R, the non-torsion multiples of this prepared point are dense on the identity circle (if necessary first double j0; this is part of the divisible preparation). The same holds for any fixed congruence progression of multipliers, by irrational circle rotation. Choose W_j near the real identity with y_j>0 and x_j>9/4, so H>0 and R>0. This uses the freedom of the rational carrier before the ordinary slopes are chosen; there is no real upper bound on the aggregate, whose real shift is always <=-17. Fix this j.

For the dyadic squareclass note that

    H=y_j(4x_j-9)=(-1/t) (2x_j)^2 (1-9/(4x_j)).

Since v_2(t)=even a0>=4 and v_2(x_j)=-2a0, the last factor is 1 modulo 8 and H has the squareclass of -1/t, hence is a square in Q_2. Also v_2(H)=2-5a0 is negative even. Consequently G=H(1+1/H^2) and R=G^3 are also dyadic squares. This proof includes the sign of the real ordinate independently of the chosen local squareclass.

Choose W_c as a sufficiently divisible multiple of the fixed W_j, deep at every prime with odd v_p(7R), at 2, and all old finite preparation places including the scalar and aggregate requirements. This is a finite list since R is already fixed. Also choose W_c arbitrarily near the real identity along this divisible progression. Then b0=7R/g_c^2 satisfies 0<b0<1, has square reduced denominator (all odd valuations of b0 are positive), has class 7 over Q_2 and v_2(b0)>=4. The parent comparison base permits these extra preparations: the aggregate is fixed only after c, its real shift has the required sign independently of its magnitude, and the ordinary slope supplier is chosen afterwards.

Apply the native pole lemma at precisely b0. The primary source [Glazer v22, lines 181–236](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236) was read in this run: its converse requires exactly the four checked hypotheses and uses Bhargava–Burungale Theorem 2.3 for the mutual quadratic-residue congruent-number pair (or direct witnesses if 1-b0 is square). We retain this input rather than claim a new proof of BB. In the native variables (e,p,u,v,q), e is nonzero because b0 is nonsquare; take e>0 and u,v>0 by the sign involutions since uv=e(1-b0)>0. Then all denominators in the projective forward map are nonzero: P0=(1-e)/(1+e), Z0=(u-v)/(u+v), p0=Rp/(g_c(1+e)), q0=Rq/(g_c(u+v)), U0=g_c u, V0=g_c v/e, X0=1-P0 Z0. Direct substitution gives the ten growth rows, including p=q=0 if that witness occurs. Complete the old scalar masks and ordinary prime supplier in the original order; they use only the already fixed aggregate and point data. This proves integer projection relative to the retained comparison and native realization premises; no independence or weak approximation on the growth surface is asserted.

## 5. Coefficient specification and verification

Run `node computation/mixed_native_growth107_20261207/build.mjs 20 9 --write` (last integer argument a in 6..9; omit --write to compute the census only). The script checks the Git blob of the parent, rejects any unaccounted use of a deleted coordinate, and generates the complete integer row table. Two exact coefficient expansions (triangular pairs and full ordered pairs on exponent vectors) were executed for all four widths. The N=20 fixtures are:

| width | rows | monomials | coefficient bits |
|---:|---:|---:|---:|
|104|88|1005|608|
|105|89|1008|608|
|106|90|1011|608|
|107|91|1014|608|

All have degree four, full coordinate support, x1^4 coefficient one and content one. These are algebraic fixtures, not specified defining members. The separate standard-library checker uses exact Fraction elliptic arithmetic and valuation-boundary tests; it checked 12,383 prime/index profiles, finding 192 denominator, 52 numerator, 80 ordinate and 363 translated odd contacts, 5,982 growth-depth boundary checks, all four dyadic unit residues at depth four, and 1,896,960 scalar-boundary profiles. Finite tests are not the proof of the global mass condition. The full inherited arithmetic audit, global mass theorem and effective threshold remain outstanding, as do full repository verification and document rebuilding. No main record was changed; the new results are conditional research packages only.
