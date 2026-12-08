# Six contacts and eliminated projective product: 43 ordinary-abc / 42 Alpöge sextic variables

**Theorem.** Under exactly the arithmetic hypotheses of the pinned [47-coordinate ordinary-abc sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/5d0c1cdd0dd066c5d9106d617cee59565241e32a/computation/abc_sextic47_20261208/README.md), for every sufficiently large fixed positive integer B=1 mod 8 the sum of squares of system-43.json defines Z in Q. It has **43 total variables, exact degree six**, and content one. Under the additional fixed-degree Vojta hypothesis of the owner-approved [Alpöge regime](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2a04d17d30facef13d4ef064b9830d4a5c6c0d7c/docs/alpoge_regime_20261208.md), system-42.json gives **42 total variables, exact degree six**, for sufficiently large fixed B=1 mod 8. The latter uses the pinned [trace-compressed 46-coordinate sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2a04d17d30facef13d4ef064b9830d4a5c6c0d7c/computation/alpoge_trace48_20261208/README.md), with r=1. These are complete relative transfers, not reductions of the 11-variable unrestricted minimum or the quartic records. Sufficient cutoffs are initially ineffective; the explicit-constant question is separate.

## 1. Four contact coordinates and removal of the projective product

Keep the reference, scaled secant, point-chart, comparison, norm and square-reciprocal gate rows of the two respective sextic parents. Delete their seven contact registers (replace by four) and their projective L0 register (one fewer), without changing the physical pole. Use the same height-center register M and a=M+16; take

    x=a-z, y=a+z,
    P_x=x³-7x, P_y=y³-7y,
    G(t)=(t²-1)(t²-4)(t²-9)=(t³-7t)²-36,
    A=P_x²-36, H_c=P_y²-36,
    F=A/H_c,
    c=3(H_c/A-1+3/H_c), u=1/c.

The four stored coordinates are z,P_x,P_y,F. Their four literal residuals are

    P_x=x³-7x, P_y=y³-7y,
    F H_c=A,
    A=3u(H_c-A+3F).

Every row has degree at most three. On all fibers with M>0, H_c=0 forces A=0 by the third row, impossible since the roots are in [-3,3] and x+y>32. If A=0 then F=0 and the fourth row forces H_c=0 since u!=0. Thus H_c,A,F are nonzero and the formulas hold exactly. Conversely each allowed physical tuple has the indicated unique lift; the unit row cu=1 guards c. The fourth row excludes a zero numerator of c, as required.

In the 47/46 parents substitute L0=1-P0 Z0 directly into the projective ratio row:

    (1-P0 Z0)(U0-V0)+(P0-Z0)(U0+V0)=0.

This is cubic, and its exact polynomial zero set has the original lift by L0=1-P0Z0, even when p0 or q0 is zero. Keep RP0=p0², RZ0=q0², U0V0=t0²-R with R=7c. The original pole soundness proof uses the factored ratio row and is entirely unchanged.

The old 47 system loses 3 contact coordinates and 1 projective coordinate; the new ordinary height row below uses only existing coordinates. The old 46 system loses the same 4 coordinates, retaining the existing Vojta-compressed height row. Counts are 43 and 42.

## 2. The same six-contact radical estimate at arbitrary slopes

The physical contact function is exactly that of [symmetric_six_degree](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/05230fa293afd4574184a4904df90e7a289fb33b/papers/conditional_few_variables/six_test_sum_20261125/symmetric_six_degree.md). That proof uses only M>0 and x+y=2(M+16), not the preceding height anchor. In the notation H=h(M), d_M=log rad(den(M)), R_u=log r^+_{odd,S}(u), with contact epsilon=1/1000 and delta=1/666, it gives

    (1+delta) R_u >= (3/2-12delta)H-(3/2+delta)d_M-O(1).

In detail the two intermediate bounds are (1) R_u>=3/2(H-d_M)-3epsilon/2*(h(x)+h(y))-O(1) from the simple-minus-opposite-multiple estimates, and (2) R_u>=(1-epsilon)(h(x)+h(y))-12H-d_M-O(1) using the thirteen collision translates 2M+32+k, -6<=k<=6. Substituting (2) into (1) yields the stated inequality. The fixed exclusion set includes 2,3,7 and the original good-prime exclusions. None of the constants depends on B or any witness.

At every consumed prime with X a unit, retain the exact two-linear-reciprocal detector and square-reciprocal normalizer of the 47-parent. Its factored projective pole implies v(t0)<-mu/2 where mu=v(u)>0 odd, the normalizer selects a slot v(W)>-3mu/4, and the detector's unit-input noncancellation proof gives v_p(m-X)>=2. Here m is the free label of the finite difference A_point=U-V; the pair chart for X!=0 gives Tsc=2h0=X² Tr x(A_point). No local assertion is required at nonunit X. If X!=0,m,

    R_u <= (5/2)h(X)+(1/2)log(1+|m|).

The lower height bounds in sections 3 and 4 separately ensure that a consumed prime exists for sufficiently large fixed B, independently of the pole, so this argument does not assume the property it is to prove.

## 3. Ordinary abc: a positive mixed twelfth-power/cube anchor

Keep X2=X², X4=X2² and h0=Re(h*p) as in the 47 parent. Change only height.M to

    Y=Tsc+6X²=2h0+6 X2,
    s=X^12+Y³,
    M=B+8s = B+8 X4³+8(2h0+6X2)³.

This is cubic with no new coordinate. For every X!=0 the pair chart recovers the finite difference point A_point on the real quadratic curve E, and its abscissas in the two real embeddings are >=-d and >=-d', where d=3-sqrt(2), d'=3+sqrt(2) and d+d'=6. Thus Y=X²(Tr x(A_point)+6)>=0, including torsion. Consequently s>0, M>=B, H>=log B and h(s)<=H+log8. The X=0 input is already integral, so no positivity of Y or M is necessary for soundness on that fiber.

We prove the required mixed-power bound from ordinary rational abc, extending the signed-square argument of v58. Fix kappa=1001/1000 and abc constant K. For X=A_1/D and Y=B_1/E in lowest terms, D,E>0, X,Y nonzero (Y=0 gives h(s)=12h(X)), write s=C/F_1>0 reduced. Let l=lcm(D^4,E), M_1=l/D^4, N_1=l/E. The cleared positive identity is

    A_1^12 M_1³ + B_1³ N_1³ = C l³/F_1.

The gcd g of its first two summands is a cube G_1³ (they are cubes), and gcd(g,l)=1 since at each p|l at least one summand is a unit. Thus g|C, G_1|B_1 and M_1³|F_1 (at p|M_1 the Y³ term uniquely dominates the pole, with depth 3v(E)). After division by g these are a coprime positive abc triple. Put T=C l³/F_1, H_0=(T/M_1³)^(1/12), R_0=max(1,(F_1/C)^(1/12)). The two summands and the identity give

    |A_1|<=H_0, |B_1|<=H_0^4 M_1/N_1, D<=H_0 R_0.

The triple radical is at most |A_1| (|B_1|/G_1) (C/g) rad(l). Use rad(l)<=D rad(M_1) and the displayed bounds; then

    H_0^(12-6kappa) <= K C^kappa R_0^kappa
                       G_1^(3-4kappa) M_1^(kappa-3) rad(M_1)^kappa N_1^(-kappa)
                     <= K C^kappa R_0^kappa.

Here 3-4kappa<0 and 2kappa-3<0. With e=12-6kappa>0, c_1=log C, f_1=log F_1 and r_1=(f_1-c_1)_+/12, this implies

    e h(X) <= log K + kappa c_1 +(kappa+e)r_1 <= log K+kappa h(s),

because kappa-(kappa+e)/12>=0 and the two coefficients sum to kappa when f_1>=c_1. This covers either sign of X; Y=0 was already handled. Hence

    h(X)<=gamma H+O(1), gamma=1001/5994.

Also 3h(Y)<=h(s)+12h(X)+log2, and Tr x(A_point)=Y/X²-6, so the retained trace-index theorem gives m²=O(1+H). All constants uniform in B.

Outside 2 and den(X), each negative valuation of M comes from Y³ and has depth divisible by three. Therefore d_M<=H/3+2h(X)/3+O(1). Substituting in section 2, the exact lower coefficient of H in R_u is 4876117/5996997. The upper coefficient is (5/2)*gamma; the strict difference is **9489463/23987988>0**. Thus a false-input tuple with X!=0,m would have H bounded by O(1+log(1+|m|)); the index bound forces H bounded independently of B, contradicting H>=log B at a sufficiently large shift. This proves soundness for 43 variables under ordinary abc.

## 4. Alpöge: full denominator radical refinement with no new height register

Keep the height anchor of the 46-coordinate parent, with its admissible fixed r=1:

    s=X⁴(1+t²), t=Tr x(A_point), M=B+8s.

For eps=1/1000 the parent's Vojta estimate gives log N-log rad(N)<=eps h(t)+O(1), N=a_1²+b_1² for t=a_1/b_1 reduced. Its rational cancellation proof gives

    h(X)<=gamma H+O(1), gamma=500/1499,
    h(t)<=lambda H+O(1), lambda=(1+gamma)/(2-eps)=1000/1499,
    m²=O(1+H).

We need an additional fixed-divisor Vojta consequence to improve the denominator radical. On S=E x E^sigma over the fixed K blow up the single point (O,O) to obtain the smooth proper surface S' with exceptional divisor E_exc. Its canonical divisor can be chosen E_exc, by pulling back an invariant 2-form. Take empty SNC divisor and an ample divisor L on S'. The lifted actual P_m=(A_point, A_point^sigma) is in the open domain of the blowup (A_point finite). By the same rational-map height comparison and trace theorem as in the 48 parent, h_L(P'_m)=O(1+m²)=O(1+h(t)). Fixed-degree Vojta with extension degree 1 over K and D empty gives

    h_E_exc(P'_m)<=eps h(t)+O(1)

off its proper closed exceptional locus; use sufficiently small positive Vojta epsilon to absorb the fixed ample-height coefficient. Its image in S is proper (dimension<=1), and the independence of the conjugate generators over End(E0) modulo torsion implies every infinite coset of the actual cyclic subgroup has full Zariski closure. By classical Mordell–Lang its intersection with the image is finite for each torsion translate. Increase the constant over these finitely many indices. This is the same exception-removal mechanism as in the trace parent.

At a good nonexceptional rational prime p, if v_p(b_1)>0 is odd, both actual abscissas must have poles in a slot above p: a single formal abscissa has even pole order and cannot cancel with an integral conjugate. At an inert prime both are formal; at split p, if both are formal in one slot they are in the other by conjugation. The local exceptional-divisor height at each such slot equals the minimum of the two positive formal depths, times the log norm, with the usual normalization; the blowup of the ideal of (O,O) gives this equality outside a fixed finite set of primes. At split primes sum the two contributions, at inert primes the single norm is p²; after division by [K:Q]=2 the charge is at least log p. The archimedean local heights of an effective divisor can be chosen bounded below, and fixed bad primes cost a bounded radical amount. Consequently

    sum_{p: v_p(b_1)>0 odd} log p <= eps h(t)+O(1).

Now consider the denominator of s=X⁴ N/b_1², outside 2. If p does not divide b_1 then a pole must come from X and have depth 4d-v_p(N), d>=1. When v_p(N)<=1 this depth is at least three. Otherwise the radical cost of the prime is charged to log N-log rad N. If p divides b_1 then v_p(N)=0 and any negative depth equals 2v_p(b_1)-4v_p(X). At even v_p(b_1) that depth is divisible by four; at odd v_p(b_1) charge the prime to the simultaneous-pole estimate. Therefore every denominator prime of M except the two charged sets and 2 has depth >=3, and

    d_M <= H/3+2eps h(t)+O(1)
        <= (1505/4497)H+O(1).

Together with the common six-contact bound this gives a lower coefficient 2933539/2999499 in R_u. Subtracting (5/2)*gamma leaves the exact positive margin **432289/2999499**. The unchanged local comparison and the index bound force H bounded on all nonintegral-input tuples. As M>=B, this proves soundness at width 42. The argument does not assume all depths of the trace denominator are even: the simultaneous-pole exceptional charge is essential.

## 5. Ordered integer realization for both widths

For X=n!=0 use the same parent genuine multiplication family U=[n]H, V=[n](H-R0). The scaled trace Tsc of their difference [n]R0 is fixed before contact prime selection. Both new M values are positive for large B and have M=1 mod8 at two: the parent dyadic integrality lemma gives Tsc in Z_2, hence Y and both summands integral at two. For X=0 use the explicit parent zero chart H=2R0, s=S,t=T,Y_point=Z_point=d=0,h=t²/(s-t); its Tsc=-37888/7199 is integral at two. The ordinary mixed-cube M may differ from B by a negative fixed constant on this fiber, but is positive for sufficiently large B and has M=1 mod8 at two. The Vojta-compressed anchor is positive there as well. In every case a=M+16 is a nonzero dyadic square and the twelve contact positions ±(a+r), r=±1,±2,±3, are distinct.

Apply precisely the retained Gaussian prime-pattern supplier, with the new twelve positions, square-denominator slope z, fixed-for-n finite avoidance and all original bounded point neighborhoods. Enlarge the temporary set by primes of a and contact positions and differences, and exclude n for nonzero input. At a selected simple contact v(c)=-1, and the parent true-multiplication preparation has successful-slot errors of depth >=3 and reciprocal products of depth >=4. The parent square-reciprocal detector consequently gives v(D_g)>0 at selected primes, including D_g=0 on the zero-input fiber. Thus v(t0)=-1 and v(7c/t0²)=1.

Outside the temporary set, at any nonselected prime with integral z both G_6 values are units by the complete contact factorization. Hence c is integral. With nonintegral z, c~36a/z in the valuation sense and has positive even valuation since a is a unit and the actual z has square reduced denominator. The asymptotic follows by expansion of H_c/A-1 at infinity, leading 12a/z, whereas 3/H_c has order z^-6. At fixed preparation places and positive real slope infinity, c~36a/z→0. The Gaussian numerator is 1 mod8 so the actual z is a nonzero dyadic square. This gives the old dyadic class and positive even depth of c, real positivity and smallness; all bounded point tests and W-1=O(c) are unchanged. The reciprocal normalizer tends to one. At any foreign good positive odd valuation of c the square-reciprocal gate gives t0 a unit, independently of the detector, as in the parent. At even c valuation the pole input retains even parity outside 7. Thus the actual b_pole=7c/t0² is prepared: 0<b_pole<1, square reduced denominator, class seven and even depth >=4 at two, positive valuation at seven. Apply exactly the old BB theorem and the parent projective lift to this actual b_pole, choosing pole coordinates last. The deleted L0 has no effect on existence. This checks every prime stratum and the canonical zero-input witness; no new global pole hypothesis is used.

## 6. Reproduction and limitations

Run node build.mjs /path/to/parent/system.json --write. It pins the parent Git blobs 4b2fd8f1b667b438eee738d734a1b0b8ffe148f9 (47) and 6e26d98b2cccfb1c37d5bb71b2d210070d44619d (46), rejects unaccounted consumers of removed registers, and independently expands the squared sum by triangular sparse and full ordered exponent-pair arithmetic. Executed eight fixtures (B=1,9,65,257): width 43 has 33 residuals (24 quadratics, 9 cubics), 1144 monomials; width 42 has 32 residuals (24 quadratics, 8 cubics), 1124 monomials. Both have exact degree six, full coordinate support, content one by coefficient of X⁴, and 25-bit maximum coefficient length on these fixtures. No fixture is certified defining. The arithmetic proof is relative to the unchanged group, trace/index, formal comparison, Gaussian supplier and BB realization; the second route additionally assumes the supplied Vojta hypothesis (not a certified Lean theorem). Full checkout CI and independent global arithmetic review remain outstanding. Credit the preceding source collaborators and the earlier contact, homogeneous-gate and projective-pole charts; the positive mixed cube estimate, simultaneous-pole charge and cubic contact elimination are the present deductions.

The quartic count remains 49 ordinary abc / 48 Alpöge; the unrestricted count remains eleven. The new sextic rows supersede 47/46 in the degree-six regimes, not the quartic or unrestricted regimes.
