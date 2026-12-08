# Forty-seven quadratic coordinates: soundness outside dominant exceptional surfaces

**Status: incomplete literal definition.** Retain the [49-coordinate projective quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md) and the supplied fixed-degree Vojta hypothesis (conditional on Alpöge's). The compiled 47-variable quartic has integer witnesses for every integer, and a uniform soundness proof on the complement of a fixed proper closed exceptional locus, including all its components that do not dominate the abelian point surface. The remaining dominating exceptional surfaces are not eliminated. Do not list this as a complete 47-variable definition.

## 1. Two simultaneous register removals

Keep X2=X²; remove X4 and the stored half trace h0. Replace the former linear X4 term in the real scale row by X2². The new single height quadric is

    M=B+8(X2²+2 Re(hp)+6 X2).

As in the 49 parent, p=h+s_pair+t_pair is affine and the scaled difference is 2 Re(hp)=X² t, where t=Tr x(A), A=U−V=[m]R0+T0. For X!=0 set r=t+6>=0 (real abscissa bounds in the two embeddings), and s=X⁴+X² r>0. Thus M=B+8s>=B. The retained seven-contact-coordinate map, detector and projective pole are literal copies. There are 47 variables and 37 quadrics. Independent triangular and ordered-pair expansions agree at B=1,9,65,257: exact degree four, full support, 1044 monomials, content one by coefficient of X⁴, maximum coefficient bit length 33. The pinned parent blob is 3db157041a76d54b5e80f1a245f7c00dfb467ff5. Run node build.mjs /path/to/parent/quadrics.json --write.

## 2. Why the old denominator bounds alone do not suffice

For reduced X=A_1/D and r=C/F>=0, write g=gcd(D²,F). Then

    s=A_1²(A_1² F/g+C D²/g)/(D⁴ F/g).

Denominator cancellation at p|D can only occur when f=v_p(F)=2d, d=v_p(D)>0. Its exponent is at most 4d. Outside D, cancellation is solely from A_1² and divides F/g. If G1 is the cancellation supported on D, positivity therefore gives

    h(s)>=4h(X)-log G1,
    h(t)<=h(s)+4h(X)+O(1).

The [reduced-polar bounds](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/alpoge_linear_trace41_20261208/README.md) control f>=3, but not the common d=1,f=2 stratum.

A negative control: take distinct primes q<p<2q with q tending to infinity (Bertrand), X=q/p, r=X^-2−X², t=r−6. Then r>0, s=1 identically and h(X) is unbounded. The denominator of t is q²p²: its numerator p⁴−q⁴−6p²q² is coprime to qp, and h(t)<=log(q²p²)+O(1). Thus all the abstract trace-denominator estimates (radical >=h(t)/2−O(1), zero excess above depth two, zero odd-depth support) hold for this abstract sequence. It is not asserted that these t arise from actual elliptic points. It rules out using those estimates alone to justify the simultaneous deletion.

## 3. New threefold cancellation charge

Work over K=Q(sqrt(2)) on V=S x P¹_X, S=E x E^sigma, with the actual base points ((A,A^sigma),X). Assume the same fixed-degree Vojta hypothesis, now also on a fixed smooth projective birational model V' of this threefold. Let eps=1/10000.

At every denominator cancellation prime, except fixed bad primes, first separate d>=2 from d=1. For d>=2 the exact upper bound 4d<=4(f−2) and the reduced-polar depth estimate of the 41 sextic bound the logarithmic cancellation by 12eps h(t)+O(1). This includes high depths at the fixed bad primes as well. If d=1,f=2 and both conjugate abscissas are formal in a slot, charge at most 4 log p per prime. The same blowup of (O,O) used for the simultaneous-pole estimate of the 42 sextic gives an upper bound eps h(t)+O(1) on the radical of *all* primes where both abscissas are formal, not just those of odd trace denominator depth: its local exceptional-divisor height is the minimum of the two positive formal depths, hence at least one, in each relevant slot. Thus these cancellation primes contribute at most 4eps h(t)+O(1). Fixed bad primes at d=1 cost a constant.

It remains to charge the main stratum d=1,f=2 with only one abscissa formal. Use w=1/X at infinity and an algebraic regular local parameter u=-x_1/y_1 at O on the formal factor, so u²x_1 is regular with value 1 at O. Work first on the open chart where x_2 is finite. At these primes both w,u have depth one. Blow up the codimension-two center w=u=0 (over the second elliptic factor). In the chart u=w k, k a unit at the indicated prime, the height scalar has expression

    s = G/(w⁴ k²),
    G=k²+u² x_1+w² k²(x_2+6).

On w=0 the numerator is k²+1, with simple geometric roots +/-i. At each of these roots G and w are transverse regular parameters; include both Galois-conjugate centers. Perform four successive blowups, locally at w=G=0, then w=G/w=0, then w=G/w²=0 and w=G/w³=0 in the indicated charts. These are smooth codimension-two centers over the open finite second-factor chart. For an actual depth-one prime with v(G)=ell, the first min(ell,4) of these four blowups each contribute at least one to the local exceptional height, since the point lies in the chart G=w G_1 whenever v(G)>=1; the same reasoning iterates. If ell=0 no such charge is needed. The cancellation exponent in G1 is exactly min(ell,4), because the normalized denominator at this prime has depth four. The initial blowup contribution is nonnegative and may be dropped.

Perform the conjugate construction for the other factor. To obtain a fixed smooth proper global model, extend these finite blowup constructions by the corresponding ideal closures and resolve the remaining centers/singularities by characteristic-zero resolution, leaving the specified already smooth charts unchanged (equivalently principalize the sequence of ideals with centers smooth on these charts). All centers and exceptional components may be spread out outside a fixed finite set of rational primes; their local parameter identities apply there. The discrepancy of a birational morphism from a smooth variety to a smooth variety is effective; in the described smooth codimension-two charts each blowup adds its exceptional divisor with coefficient one, and prior discrepancies pull back effectively. The other charts need not provide any extra lower bound.

Use the canonical divisor of V determined by invariant two-form on S times dX, namely -2 times the X=infinity divisor. On V' the canonical divisor is its pullback plus the effective discrepancy. For actual finite X and finite A the lift is defined on the unmodified open domain (all centers above X=infinity); its ample height is O(1+h(X)+h(t)) by the fixed rational-map height comparison and the parent trace-index bound. At each split good prime in the main stratum the two conjugate slots give the same total charge by the symmetric blowup construction. Normalizing the height by [K:Q] therefore charges log p per unit of cancellation. At inert primes the single-formal stratum is empty by conjugation. Effective exceptional divisors have local heights bounded below at fixed exceptional places and real infinity and nonnegative elsewhere in suitable fixed integral models.

Applying fixed-degree Vojta with empty SNC divisor and choosing its epsilon small enough relative to the fixed ample height comparison gives, outside a proper closed exceptional set Z' on V',

    sum_main v_p(G1) log p <= (2+eps)h(X)+eps h(t)+O(1).

Combining the high-depth and simultaneous-pole charges proves

    log G1 <= (2+eps)h(X)+17eps h(t)+O(1).

No inference is made on Z' itself.

## 4. Full height absorption off the remaining exceptional surfaces

Substitute in section 2 and use h(s)<=H+log8, H=h(M)>=log B. On the nonexceptional tuples,

    h(X)<=gamma H+O(1), gamma=(1+17eps)/(2-69eps)=10017/19931,
    h(t)<=lambda H+O(1), lambda=1+4gamma=59999/19931,
    m²=O(1+H).

At primes outside 2 and den(X), a depth-one denominator of M requires odd f (multiplication by X² subtracts an even depth). Its radical is bounded by eps h(t)+O(1) by the 42 proof. At den(X) primes, charge at most their radical; all remaining pole depths are at least two. Thus

    d_M<=H/2+h(X)/2+(eps/2)h(t)+O(1).

The unchanged eight-by-eight contact argument before specialization of d_M gives R_u>=(5/2-3/200)H−3d_M/2−O(1), and the unchanged projective pole and unit-input detector give R_u<=5 h(X)/2+(1/2)log(1+|m|) for X!=0,m. The lower bound supplies a consumed prime independently of the pole. The exact strict margin after substitution is

    347/200-(13/4)gamma-(3/4)eps lambda
    =80821403/797240000>0.

The index bound implies H bounded uniformly on these false-input tuples; choose sufficiently large fixed B to exclude them.

Let Z be the proper closed image of Z' in V (properness and birational dimension). If a component of Z does not dominate S, its projection to S is proper closed. The actual cyclic subgroup, including finitely many torsion cosets, meets such a subset in only finitely many indices by conjugate-generator independence and Mordell–Lang. For any one of these finitely many t, s(X) is a fixed degree-four polynomial in X, so h(s)=4h(X)+O_t(1) by the elementary height formula for a morphism P¹→P¹ of degree four. The original contact upper and lower bounds then give a still stronger strict margin; the finite exceptional indices can be excluded by increasing B. Hence only **surface components of Z that dominate S** remain problematic. They may be generically finite covers of S; qualitative Mordell–Lang on S alone does not remove them, since X is an unrestricted rational variable. Even the explicit bounded exceptional set in the supplied Vojta statement does not by itself supply the needed height contraction on such covers.

## 5. All integer witnesses, but no record promotion

For integer n!=0 the canonical multiplication family gives A=[n]R0, so M is fixed before contact prime selection and positive. Tsc=n² Tr x([n]R0) is dyadically integral, giving M=1 mod8. The old zero fiber likewise has a fixed dyadically integral scaled trace and positive M for sufficiently large B. The eight-contact scalar, all real/finite preparation, original true-multiplication detector and projective BB pole apply verbatim, choosing pole witnesses last. No exception-locus guard occurs in the compiled system, so integer completeness does not require the canonical tuple to avoid Z.

The partial theorem proves exactness away from the dominating exceptional surfaces but NOT global soundness. A genuine resolution must prove a uniform contraction on those surfaces, exclude their actual cyclic lifts, or redesign the circuit without quantifying a new guard coordinate. Do not add a high-degree exceptional polynomial to a quartic without a degree/count proof. The full stated Alpöge package includes strong height/coset/count statements, but no application to all such covers has been established here.

Credit the original project arithmetic and charts, and the previous 41-coordinate polar-divisor proof. This new threefold cancellation argument and double register deletion are a research continuation. The explicit-constant question for the new exceptional surfaces is also open. Full repository CI is outstanding. 
