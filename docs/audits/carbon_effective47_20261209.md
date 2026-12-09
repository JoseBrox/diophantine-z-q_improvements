# Lead review of Carbon's e889273 audit and repair of the coupled-slope obstruction

Reviewed exact head e889273c9a097f172772469d3e4bd5ac1185d40d against the previous 7e26ca1ba2ef5521a9fbc44b1eb7189cc335278c. Only the three files of [Carbon's audit package](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/e889273c9a097f172772469d3e4bd5ac1185d40d/computation/audit_effective47_and_quotient_20261208) changed. No new defining circuit is submitted there. Carbon independently supports the 47-variable proof and effectivity and records the 46-contact barriers and finite quotient checks. Lead disposition: accept the useful proof audit with the scope corrections below; do not promote a 46 or unconditional 102–107 definition. The 102–107 circuits still depend on the previously identified moving-mass premise, even though their quotient subsystem algebra does not require abc.

## 1. Precisions and correction

Carbon's geometric-component decomposition before finite normalization is correct and is adopted: first work over a finite extension containing geometric irreducible components, then normalize in each function field. This avoids applying Kawamata to a disconnected constant-field extension. In the Laurent-divisor argument the equality ord_D(H)=ord_D(f) away from F need only be the lower bound ord_D(H)>=-D_f(D); exact equality can fail at regular zeros/cancellations. The latter bound is sufficient. The Hensel discriminant calculation is a standard bound, not established by testing 1200 pairs. Likewise finite profile checks do not prove global arithmetic, though the analytic geometric proof is valid relative to its hypotheses.

The homothetic harmonic example is valid and can be put on ANY large actual center M: choose x=2(M+16)/101, y=100x, z=(y-x)/2. With the stated radii, P,Q are constant square multiples of (k_x-360)^2,(k_x+360)^2, and the reduced numerator of u=2PQ/(P+Q) has no odd valuations outside the fixed coefficient/difference primes. This rules out the proposed uniform radical lower bound, not necessarily every rational zero of the full modified receiver. The 8-by-4 threshold gamma<2/7 is a sufficient-margin requirement for that fixed-x estimate; not a necessary condition for all conceivable arguments.

**Substantive correction:** Carbon claims total logarithmic radical O(log|h|) for primes with reduction order dividing h(h-1). This does not follow. Such p divide denominators of elliptic multiples with logarithmic heights O(h²); an index bound is not a bound for the product of those p. The claimed obstruction must be withdrawn in this form. Also failure of cofinal witnesses is not failure of all integer completeness.

Here is a replacement proof of the cofinal obstruction conditional on Alpöge's, independent of this incorrect reduction-order argument.

## 2. Corrected cofinal obstruction via simultaneous-formality Vojta

Fix a nonzero integer X=n and its canonical fixed difference A=[n]R0, so the center M of the eight-by-eight contact is fixed. Let H=[h]R0+T be the moving reference (finitely many fixed torsion translates). Suppose one attempts to couple z to a fixed rational function f of H and its conjugate, rational-valued on the actual orbit. More formally f is a nonconstant rational function on S=E_d x E_d' over a fixed number field, evaluated on P_h=(H,H^sigma). Exclude its finite indeterminacy along the orbit, using the existing effective orbit lemma. (A fixed constant slope is a separate case.)

Resolve the pencil of f on S. The existing CM bidegree height formula and Vojta on the smooth resolution give

    h(z)=kappa(deg_1 D_f+deg_2 D_f)h^2+o(h^2).

The sum of degrees is strictly positive, and the error has a computable small-coefficient bound under the explicit hypotheses. This is the same proof as for the original etale-polar theorem; the lower as well as upper pencil height is needed here. By the eight-contact simple-minus-opposite-multiple bound, with M fixed and x=M+16-z,y=M+16+z,

    R_u >= (1-3 epsilon/2)(h(x)+h(y))-O(1)
        >= 2(1-3 epsilon/2)h(z)-O_M(1).

Here we only used d_x+d_y<=h(x)+h(y); fixed exceptional primes, including the divisors of n, cost a constant. Thus a positive constant times h² is consumed.

However for each consumed prime outside the fixed n-support and bad primes, the actual arbitrary-witness unit-input detector forces H formal in one slot and H-R0 formal in the other. On S this means simultaneous reductions at one of the two FIXED centers (O,R0^sigma) or (R0,O), after the coordinate conjugation. Blow up these two points on S. The canonical divisor of this smooth proper surface is its effective exceptional divisor (S has trivial canonical bundle). At such a good prime the normalized exceptional height charges at least log p; both split conjugate slots contribute with their local weights and the inert case cannot have H formal at O and H-R0 formal at O when R0 has nonidentity reduction. All fixed places contribute bounded lower errors, and the actual orbit avoids these two points except at finitely many indices. The height of an ample divisor on the blowup is O(1+h²). Applying fixed-degree Vojta with empty boundary, then Mordell–Lang / effective orbit intersection to its proper exceptional image, gives for every eta>0

    sum_{p with these simultaneous formal reductions} log p
      <= eta h²+O_eta(1).

The normalization is the same as the earlier blowup of (O,O). For eta smaller than the positive coefficient of the contact lower bound, the two estimates contradict arbitrarily large |h|. Thus the proposed slope coupling cannot preserve the original cofinal canonical completeness for a fixed n and fixed center. It does NOT exclude constructions using a noncofinal witness family, a slope depending on another moving free coordinate, or fundamentally different contacts. This corrected theorem uses Vojta within the full supplied regime; it makes no ordinary-abc-only obstruction claim.

## 3. Simplify the effective ramified-cover proof

The effective 47 theorem a60f52b used the supplied bounded Lang hypersurface assertion. That extra assertion is unnecessary if the supplied explicit fixed-degree Vojta statement is already assumed. Keep its geometrically decomposed covers, Kawamata finite etale q:Y'->Y and dominant map to general-type W, and the effective degree/discriminant bounds d_*,D_* from spreading out q. Replace W by a smooth projective resolution; remove the proper image where the birational inverse is undefined, and work on its dense identified open. These boundary points are already treated by the same proper-image/finite-orbit method.

On the resolution K_W is big. Choose a computed very ample divisor A and find an integer m>0 and effective E with m K_W linearly equivalent to A+E by searching sections of mK_W-A. Bigness guarantees termination (Kodaira's lemma); regular sections, their divisors and the linear equivalence are effective algebraic data. Away from Supp(E) get h_K>=h_A/m-C with computable C by effective Weil metric comparison.

Reopened the exact supplied VojtaConjecture.lean, SHA-256 of archive 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796. Use D=0 and the explicit fixed-degree clause of VojtaExplicitWith, with r=deg q over the fixed L (or any larger computed bound), B_ex=threeFold(g+r*[L:Q],floor(1/epsilon)), 0<epsilon<min(1,1/(2m)), computable modulus N from the preceding proof, and its proper bounded-polynomial exceptional set. The exact error is logRoot(F)+B_ex+weilTerm(S,epsilon,N), bounded explicitly by log D_*+B_ex+weilTerm. Thus off this computable proper exceptional locus and E, h_A<=2m times a computed constant. Northcott is effective for points of bounded degree and height in a projective embedding: bound their coordinate minimal polynomials via the standard symmetric coefficient bounds and enumerate finitely many algebraic points. Their union with the exceptional set, E and the birational boundary is a computable proper closed set on W (project down from the resolution). The finite maps and the surjective product factor then give a computable proper closed image in S containing all actual ramified lifts. Use the existing effective enlarged-field orbit lemma to bound their indices.

The qualitative version is the same with VojtaBothDegrees, bounded degree/discriminant, and qualitative Northcott; no separate weak Lang assertion is needed. This simplifies the assumptions for the specified 47 result to explicit Vojta, effective plane Mordell, explicit abc and the inherited arithmetic inputs. It does not claim that Vojta is proved, nor that the enormous algorithm has been implemented. The original bounded-hypersurface route remains an alternative. This is a strengthening within the regime called **conditional on Alpöge's**, not a new unrelated record class.
