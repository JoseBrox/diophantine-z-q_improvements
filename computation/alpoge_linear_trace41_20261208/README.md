# Linear trace anchor: 41 variables at degree six under Alpöge's

## Statement

Retain the arithmetic hypotheses of the [42-coordinate six-contact sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/29f8d9f85589b8b65b90104cb020d2d3e51b3292/computation/abc_six_contact_sextics_20261208/README.md), including ordinary abc, the fixed-degree Vojta component of the supplied Alpöge bundle, and the original elliptic group, index-height, formal comparison, prime supplier and BB realization inputs. The sum of squares of system-41.json, for every sufficiently large fixed positive integer B=1 mod 8, defines Z in Q. It uses **41 total coordinates and exact degree six**, with integer content one. This is a relative conditional theorem, not an ordinary-abc-only result. The sufficient cutoff can also be chosen by a terminating algorithm assuming the explicit Vojta and effective Mordell/abc components of the full Alpöge bundle, as detailed in Section 5.

## 1. Reduced trace polar divisor

Let t=Tr x(A), where A=[m]R0+T0 is any actual finite difference point, including finite torsion. Work over the fixed K=Q(sqrt(2)) on S=E x E^sigma. We establish, for every fixed eps>0,

    sum_{p: e_p>=3} (e_p-2) log p <= 3 eps h(t)+O_eps(1),    e_p=v_p(den t).

Resolve f=x_1+x_2 on S to a morphism to P^1 on S' by the explicit blowups of the [48-coordinate trace proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2a04d17d30facef13d4ef064b9830d4a5c6c0d7c/computation/alpoge_trace48_20261208/README.md). In addition to its finite-fiber calculation, the polar fiber has reduced support D_infty with simple normal crossings and multiplicities at most two.

Here are the local checks. Away from the simultaneous pole, each original polar divisor is smooth with multiplicity two. At (O,O) use formal geometric parameters u,v with x_1=u^-2,x_2=v^-2. On the first blowup chart v=u w, f=(1+w²)/(u²w²). At w=0 the two polar components u=0,w=0 meet transversely, both with multiplicity two; the other chart handles w=infinity. At each of the two remaining basepoints w=+/-i, use s=(1+w²)/w² as a local parameter: f=s/u². Blow up. In the chart s=u v1 the function is v1/u, with one residual basepoint v1=u=0. In the other chart u=s u1 it is 1/(s u1²), with transverse polar components of multiplicities one and two. Blow up the remaining basepoint of the first chart; the charts v1=u z and u=v1 z' give f=z and f=1/z', respectively. The last exceptional divisor maps isomorphically to P^1; it is not a polar component. All strict polar components meet transversely, with no triple intersections. Thus the reduced polar divisor is SNC over the algebraic closure, and the blowups of Galois-stable closed centers are over K.

The canonical divisor K' pulled back from a nonzero invariant 2-form is effective. By functoriality, h(f^* infinity)=h(t)+O(1). Since the multiplicities of this pullback are at most two, and each component is effective with height bounded below off its support, h(D_infty)>=h(t)/2-O(1). An ample height on the fixed S' is O(1+m²)=O(1+h(t)) on the actual lifted points, by the parent trace-index bound. Apply fixed-degree Vojta with the reduced D_infty and extension degree one over K, choosing its epsilon small enough for the desired eps. Divide relative height/count conventions by [K:Q] as in the actual supplied Inequality definition. At good finite primes the reduced polar support is exactly the support of the pullback of infinity, so its normalized truncated count is at most log rad(den t)+O(1). This gives

    log rad(den t) >= (1/2-eps) h(t)-O(1).

The exceptional locus projects to a proper closed subset of S. Independence modulo torsion over End(E0) of the conjugate generators implies that every infinite coset of the actual cyclic subgroup has full Zariski closure. Classical Mordell–Lang then gives only finitely many exceptional m for each torsion translate. Absorb them into the constant, as in the 48 parent.

The [42-coordinate proof, Section 4](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/29f8d9f85589b8b65b90104cb020d2d3e51b3292/computation/abc_six_contact_sextics_20261208/README.md#4-alpöge-full-denominator-radical-refinement-with-no-new-height-register) already proves, using Vojta on the blowup of (O,O), that the radical of odd-depth trace denominator primes has logarithm <=eps h(t)+O(1). In particular the e_p=1 support has this bound. Exactly,

    sum_{e_p>=3}(e_p-2)log p
      = log den(t)-2 log rad(den t)+sum_{e_p=1} log p.

Combining the two estimates proves the assertion. This controls repeated depths beyond two; a lower bound for the denominator radical alone without the depth-one correction would not suffice.

## 2. Linear trace anchor and exact rational cancellation

Delete x8=h0 (the stored half-trace) from the 42 parent. Keep X2=X² (old index 25). In the parent field notation h,p=h+s+t_pair are affine in retained field coordinates. The deleted row gave h0=Re(hp) and Tsc=2h0=X² Tr x(A). Use the single replacement residual

    M=B+8(X2³+2 Re(hp)+6 X2).

Every term has degree at most three; no new coordinate is used. For X!=0 put r=t+6. Each real abscissa on E or E^sigma is bounded below by -d or -d', whose sum is -6, so r>=0. Hence

    s=X^6+X² r>0, M=B+8s>=B.

Put H=h(M); h(s)<=H+log8. For reduced X=A_1/D and r=C/F>=0, D,F>0, assume r!=0 (if r=0, h(s)=6h(X)). Set g=gcd(D^4,F), l=D^4 F/g and N=A_1^4 F/g+C D^4/g>0. Then s=A_1² N/(D^6 F/g). At a prime dividing D, N can cancel denominator factors only when f=v_p(F)=4d, d=v_p(D)>0. Indeed for unequal depths the lower-valuation summand of X^4+r uniquely dominates and the numerator of that sum is a unit. In the equal-depth case cancellation exponent is at most 6d<=3(f-2) for d>=1. Let g1 be the part of the total cancellation at primes dividing D. At a prime outside D, any cancellation is supported on F and arises solely from A_1², since N is a unit there whenever F has positive depth. Its combined factor g2 divides F/g. Positivity gives A_1²N>=A_1^6 F/g. Thus both the reduced numerator and denominator imply

    h(s)>=6h(X)-log g1,
    log g1<=3 sum_{f>=3}(f-2) log p <=9 eps h(t)+O(1),

because integer translation preserves the denominator of t. The height relation r=s/X²-X^4 gives h(t)<=h(s)+6h(X)+O(1) (use the addition height inequality and t=r-6). Therefore for eps=1/1000,

    h(X)<=gamma H+O(1), gamma=(1+9eps)/(6-54eps)=1009/5946,
    h(t)<=lambda H+O(1), lambda=1+6gamma=2000/991.

The trace-index theorem gives m²=O(1+H). All constants are uniform in B and witnesses. We require no inequality about the archimedean size of trace values, and no new arithmetic point supply.

## 3. Denominator radical of M and strict absorption

Outside 2, at a prime not dividing den(X), a pole of s comes from X²r; its depth is even unless the denominator of r has odd depth. At a prime dividing den(X), the pole depth is at least six unless the terms have equal negative valuations (f=4d). In that case any depth-one pole of M is charged to f>=4. Thus, writing d_M=log rad den(M),

    d_M <= H/2 + (1/2) sum_{f odd>0} log p
                    + (1/2) sum_{f>=4} log p +O(1)
         <= H/2 + (5/4) eps h(t)+O(1)
         <= (498/991) H+O(1).

Here sum_{f>=4} log p <= half of the excess above two, hence <=(3/2)eps h(t)+O(1). At a negative depth >=2 the radical contribution is at most half the denominator height; fixed 2 costs a constant. The same six-contact bound of the 42 parent, delta=1/666, now gives

    (1+delta) R_u >= (3/2-12delta)H-(3/2+delta)d_M-O(1),
    R_u >= (480117/660997)H-O(1).

This proves a consumed prime exists independently of the pole whenever B is sufficiently large, on every nonzero input fiber. At each consumed prime where X is a unit, the unchanged projective pole, square-reciprocal gate and two-linear detector give v_p(m-X)>=2. Discarding all nonunit primes, a false X!=0,m satisfies

    R_u <= (5/2)h(X)+(1/2)log(1+|m|).

The exact difference of coefficients is

    480117/660997-(5/2)*(1009/5946) = 2396389/7931964 >0.

The index bound m²=O(1+H) forces H bounded on all such tuples, contradicting H>=log B for sufficiently large B. X=0 is already integral. No additional rational witness or guard is required.

## 4. Ordered realization and compilation

For X=n!=0 use the parent's true multiplication points U=[n]H_ref, V=[n](H_ref-R0). Their difference is [n]R0 and Tsc is fixed before contact prime selection. The new center M is positive, with M=1 mod8 at two: the parent dyadic lemma gives Tsc in Z_2, and X2=n² integral. At X=0 use the same parent zero chart whose Tsc=-37888/7199 is integral at two; its M=B+8Tsc is positive for sufficiently large fixed B=1 mod8. The twelve contact positions, square-denominator slope and bounded point neighborhoods are prepared in the same order as in the 42 proof. In particular a=M+16 is a nonzero dyadic square, c~36a/z at large slope, selected contact depths are simple, and all foreign primes are controlled by the unchanged normalizer. The actual normalized pole b is positive below one, has square reduced denominator, class seven and even depth at least four over Q_2; invoke BB exactly as in the parent and take its projective lift. This yields all witnesses without restoring the removed half-trace register.

The builder authenticates the 42 parent Git blob 6e084676cfc0bb140c2be8d79bcb8cfa2c8dc73c, deletes x8 and both former height/half-trace rows, and uses the exact six quadratic monomials of Re(hp) in the replacement row. All remaining rows are copied with index renumbering. There are 31 residuals (22 quadratics, 9 cubics), full support 41, and exact degree six, integer content one. Independent triangular and ordered-pair expansion routines agree at B=1,9,65,257: 1142 monomials, maximum coefficient bit length 25. These fixtures are not certified defining. Run node build.mjs /path/to/parent/system-42.json --write.

## 5. Effectivity under the explicit Alpöge components

Use the [effective exceptional-locus algorithm](../../docs/alpoge_effective_exception_loci_20261208.md) with an additional reduced polar divisor on the same trace resolution. Its construction of the explicit Vojta data, modulus, and bounded polynomial exceptional list applies to this fourth fixed SNC divisor. Over K the two factors E,E^sigma are non-isogenous: the squareclass independence of d,d' in K(i) and the sign-changing automorphism of the splitting field force every K-homomorphism to vanish. Consequently every K-defined genus-one exceptional curve with a K-point has a constant projection, and higher-genus curves are effectively bounded by the supplied effective plane Mordell height statement. Non-K-defined geometric curves contribute only their finite intersections with conjugates. Hence the algorithm bounds and enumerates all exceptional actual indices, including for the new polar divisor. This makes the constants in Section 1 effective, with the normalization in the supplied Inequality definition.

The other constants in Sections 2–3 are explicit elementary height inequalities, the effective trace-index comparison and the effective split-form abc contact bound of the same effective-exception note. Apply its Section 5 fixed-anchor algorithm with the displayed positive margin and H lower bound, including the fixed X=0 shift. It produces a specified B=1+2^(2H_*+10) by a terminating coefficient recipe relative to the supplied explicit conjectures. The giant algebraic geometry computations and anchor numeral are not evaluated. This gives a specified member conditional on the explicit Alpöge components, not an effective ordinary-abc-only result.

## 6. Scope and attribution

Credit the earlier elliptic carriers, comparison and BB pole charts, six-contact identity and mixed-cube proof in the pinned parents. The new reduced-polar depth estimate and linear-trace elimination are this continuation. The supplied Lean statements end in sorry, and are assumed under the user-approved Alpöge regime. The inherited arithmetic and full repository/CI review remain outstanding; local git access is blocked by DNS. This does not resolve 9/10 unrestricted variables or a sub-48 quartic.
