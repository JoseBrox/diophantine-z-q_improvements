# Simultaneous all-depth fixed-place and twist-sparsity detector in 16 variables

2026-12-07. Research continuation, **partial exactness only**. Base research commit b42f6d449f33595e09585b3d2aeeeedba3c7c648; source receiver and input-height estimate pinned at b1b71f2cfef2c67f61f8548cb56bc70c7305dd57. Credit the shared-reference receiver, native odd-mass extraction and twist count in PR #2. The new even-degree normalization joins two kinds of finite-place control in one native surface, at the same width. It is not a new unconditional defining-variable record.

## 1. Statement

Fix a finite set S of rational primes, adding 2, and real epsilon,delta>0. There is a sixteen-variable rational polynomial whose input projection contains every integer and at most O_delta,S,epsilon(H^delta) nonintegers of naive height at most H. It moreover forces on every accepted noninteger x=a/b (reduced, b>0), writing H_x=max(|a|,b),

    943 log b_S + log O_E(J_a) + log O_E(A) < epsilon h(tau),

where b_S is the full S-part of b, J_a=a^4+a^2 b^2+b^4, A is the reduced numerator of tau, O_E(n) is the product of p^v_p(n) over odd valuations outside the fixed exceptions E, and

    G0(x)=product_{i=0}^{465}(x-i), tau=1+G0(x)^2.

Here E is fixed before the input; in particular no variable denominator support is excluded. It can depend on S but not on the native exponent or the anchor. By the same strict inequality, for any fixed C>=1 and theta>0 we can exclude every noninteger on the domain |a|<=b^C, log b_S>=theta log b (choose epsilon sufficiently small and the anchor large enough). This includes any fixed localization on each such domain and controls every denominator depth there. No global condition on odd or weighted mass, abc, or additional arithmetic conjecture is used. **The parent arithmetic premises remain in force**, and the choice of sufficiently large anchor L remains ineffective. In particular neither the entire S-localization (without the size restriction) nor arbitrary new even-depth primes are covered by this argument.

Parent: [14-coordinate receiver and ordered multiple witnesses](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/shared_scalar_reference_20261206/README.md), [uniform input-height upper bound](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/reduced_index_certificates_20261206/input_height.md), [native extraction and original 16-variable test](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/reduced_index_certificates_20261206/native_odd_mass.md). The inherited group, modular height, trace-height, prime-pattern, mixed-class and BB native-converse qualifications are unchanged. The new counting input is classical two-isogeny descent and canonical height on one fixed elliptic curve, not a rank or mass conjecture.

## 2. Source and coefficient prescription

Use the parent with tag k=3 and sufficiently large allowed fixed anchor L. Keep its original scalar input G0, tau, all 14 coordinates including x and the one common finite-algebra selector, all parent guards and finite menus, including the explicit integer branch G0=0. Write W_i=[i]P_r on y^2=x^3-2x with x(W_i)=g_i^2, i=j,c, and retain the nonzero charts. Let K be the product of the odd primes of S; choose the least positive odd s coprime to K with Ks=7 mod 8, and put kappa=Ks. Existence follows by CRT, even if S includes 3,5,7. Set

    J=x^4+x^2+1,
    Q=1+2x^2,
    C=Q+x(x-1)(x-2)(x-3),
    R=4 kappa J(J+8) Q C tau,
    H0=R/(R^2+26R+1),
    t=4D+15,       (D a positive integer fixed before L)
    W=(1+H0^(-t)/g_j^2)(1+H0^(-t)g_j^2/g_c^2),
    B0=2^12/[H0(1+1/(H0 W))^2].

The degree of R is 946, its leading coefficient is 8 kappa. J,J+8,Q,tau are strictly positive. C is monic integral and strictly positive on integer arguments (the product of four consecutive integers is nonnegative); a rational root would be an integer, so C has no rational roots. Thus R is never zero on Q. The discriminant of the denominator of H0 is 672, nonsquare. Retain the open guards W != 0, 1+1/(H0 W) != 0, B0 != 0, and g_j g_c != 0. No inverse is an added coordinate. Add just two ordinary rational coordinates e,U, U != 0, and demand finite roots of

    p^2=(1-e^2)/B0,
    q^2=(U^2 - e^2(1-B0)^2/U^2)/B0.

With V=e(1-B0)/U these are precisely the native equations e^2+B0 p^2=1, UV=e(1-B0), U^2-V^2=B0 q^2. The native lemma's two implications are [Glazer v22, lines 181-236](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236); its converse uses Bhargava--Burungale Theorem 2.3. Its local implication includes p=2 and zero square-root witnesses.

For precision about literal coefficients, the following append procedure works on each parent main-branch determinant, without assuming the new radicands are nonzero. Start with the parent's integral free finite algebra, guard product g and separating element Omega_p (the parent's prescribed root rescaling, guards and finite menus are not changed). All new rational expressions above involve only the ordinary coordinates, not any finite root characters, so clear their denominators as polynomial numerator/denominator pairs, using the elementary sum/product/inverse rules with a guard for each inverted expression. For each of the two new radicands N_i/D_i split into the zero branch N_i=0 and the nonzero branch N_i != 0. In a nonzero branch adjoin t_i^2=N_i D_i, whose physical square root is t_i/D_i. In a zero branch no root is adjoined and require N_i=0 by a squared residual. The common algebra is the tensor product of the parent algebra and the nonzero root algebras (rank at most 4 times the parent rank, i.e. at most 8192 for the 2048-rank parent). Let M_0=2+sum of squares of coefficients of the monic characteristic polynomial of multiplication by Omega_p, excluding its leading coefficient. This bounds all complex values of Omega_p by the elementary Cauchy root bound. Start the backward separator with phi=Omega_p/(2M_0). For each new nonzero root, in reverse order, replace phi by

    t_i/(2M_i) + (N_i D_i)/(4M_i^2) phi,  M_i=2+(N_i D_i)^2.

The magnitudes are bounded by 2/3. At the first differing new root, the main difference has magnitude |t_i|/M_i and the tail difference at most |t_i|^2/(3M_i^2); if new roots are identical the parent's separation survives multiplication by nonzero scalars. The same strict dominance shows nonvanishing. Clear by the product of 2M_0 and all 4M_i^2 to obtain integral Omega. Multiply g by the polynomial factors of all new guards and selected nonzero N_i. Use the determinant det(I-Y g M_Omega), where Y is the **existing** selector; add the square of this determinant to the sum of squares of all selected zero N_i. (Squaring the determinant alone if there are no zero conditions is harmless.) With g=0 the determinant is one. Otherwise every rational determinant zero comes from a rational character by Galois invariance and separation, including possible inherited nonreduced terminal fibers. Conversely a rational character gives Y=1/(g chi(Omega)). This is the same descent as [terminal-root encoder, v40](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/finite_algebra/terminal_quadratic_root_20261115_v40.tex), here with the new independent roots in front of the parent separator. A product over the parent finite menus and the four zero/nonzero branches implements the union; multiply by G0 for the explicit integer exceptional branch. All rational denominators of coefficients are cleared by fixed nonzero integers. This gives a finite integral coefficient recipe, not an expanded polynomial or an optimized numerical degree estimate. For example its degree is bounded by 466 plus the sum over branches of max(2 rank*(1+deg g+max entry degree of M_Omega), max_i 2 deg N_i); all quantities are computable by the indicated formal polynomial operations. The exact numerical sufficient L is not specified.

## 3. Soundness of the added detector, all depths at S

For a prime p, let v=v_p and delta_p=v_p(2^12) (12 at 2, zero otherwise). If mu=v(H0)>delta_p is odd, put u=1/g_j, w=g_j/g_c. Because t is odd, each factor of W has valuation min(0,2v(z)-t mu) for z=u,w, with no possible cancellation. Both are nonpositive. Native soundness makes v(B0)=delta_p-mu-2v(1+1/(H0 W)) a positive odd integer. Consequently the valuation of the sum is negative and equals -mu-v(W). This gives v(W)>-(mu+delta_p)/2. Each individual factor's valuation is at least v(W), hence

    v(u),v(w) > (t/2-1/4)mu-delta_p/4 > 2D mu.

Both rational cyclic points are formal. Their parameters have the indicated depths: at negative abscissa valuation the formal parameter -x/y has depth -v(g). The integral formal logarithm is isometric for odd p at depth >=1 and at 2 at depth >=2, which follows from its integral invariant differential and the logarithmic power-series denominators. In the preimage of this open subgroup in the cyclic index group, the two nonzero logarithms have ratio c/j. Cancelling the common entry depth gives v_p(c)-v_p(j)=v(w)>2D mu, also at the dyadic boundary. Thus v_p(r)>2D mu for r=|c|/gcd(|c|,|j|).

If v_p(x)=-l<0, then at every odd p in S, v_p(R)=1-946l, since all the factors have unit leading coefficient apart from kappa's prescribed valuation one. At p=2, all monic factors are led by their highest term and v_2(Q)=1-2l; consequently v_2(R)=3-946l. In each case v_p(H0)=-v_p(R) is odd, at least 943l and greater than delta_p. In particular the shallow denominator depth l=1 is not an exception.

For the other supports define E to contain the primes dividing 2 kappa and the nonzero integer resultants Res(J,J+8), Res(J,Q), Res(J,C), and Res(tau,f) for f in {J,J+8,Q,C}. These seven nonvanishing claims have a finite modular certificate at 101, checked by repeated polynomial reduction of G0. Outside E, at p|J_a the input is p-integral (J_a coprime to b by monicity), the other factors are units, and v_p(R)=v_p(J_a). At p|A, the analogous statement holds; the two supports are disjoint and each is coprime to b. Thus every odd depth on these exterior numerator supports contributes mu equal to that depth. The quadratic denominator of H0 is a unit whenever R has positive valuation. Combining the disjoint prime powers gives

    log B >= log r >= 2D [943 log b_S + log O_E(J_a) + log O_E(A)],

where B=max(1,|n|,|c|,|j|). Zero contributions cause no division. No character condition at a varying prime is imposed in this new estimate.

On a noninteger input, tau is not an integer because its reduced denominator is b^932, so the parent comparison is false. Its independently stated height estimate for k=3 is log B <= (21/8)h(tau)+O(1) with constant independent of allowed L. Fix D so 2D epsilon>21/8. The parent divisor 67^((k-1)L+1)|r makes h(tau) arbitrarily large on any false tuple as L increases; the strict coefficient margin absorbs the additive constant. This proves the claimed necessary inequality uniformly over all false tuples. For the restricted domains in section 1 use h(tau)<=932 log H_x+C_0<=932 C log b+C_0 and 943 log b_S>=943 theta log b; choose epsilon with strict margin and increase L to absorb C_0. This proves only the claimed restricted exactness, not exactness when |a| grows arbitrarily faster than b.

## 4. Integer completeness, including real and dyadic preparation

At an integer outside G0=0 all factors defining R are positive and R>=tau>2^12. Since J is odd, J(J+8)=1 mod 8; the consecutive product is 0 mod 8, so QC=Q^2=1 mod 8; tau=1 mod 8. Therefore R/4=7 mod 8. The denominator of H0 is 1 mod 8, whence H0 has v_2=2 and class 7. Also 0<H0<1/R.

At the finite set of primes where H0 has positive odd valuation, and at 2, prepare W_j deeply and c=mj still deeper so u,w are sufficiently small; add all parent scalar and fixed preparations. As in the pinned diagonal proof, fix m sufficiently divisible, choose a nonidentity real m-torsion point near the identity for W_j, and perturb so W_c is much closer to the identity than W_j. Density in the allowed finite index progression gives actual j and c. The real W then approaches one, and at the prepared finite places W is a unit close to one. All of these choices precede the ordinary prime supplier. This is exactly the parent's ordered fixed-multiple preparation, with a different finite list determined only by the input; no new approximation assumption enters.

At positive odd v(H0), v(B0)=delta_p+v(H0)>0. At negative odd v(H0) the two W factors have nonpositive valuations by parity, so 1/(H0 W) has positive valuation and v(B0)=delta_p-v(H0)>0. At the remaining primes v(B0) is even. At 2, H0 has class 7 and v_2=2 and W is a unit; B0 has class 7 (the other factor is a square) and v_2=12-2+4=14. The reduced denominator is square. The real limit is 2^12 H0/(1+H0)^2 in (0,1), and all denominators stay nonzero in a small real neighborhood. The four hypotheses of the native converse are thus met on actual prepared points. The pinned proof gives a rational witness with U!=0, also in its square-complement degenerate case. The finite roots can be zero and are handled by the coefficient recipe. Complete the old ordinary prime pattern and comparison witnesses afterwards, leaving the new pole unchanged. This proves every integer has a lift, including the explicit G0=0 branch.

## 5. Counting the residual exceptional inputs on one fixed curve

Use a smaller epsilon if needed. Let d be the positive squarefree integer with J(x)/d a rational square; it is the squarefree part of J_a (the denominator b^4 is a square). Outside E every prime dividing d is charged in O_E(J_a). Hence the necessary inequality implies d<=C_eta H_x^eta for arbitrary prescribed eta>0 by choosing epsilon<=eta/932, with C_eta fixed. Consider

    E_*: V^2=U(U^2+U+1),
    U=x^2, V=x sqrt(J(x)),
    E_d: V_d^2=U_d(U_d^2+d U_d+d^2),
    U_d=d U, V_d=d sqrt(d) V.

These are non-singular (the coefficient discriminant is -3 on E_*). The latter point is rational; the map from x is at most two-to-one in abscissa. Its image on the fixed E_* is defined over Q(sqrt(d)); h(U)=2 log H_x. The canonical height is at most log H_x+C by the fixed-curve height comparison. Northcott on the fixed curve gives finite torsion of degree <=2 and a uniform positive lower bound for nonzero canonical heights of such points. The image of E_d(Q) modulo torsion is a lattice in the canonical-height norm; differences of points in it are still of degree <=2. The rational 2-torsion point (0,0) on E_d gives a 2-isogeny to the curve with coefficients -2d,-3d^2. The two descent images are supported only on -1 and primes dividing 6d (at other primes the usual root-difference valuation proof gives even depth). The exact two-isogeny descent sequence therefore gives rank <=2 omega(d)+6. Reference: Silverman, Arithmetic of Elliptic Curves, Chapter X, Proposition 4.9 and the dual-isogeny exact sequence. This uses no rank-growth conjecture or unproved squarefree estimate.

Packing disjoint balls using the uniform lower bound yields at most C_1(1+C_2 sqrt(log H))^(2 omega(d)+6) possible x of height <=H for each fixed d. The constants are independent of d, since height and separation are measured on E_*. If d<=C_eta H^eta, the elementary inequality omega(d)!<=d gives uniformly omega(d)<=3 eta log H/log log H for large H. Thus the ball bound is O_eta(H^(5 eta)); summing over at most C_eta H^eta positive d gives O_eta(H^(6 eta)). Take eta=delta/7. This completes the stated sparsity estimate, without assuming the false-input set finite.

## 6. Scope and verification

The even degree of R is deliberate: it gives odd depth at *every* denominator depth at each prescribed prime after the coefficient shift. At unrestricted new primes it generally gives even denominator valuation; the earlier odd-denominator detector remains a distinct alternative, not a dominated record. In fact for a fixed rational function at sufficiently deep poles of x the valuation is affine in v_p(x); its slope is the degree difference, so one parity choice cannot handle both purposes merely by changing an even-power scale. This is only a scope observation for this normalization, not a lower bound for other circuits.

Run python3 -B check.py. Independently checked: seven coprimality certificates via reduction modulo 101; 4100 integer profiles (including all dyadic unit classes), 632 exact fixed-prime denominator profiles, 171640 local boundary profiles and the exact twist identity on reduced fractions. The finite checks do not prove the inherited external arithmetic or the absence of all exceptional inputs. Full checkout/CI/PDF verification remains unavailable in this run because the local git checkout cannot resolve github.com. No change to a literal defining-variable record, and neither master target is established.
