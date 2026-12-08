# The 47-variable quartic: cancellation on finite étale exceptional covers

**Theorem (conditional on Alpöge's).** Retain all the arithmetic and prime-pattern premises of the pinned 49-coordinate receiver, ordinary abc, the supplied fixed-degree Vojta and weak Bombieri–Lang statements. For all sufficiently large positive integers B congruent to 1 modulo 8, the sum of squares of the 37 quadrics in [the pinned 47-coordinate system](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2b6030a9d58e9f1e6ec63a0914a709f4e29245e3/computation/alpoge_exceptional47_20261208/system-47.json) has rational input projection exactly Z. No change of coefficient system or additional coordinate is needed. The threshold is ineffective in this proof. This completes the conditional soundness gap in the [threefold argument](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2b6030a9d58e9f1e6ec63a0914a709f4e29245e3/computation/alpoge_exceptional47_20261208/README.md) and its [ramified-cover continuation](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2b6030a9d58e9f1e6ec63a0914a709f4e29245e3/docs/exceptional47_ramified_covers_20261208.md). Those earlier arguments and the integer completeness proof are retained, not replaced.

## 1. Reduction to finitely many rational functions on a product

Write S=E_d x E_d' over K=Q(sqrt(2)), d=3-sqrt(2), d'=3+sqrt(2). For each fixed torsion pair, the actual point P_m=(A,A^sigma) is [m]G+T, G=(R0,R0^sigma). Every infinite subsequence is Zariski dense by the independent conjugate generators and classical Mordell–Lang, as in the ramified-cover note. Consequently every fixed proper closed subset meets this orbit in finitely many indices, also over an enlarged fixed number field.

The only outstanding components Z of the fixed exceptional image in S x P^1_X are dominating surfaces whose finite normalization pi:Y→S is étale. Over a fixed finite extension, Y is an abelian surface after choosing an origin, and pi is an isogeny pi0 up to translation. Choose an isogeny psi:S→Y with pi0 psi=[N] on S for some integer N>=1. Split m into its finitely many residue classes modulo N and fix the torsion pair. For each class m=m0+Nk choose one geometric point y0 over P_m0. Every actual lift over P_m is of the form y0+psi([k]G)+T' with T' in the finite kernel of pi0. All maps and finitely many choices of points are defined over a common fixed number field. On the dense open where Y and Z identify, pull back the rational coordinate X by each of these translated isogenies. This gives finitely many fixed rational functions f on S, with X=f([k]G). The omitted birational boundary projects to a proper closed subset of S and contributes only finitely many m, already handled by the preceding note even if X varies at those indices.

For each choice put r=t+6, t=Tr x(A), and g=f^4+f^2 r, so s=g([k]G). On S the pullback r is r1(P1)+r2(P2)+6, with r_i the abscissa of [N]P_i+A_i for a fixed point A_i on its elliptic curve. In each factor r_i has precisely n=N^2 distinct double poles, since [N] is étale in characteristic zero and x has a double pole at O and no other poles. Near any of these poles the pulled-back short Weierstrass parameter u=-x/y is regular and uniformizing, and r_i=u^(-2)+O(u^2). Thus in the generic local field at the corresponding fiber, r=u^(-2)+(r_other+6)+O(u^2).

## 2. Bidegree inequality, including whole-divisor cancellation

For a fixed rational function f let D_f=(f)_infty, and similarly D_g. For i=1,2 define d_i=deg(D_f restricted to a generic copy of the i-th factor) and p_i similarly for D_g. Equivalently these are intersections with the respective fiber curves. A constant function has zero polar divisor. These definitions are geometric and do not require the polar components to be coordinate fibers.

At a prime divisor of f with pole order a>=1, the pole order of g is 4a unless it is a trace-pole fiber, a=1, and the leading coefficient of f^2+r cancels. In direction i let e_i count these leading-cancellation fibers among the n trace-pole fibers. Let b_i count the severe ones, on which the pole order of g is at most one (including no pole). Thus 0<=b_i<=e_i<=min(d_i,n). The loss at any mild leading cancellation is at most two and at a severe cancellation at most four. Each canceled fiber contributes one to d_i and zero to the other degree. All additional poles of g only increase its degrees. Hence

    p_i >= 4 d_i - 2 e_i - 2 b_i.                         (1)

The essential cross-direction constraint is

    b_1>0 implies d_2>=2n, and b_2>0 implies d_1>=2n.     (2)

To prove it, suppose F={P0} x E_d' is a severe fiber of the first factor. Write the expansion at its generic point in the pulled-back parameter u,

    f=a_-1/u + a_0 + a_1 u + ... ,

where the coefficients lie in the function field of the second factor. Since f has a simple pole, severe cancellation of g=f^2(f^2+r) implies ord_F(f^2+r)>=1. Comparing the coefficients of u^-2, u^-1, u^0 gives

    a_-1^2=-1,  a_0=0,  2 a_-1 a_1=-(r_2+6).

The first coefficient is a nonzero constant over an enlarged fixed field. In particular a_1 has exactly n double poles on F, of total degree 2n.

Here is the bound on that Laurent coefficient, including possible intersections with oblique polar components. Shrink the first-factor open neighborhood of P0 so that u has no other zero or pole there. The function H=(u f-a_-1)/u^2 has no pole along F, by the expansion; along every other prime divisor in this open product its pole order is at most that of f. Since the product is smooth (normal suffices for the divisorial criterion), H is a section of O(D_f-F) on this open. The effective divisor D_f-F does not contain F, so its restriction to F is effective, and the restriction H|_F=a_1 has pole divisor bounded by (D_f-F)|_F. Its degree is D_f.F=d_2, since F.F=0. Thus d_2>=2n. Interchanging the factors proves the other implication.

From (1) and (2) we obtain the uniform inequality

    p_1+p_2 >= 2(d_1+d_2).                              (3)

Indeed, if both b_i vanish, each p_i>=2d_i. If both are positive, both d_i>=2n and p_i>=4d_i-4n>=2d_i. If only b_1 is positive, p_1-2d_1>=-2b_1>=-2n, whereas p_2-2d_2>=2d_2-2e_2>=2n; the other case is symmetric. This is the compensation absent from a single-divisor or gcd-only argument. In particular (3) also applies if g is constant, and then forces f constant.

## 3. Conjugate CM orthogonality turns bidegrees into orbit heights

Over a fixed extension, use the pointed isomorphisms from E_d and E_d' to E0:y²=x³-x, scaling x by d and d' respectively and y by their 3/2 powers. The image of G is (R,R'). Write kappa=hat h_O(R)=hat h_O(R')>0 (the canonical height for O, one half the x-height asymptotically). Equality holds by conjugacy and invariance under the pointed isomorphisms.

The squareclasses d,d' are independent over K(i): each has norm 7 and their product is 7, none a square in K(i). Indeed a real element of K is a square in K(i) iff it or its negative is a square in K, and the norm or direct quadratic-field square test excludes these possibilities. Hence a Galois automorphism fixing K(i,sqrt(d)) and negating sqrt(d') fixes R and takes R' to -R', and fixes all endomorphisms in Z[i]. The Néron–Tate bilinear pairing is Galois invariant, so for each alpha in Z[i],

    <R,alpha R'> = <R,-alpha R'> = 0.

For any fixed Cartier divisor D on E0² with fiber degrees d_1,d_2, this gives

    h_D([k](R,R')) = kappa (d_1+d_2) k² + O_D(|k|+1).   (4)

For precision, the standard polarization description sends the Néron–Severi class of a line bundle to its symmetric endomorphism under the product principal polarization (L↦phi_L, with the Rosati involution). On E0² this is a Hermitian matrix over Z[i], whose diagonal entries are the two fiber degrees. Equivalently the diagonal classes are pullbacks of O under the projections, and the off-diagonal classes are generated over Q by the cross terms of the pullbacks under (P,Q)↦P+Q and (P,Q)↦P+iQ. The canonical quadratic form of each such pullback is the diagonal sum plus its Néron–Tate cross term, which vanishes here. This proves the quadratic coefficient in (4). A nonsymmetric representative differs from its symmetric part in Pic^0 up to rational multiples; by the theorem of the square its height along [k]G is linear up to O(1), so the error displayed in (4) follows for arbitrary D. This uses the standard canonical-height and product-polarization identities, not an added conjectural height estimate.

## 4. Vojta controls the indeterminacy correction

It is not enough to identify h(f(P)) with h_D_f(P)+O(1) on an open surface: there may be base points. We show the precise correction is o(k²) along our cyclic orbit. Resolve the pencil of sections 1,f of O(D_f) by a sequence of point blowups q:S_tilde→S; the pencil has no fixed divisorial component. The resulting morphism f_tilde to P^1 satisfies

    f_tilde^* O(1) = q^* O(D_f) - F_f,

with F_f an effective exceptional divisor (equality of line bundles). The canonical class of S is trivial, and the point blowups give an effective discrepancy K_S_tilde with strictly positive coefficient on every exceptional prime. Consequently F_f<=C K_S_tilde coefficientwise for a fixed C>=1, choosing the discrepancy representative of the canonical class. The same facts hold for the pencil g. The lifts of [k]G exist off finitely many indices since the base points form a proper closed subset, and their fixed ample heights are O(k²+1) by the height bound for fixed rational maps (use projective coordinate polynomials on finitely many charts) and canonical heights on S.

Apply the supplied fixed-degree Vojta inequality on each smooth projective resolution, with empty boundary, over a fixed number field containing the data and the orbit. The field discriminant term is constant. For each epsilon>0 the inequality bounds h_K by epsilon times the chosen ample height plus O_epsilon(1), outside a proper closed subset. Its image under the proper birational map to S is proper by dimension. By Mordell–Lang only finitely many k hit it. Effective-divisor heights are bounded below off their supports; the lifts avoid the exceptional divisors except at finitely many k. Therefore -O(1)<=h_F_f<=C h_K+O(1), and letting epsilon tend to zero gives h_F_f=o(k²). Functoriality and (4) give

    h(f([k]G)) = kappa(d_1+d_2) k² + o(k²),
    h(g([k]G)) = kappa(p_1+p_2) k² + o(k²).            (5)

These are asymptotic statements, not effective bounds. If f is constant the needed inequality is immediate; otherwise d_1+d_2>0 (a nonconstant function on a projective surface has poles and a nonzero effective divisor has positive intersection with the sum of the two fibers). By (3) and (5), for every fixed eta>0,

    h(X) <= (1/2+eta) h(s) + O_eta(1)                  (6)

on each exceptional cover. Take the maximum of the constants for the finitely many translates, residue classes and covers. Values of k in a fixed finite set give finitely many actual X on the identified finite-cover open; boundary tuples were already assigned to the finite-trace-label argument. This establishes (6) on every surviving dominant exceptional surface in the precise actual orbit, not on all of S.

## 5. Closing the 47-coordinate theorem

Use gamma=51/100, eps=1/10000. Since s=X^4+X²(t+6)>0 for X!=0, M=B+8s with B positive gives h(s)<=h(M)+log 8 and H=h(M)>=log B. Equation (6) gives h(X)<=gamma H+O(1); the elementary t=s/X²-X²-6 height comparison gives h(t)<=(1+4gamma)H+O(1). The pinned trace-index bound then gives m²=O(1+H). All constants here are independent of B: the original exceptional image, the finite covers, the rational functions f,g, and all their polar/height estimates are constructed on the fixed S x P^1_X before choosing B. The only parameter in the height scalar after that is the translation by B.

The reduced-polar odd-depth estimate and the unchanged eight-contact proof from the 47-coordinate README give

    d_M <= H/2 + h(X)/2 + (eps/2)h(t) + O(1),
    R_u >= (5/2-3/200)H - (3/2)d_M - O(1).

In particular a consumed prime exists for sufficiently large B, independently of the pole (the lower coefficient remains positive). For false tuples X!=0,m the retained projective BB detector and paired unit-input comparison give

    R_u <= (5/2)h(X) + (1/2)log(1+|m|).

The resulting coefficient of H on the left is

    347/200 - (13/4)gamma - (3/4)eps(1+4gamma)
        = 9659/125000 > 0.

It follows that H is bounded on false tuples by the same logarithmic absorption as in the parent, because m²=O(1+H). This contradicts H>=log B for sufficiently large fixed B. Off the original exceptional image the existing positive margin applies; non-dominating surfaces, ramified dominant covers and the omitted finite-trace fibers are covered by the pinned proofs. There are finitely many constants to maximize, and B can be chosen in the prescribed residue class. X=0 is already an integer; every integer has the pinned canonical witnesses, without any exceptional-locus avoidance requirement.

Thus the unchanged 47-coordinate sum of squares defines Z under the retained hypotheses. This is a new conditional width result, not a proof of any of the supplied conjectures and not an unconditional result. The effective/specified 48-variable record remains distinct: (5) uses qualitative exceptional-locus exclusion, and neither an effective finite-index bound for all the new covers nor an evaluated defining B is supplied here.

## 6. Reproduction and limits

The accompanying checker expands the pinned system independently by ordered pairs at B=1,9,65,257, tests the exact rational absorption margin, all 249248 feasible finite bidegree profiles for 1<=n<=8 and 0<=d_i<=2n+4, and the six-coordinate bridge counterexample in the accompanying note. Finite checks are not a substitute for the universal proofs above. The full inherited arithmetic audit and repository CI are not newly certified. The attached 41-statement archive has SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796; its statements are assumptions, not kernel-certified proofs.

Credit: the original arithmetic, 49/47-coordinate compilation, reduced-polar estimates and ramified-cover argument are inherited project work. The compensating bidegree inequality and its application via CM orthogonality and Vojta on resolved pencils are this continuation.
