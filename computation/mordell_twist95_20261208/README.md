# Ninety-five variables, conditional on a fixed-curve quadratic-discriminant height bound

This is a distinct hypothesis regime, not an unconditional result and not an improvement over the 49-variable ordinary-abc quartic. It uses no ordinary abc hypothesis. It is an application of a small consequence of the user's supplied conjecture statements, rather than an assertion that those statements have been proved. Retain all other arithmetic inputs of the pinned [native quotient circuit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b42f6d449f33595e09585b3d2aeeeedba3c7c648/computation/native_quotient_compression_20261207/README.md), especially the group, local comparison, aggregate and modular height estimates, Gaussian supplier, and native pole realization. The sufficient N remains ineffective.

## 1. Precise new hypothesis and its consequence

For the fixed geometrically integral plane curve

    (g^4-2) w^4 = g^2 (4g^2-9)^2

assume there is a constant A>0 such that h(g)<=A(1+log |disc K|) for all affine points over number fields K of degree at most two. Heights are absolute logarithmic Weil heights. This follows from the Plane component of EffectiveMordell.lean, or the AllDegrees.Mordell component of EffectiveMordellSharp.lean in the supplied bundle, interpreted with its stated absolute height normalization.

Check the required genus: over algebraically closed constants the polynomial is primitive and irreducible over the rational function field in g (at each root of g^4-2, the RHS divided by g^4-2 has valuation -1; invert w and use Eisenstein). Its function field contains eta=g(4g^2-9)/w^2, satisfying eta^2=g^4-2. The remaining extension has degree two and is given by w^2=f=g(4g^2-9)/eta. As proved in [the genus-seven computation](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/papers/elliptic_divisibility/qualitative_mass_and_twist_finiteness_20261207/README.md), f has six simple zeros and six simple poles on the genus-one normalization of eta^2=g^4-2. Riemann-Hurwitz gives genus seven. Thus the fixed degree-eight affine equation satisfies the supplied plane-height conjecture's geometric hypothesis (using its PlaneGenus bridge, if needed).

For actual cyclic source j let d be the signed squarefree representative of f. The field K=Q(sqrt(d)) contains (g,sqrt(f)), and |disc K|<=4|d|, including d=1 with K=Q. The four exterior odd contact supports of f are precisely those in the native quotient proof. For their depth-weighted logarithmic mass L_all(j), log |d|<=L_all(j)+O(1) with a fixed constant for the excluded primes. Since x(W_j)=g^2 and the canonical-height comparison gives h(g)=hat h(P) j^2+O(1), the conjecture proves

    L_all(j)>=c j^2-O(1), c>0.

The bound is uniform over all admitted signs; no uniformity of a point-counting theorem over twists is being substituted for a height bound. In fact only this one fixed-curve quadratic-discriminant assertion is required, not the general effective Mordell conjecture.

## 2. Remove the entire scalar amplifier chain and tag

Use the pinned 102-coordinate source (blob d761324f048c2edcad93eb7d5044e2f1cb3aa630). Delete the six Dpow registers, the tag_product register and their seven defining rows. Replace the three rows by the following quadratic equations, with C=193^N:

    C^2 x_c Z_c = x_j,
    C^2 x_j Z_j = c_s x_h,
    growth_T * growth_F = g_c.

All other rows are unchanged. In the first two equations x_i=g_i^2 are the already stored registers, and Z_c,Z_j are Z_ab,Z_jh of the compiler. The final row now implements T=gc/G rather than gc/(G+D^k), where G=f+1/f (growth_F). Thus the growth pole is exactly b0=7G^3/gc^2. The scalar term is still

    S=1+T_h^2+c_s(Z_c^2+Z_j^2), x_h T_h=c_s.

At every consumed scalar prime the pinned mask/gate gives e>=delta>0 odd, v(c_s)=-e, and the successful slot forces v(S)>-delta/2. For a_i=-v(g_i), the four term valuations are now

    0, -2e+4a_h, -e-4v(C)+4(a_c-a_j),
                  -3e-4v(C)+4(a_j-a_h).

They are pairwise distinct modulo four. Thus each is >-delta/2, a_h>0, and both successive depth differences are >=v(C)+1. The good-prime isometric logarithm cancels the entry depth exactly as in the pinned proof. With M the fixed-exterior scalar radical (193 kept separate), this gives

    193^(N+1) M | |j|.

The same ordinary-prime mask/parity and comparison proof is preserved: removing the even power of D does not change the odd residues modulo four at consumed places. The zero strata of the ordinary norm link lift as before without dividing by the scalar term. The ordinary comparison and aggregate height calculation, as made explicit in the [short-chain transfer](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1cdb8155cb3e49d925fbeb56b27453ae0324cb7/papers/elliptic_divisibility/quintic_parity_20261208/chatelet.md), yields on a false comparison

    Bmax^2 << 1+I^(7/6)+M log(2M),
    I<=2 Bmax exp(h(gamma)),  h(gamma)<<1+M log(2M).

Here gamma is the unchanged degree-eight input comparison tag of the original base and I=|num(gamma-n)|. All constants are uniform in N. The last bound is the retained modular estimate, not the new conjecture. For sufficiently large fixed N, use Bmax>=193^(N+1)M and 1+M log(2M)<=3 M^2 to absorb the latter term. Then log Bmax<<1+h(gamma)<<1+M log(2M), uniformly. This shows why even the power-one scalar tag can be deleted in this stronger mass regime.

The growth block: at each of the four odd contact types v(G)=-b with b the positive depth; v(7G^3)=-3b outside the fixed exceptions. The unchanged projective pole parity forces -v(gc)>3b/2. The pinned local comparison of [2]W_j or W_j-epsilon P with W_c therefore gives v_p(c)>b/2. Summing yields log Bmax>=L_all(j)/2. Section 1 implies log Bmax>=c' j^2-O(1). Since j^2>=193^(2N+2) M^2, this contradicts the preceding uniform upper bound for sufficiently large N. Thus gamma=n is integral, and the pinned integrality-reflecting input tag gives X in Z.

## 3. Integer completeness

Use the original ordered witness preparation: for integer X fix the scalar, then choose the rational cyclic points h,j,c at required finite and real places before choosing the ordinary contact slope. The shortened scalar conditions are enforced by sufficiently deep successive formal points; they require no new approximation. At the small-weight boxes the scalar terms remain powers one and three of c_s times fixed rational values, so the original suppression works without D. For the extra growth pole choose j as in the quotient-compressed parent, making f and hence G positive and G a dyadic square. This choice precedes c. Since gc can be made arbitrarily large positively near the real identity and arbitrarily deep at the fixed finite places, the actual b0=7G^3/gc^2 is in (0,1), has square denominator, dyadic class seven and depth at least four. The same native-pole theorem and projective lift apply at this b0, with T=gc/G. Thus the modified three rows do not introduce a prescribed-fiber rational-point problem. All parent zero and fixed-place cases are retained.

## 4. Replay

The full 95-coordinate table has 79 quadratic residuals. Execute

    node build.mjs /path/to/pinned/system-102.json --write

Both independent exact coefficient expansions agreed at N=2,20,40: 979 monomials, degree exactly four, primitive content one and full coordinate support. Maximum coefficient bit lengths 165,608,1215. None is claimed a sufficiently large defining specialization. No abc assumption enters the new quantitative mass proof; the explicit additional conjectural hypothesis is section 1. This is a relative conditional transfer, not an independent proof of the underlying arithmetic suppliers. Credit Carbon and the variable-bounds chat for the mixed-base and contact architecture; the new fixed-curve hypothesis and chain deletion are the lead continuation.
