# Alpöge-conditional trace compression: 48-variable quartic and 46-variable sextic

## Hypotheses and statement

Assume ordinary rational abc, the fixed-degree **VojtaBothDegrees** component of the supplied `VojtaConjecture.lean` (statements_only.tar.gz, SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796), and the unchanged elliptic, formal comparison, trace-index, Gaussian prime supplier and BB-native pole inputs of the pinned [49-coordinate quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md) or [47-coordinate sextic](../abc_sextic47_20261208/README.md). Classical Mordell–Lang over characteristic zero is used below. These are assumptions in the **conditional on Alpöge's** regime, not assertions that the supplied Lean theorem (which ends in sorry) has been certified. Only the usual fixed-degree inequality of VojtaBothDegrees is needed; no use of its more ambitious explicit constants.

There is a positive fixed integer r, and for every sufficiently large fixed positive B=1 mod 8 the displayed coefficient recipes define Z in Q with **48 coordinates at exact degree 4** or **46 coordinates at exact degree 6**, respectively. The r and B choices precede all input and witness choices; the sufficiently large B remains ineffective. In particular these improve both of the degree-restricted records under the full supplied conjecture package. They do not prove the same variable counts under ordinary abc alone.

## 1. Vojta gives almost squarefree trace numerators

Use the parent curve E over K=Q(sqrt(2)), generator R0 and full rational two-torsion group, so every point A=[m]R0+T0. Write t=Tr_{K/Q} x(A), including all finite torsion. We prove that some fixed positive integer r has, for every fixed eps>0,

    log rad(a²+r² b²) >= 2 h(t)-eps h(t)-O_eps(1),    t=a/b, gcd(a,b)=1, b>0.  (1)

Here rad is the ordinary unsigned squarefree radical. The constant is independent of m and the torsion choice. The statement concerns the numerator of a positive rational quadratic in the **actual trace**, not an arbitrary rational argument (for which it would be false).

Work over a fixed number field k containing K and i, and enlarge it for the pointed scaling isomorphisms to E0:Y²=X³-X used in the [weighted trace theorem](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/05230fa293afd4574184a4904df90e7a289fb33b/papers/trace_heights/weighted_trace_20261114_v27.tex). On the abelian surface S=E x E^sigma the rational function f=x_1+x_2 has value t at P_m=(A,A^sigma). Its rational map to P¹ is defined at every pair with both coordinates finite. Resolve the map by a finite sequence of point blowups over k, pi:S'→S and f':S'→P¹, with pi an isomorphism over the domain where f is already a morphism. Smoothness of S and resolution of a pencil on a smooth surface in characteristic zero give a smooth projective S'. The pullback of a nonzero invariant 2-form has effective canonical divisor K' (each blowup adds an effective discrepancy); hence h_K' is bounded below away from its support. The lifted points P'_m are well-defined for all finite A.

By generic smoothness and properness only finitely many geometric fibers of f' are not smooth. In fact r=1 is admissible, as verified below; equivalently one may choose any positive integer r for which both i*r and -i*r are smooth values. The union D=f'^*([ir]+[-ir]) is a reduced normal crossings divisor: the two fibers are disjoint and individually smooth, including after geometric base change. A fixed ample divisor L on S' has height h_L(P'_m)=O(1+m²). Indeed the inverse lift on the domain is a fixed rational map, evaluated in finitely many projective charts; the standard height upper bound for evaluation of fixed rational maps bounds this by O(1+h(P_m)); the canonical height comparison on the elliptic factors gives O(1+m²). The parent trace-index bound (and the finite torsion cases) gives m²=O(1+h(t)). Thus h_L(P'_m)=O(1+h(t)).

Apply the fixed-degree component of the supplied Vojta statement over k to this smooth proper surface, canonical K', SNC D and big L with extension degree bound 1 (the P'_m are k-rational). Use a sufficiently small positive epsilon in its inequality, fixed once the desired eps in (1) is chosen. Its exceptional set Z is a proper closed subset of S'. On the complement, discriminant of the fixed field contributes a constant and

    N_D^(1)(P'_m) >= h_D(P'_m)+h_K'(P'_m)-epsilon h_L(P'_m)-O(1)
                  >= (2-eps)h(t)-O_eps(1).

The normalization divides the finite-place sums by [k:Q], as in the actual supplied Lean VojtaBothDegrees statement. For the Weil functions choose pullbacks of the two point divisors on P¹. Outside a fixed finite set of rational primes (containing ramified and coefficient primes and primes dividing 2r), the two roots are distinct integral units and, for reduced rational t=a/b, a positive local contribution occurs only at a prime dividing a²+r²b²; at a denominator prime neither contact occurs. For each p the truncated contribution over places of k is at most sum_{w|p} log Norm(w)/[k:Q] <= log p, even when p splits and different roots occur at different places. The omitted fixed primes cost only a constant (use S empty or the fixed bad places). Functoriality of Weil heights gives h_D=2h(t)+O(1). This proves (1) outside Z.

To remove the exceptional set **without adding a polynomial guard or coordinate**, observe that pi(Z) is proper closed in S (proper map, dimension of Z≤1, S dimension 2). For each fixed torsion pair, P_m runs through a translate of the cyclic subgroup generated by (R0,R0^sigma). It is Zariski dense even after restriction to a nonzero arithmetic progression: the two conjugate generators become End(E0)-independent modulo torsion by the weighted trace theorem, so no proper abelian subvariety can contain a nonzero multiple of that pair. By classical Mordell–Lang for a finitely generated subgroup of an abelian variety, the intersection with any proper closed subvariety is finite; otherwise an infinite coset of a subgroup of the cyclic group would have full Zariski closure. There are finitely many torsion choices. Thus only finitely many m are exceptional. Increase the constant in (1) to cover these and all finite torsion. This argument uses a fixed trace map and a fixed field; it does not assert that the exceptional locus for a moving family of surfaces is uniformly empty.

**Explicit regular fibers (including r=1).** Away from the poles of x_1 and x_2, a critical point of f requires both differentials dx_1 and dx_2 to vanish. Their finite branch values are the three abscissas of the 2-torsion points of the respective short Weierstrass curves, all real. Their sums are real. At a simultaneous pole, over geometric formal local coordinates u,v with x_1=u^(-2), x_2=v^(-2) (units have formal square roots in characteristic zero), the pencil is [u²+v²:u²v²]. Blowing up, in the chart v=u w, gives [1+w²:u²w²]. The only residual basepoints are w=+/-i. At either, use the regular coordinate s=(1+w²)/w², giving [s:u²]. Two successive blowups resolve this: the chart s=u v1 gives [v1:u], then v1=u z gives [z:1]. The other charts have no residual basepoint; the last exceptional maps isomorphically to P¹, earlier exceptional components map to infinity. In the finite chart the map is projection to z and is smooth along that exceptional. Away from the simultaneous poles, a single pole maps to infinity. Thus every nonreal finite fiber on this resolution is smooth. This verifies r=1,2,7 (indeed all positive integers r) in the theorem; the stored coefficient fixtures still do not certify a sufficient B.

## 2. A sharper height anchor and denominator budget

Take q=r², t as above, and let the existing stored half trace satisfy Tsc=2*h0=X²*t. Replace the old height anchor by

    s = q X⁴+Tsc² = X⁴(t²+q),     M=B+8s.

For X=0 the projection is already integral. For X!=0, write X=A/D reduced, D>0, N=a²+q b² positive, with gcd(N,b)=1. Put C=log|A|, L0=log D, Ht=h(t), Hs=h(s), H=h(M). From (1) and log N=2Ht+O(1),

    log N - log rad(N) <= eps Ht+O(1).

The reduced fraction s has numerator A⁴ N/(g1 g2) and denominator D⁴ b²/(g1 g2), where g1=gcd(D⁴,N), g2=gcd(A⁴,b²); the cancellations are disjoint by coprimality. Since each prime in g1 contributes at most one radical factor plus the multiplicity excess of N,

    log g1 <= L0+eps Ht+O(1),   log g2 <= min(4C,2log b).

Therefore

    Hs >= 3 L0-eps Ht-O(1),
    Hs >= 4 C-L0-eps Ht-O(1),   (use N>=b²)
    Hs >= (2-eps)Ht-L0-O(1).     (use g2<=|A|⁴)

For 0<eps<1, eliminating Ht gives both L0 and C bounded above by Hs/(3-2eps)+O(1). Explicitly L0 <= (Hs+eps(Hs+L0)/(2-eps))/3+O(1); substitution into the second inequality gives the same coefficient for C. Take eps=1/10:

    h(X) <= (5/14) Hs+O(1) <= (5/14) H+O(1),
    Ht=O(1+H),  m²=O(1+H).

Since s>0, multiplication by 8 and addition of positive B cost at most log8 in the reverse height inequality h(s)<=h(M)+log8: the reduced denominator cancellation in multiplication by 8 divides 8, and adding B increases the positive numerator. In particular H>=log B, uniformly in B and all rational witnesses.

The old contact denominator estimate remains valid: outside primes dividing 2 or den(X), a pole of M is a pole of Tsc², hence has even depth. Thus d_M<= H/2+h(X)/2+O(1). The pinned denominator-sensitive contact argument is otherwise unchanged (same 8-by-8 contacts and scalar c), yielding R_u>=347H/200-3h(X)/4-O(1). The positive coefficient ensures a consumed prime independently of the pole for sufficiently large B. At unit X both original detectors give v_p(m-X)>=2. Discarding all nonunit input primes costs at most 2h(X). For X!=0,m,

    R_u <= (5/2)h(X)+(1/2)log(1+|m|).

The resulting strict absorption margin is

    347/200 - (13/4)*(5/14) = 201/350 >0.

The index bound m²=O(1+H) forces H bounded on all nonintegral fibers independently of B, contradicting H>=log B. Both soundness arguments are complete relative to the stated assumptions.

## 3. Literal variable elimination and completeness

In the 49 parent delete x28=X4, and in the 47 parent delete x26=X4. The retained x27 or x25 is X2=X². Delete height.betaFourth. In joint.scale.0 replace its linear X4 term by X2² (quadratic), recovering exactly the same point chart. In height.M replace -8 X4² by -8 q X2². Its other term is -32 h0². No other consumer of X4 exists. All point, detector, reciprocal or square-reciprocal normalizer, contact and projective pole rows are copied literally with index renumbering. Thus one coordinate and one residual disappear, and no new cubic is introduced. The 48 construction has 38 quadrics; the 46 construction has 33 quadrics and 3 cubics.

For each integer X=m, the old true multiplication family has U−V=[m]R0, so t and Tsc are fixed before contact prime selection as before. M remains positive. The 8-by-8 asymmetric contacts have leading c~4z^(-4), independent of the value or squareclass of M; the fixed local preparation and real positive infinity remain valid. All good-slot and foreign-prime calculations of the corresponding parent apply, since only M changed, not the physical tests or their weight. Apply the same BB theorem to the actual normalized pole after the point and contact choices, with its checked class-seven, square-denominator, positive-real and depth hypotheses. For X=0 take the parent's explicit zero fiber and M=B. There is no new rational-point realization requirement.

## 4. Replay and provenance

The deterministic builder authenticates the two parent Git blobs, rejects unaccounted consumers of X4, and verifies each expansion twice by independent triangular-pair and full ordered-pair coefficient arithmetic. Executed 18 fixtures (width 48/46, r=1,2,7, B=1,9,65): degree 4/6, full support, 1027/1125 monomials, content one by coefficient of X⁴, maximum coefficient length 33 bits at these fixtures. No fixture is certified defining. Example command:

    node build.mjs /path/to/parent/quadrics.json 7 --write

The proof depends on the fixed-degree Vojta hypothesis; it does not establish that hypothesis from the bundle's other statements, nor claim a Lean kernel check. The new Vojta–Mordell–Lang application, rational denominator cancellation and register removal are project lead work, using the previous shared elliptic and pole architectures (original attributions retained). Full checkout verification and independent arithmetic audit remain outstanding; direct git DNS access failed. No ordinary-abc-only quartic improvement or 9/10-variable claim follows from this transfer.
