# Twist-dependent height separation: sharper counts at 16 and 107 variables

2026-12-08. **Partial exactness only; no new defining-variable record.** This completes the preceding unfinished twist-height-gap checkpoint. The coefficient specifications are unchanged: [paired scalar quartics](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/c6b98a4c8a5a6fff3c381c2537ec84f075a07fb0/computation/paired_scalar_twists_20261208), [contact-window 16 receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/cc4de7d8d7b6acf5d73e9ef3154256e3cd71ce07/papers/elliptic_divisibility/contact_window16_20261207), and the [genus-two counting checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/93f2113e381cb202bbd2d4161494725143dae210/papers/elliptic_divisibility/genus_two_twist_count_20261208). This proof instead uses elementary twist-dependent height separation and a rank upper bound. In particular the new counting estimates do not require uniform Mordell. All inherited arithmetic qualifications remain; no abc, OM, WM, or new uniform mass assumption is introduced. The joint growth receiver is still conditional for global exactness.

## 1. Fixed split cubic counting lemma

Let F(U)=product_{i=1}^3(U-e_i) with three distinct fixed integer roots, and E:y^2=F(U). Write sf(q) for the signed squarefree integer representing a nonzero rational squareclass. Fix positive rho and A, and C>0. The number of rational u with F(u)!=0, h(u)<=A log H+O(1) and |sf(F(u))|<=C H^rho is

    O(H^rho (1+log H)^s)

for a fixed s depending on the curve and the fixed constants (in particular rho). The O(1) height constant must be uniform. The conclusion counts distinct inputs u. It is not a height-free count or an effective enumeration of all points on finitely many genus-one twists.

**Height separation.** For signed squarefree d, use E_d:v^2=product_i(U-d e_i). The isomorphism E_d -> E over Q(sqrt(d)) sends (U,v) to (U/d,v/(d sqrt(d))), also for d=1 and negative d. Every nontorsion rational point of E_d maps to a point P with rational u=a/b in lowest terms, b>0, nonzero ordinate, and sf(F(u))=d. Indeed F(u)=d (v/d^2)^2. The homogeneous integer

    b product_i(a-e_i b)

represents the same squareclass as F(u), because their quotient is b^4. Thus

    |d| <= product_i(1+|e_i|) H(u)^4.

For the absolute Neron--Tate height normalized by 2 hhat(P)=h(u)+O_E(1), the bound holds on the fixed E over the algebraic closure, not with a twist-varying error. Consequently hhat(P)>=(log|d|)/8-O_E(1). The uniform positive gap for all nontorsion points of degree <=2 on E follows from Northcott and the same comparison: there are finitely many such points of hhat<=1; all nontorsion ones have positive height. Likewise the union of torsion points of degree <=2 is finite. Combining the large-d estimate with this positive gap gives a constant c_E>0 with

    hhat(P) >= c_E (1+log|d|)

for every nontorsion point in the image of E_d(Q), all d. In particular this holds on differences of any two points in the *same* image subgroup; the bound is not asserted for arbitrary differences of degree-two points in different fields. The height theorem used is Silverman, Arithmetic of Elliptic Curves, 2nd ed., VIII.9.3(c,d,e), pp.248--250, checked against https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf ; Northcott is VIII.5. This elementary estimate is weaker than refined explicit twist-height lower bounds but sufficient here. No uniformity theorem for heights on varying elliptic models is assumed.

**Rank.** E_d has full rational 2-torsion (the roots d e_i and infinity), and good reduction outside the primes of 2d times the product of the fixed nonzero root differences: its displayed discriminant is 16 d^6 product_{i<j}(e_i-e_j)^2. The Kummer injection E_d(Q)/2E_d(Q) -> H^1(Q,E_d[2])=(Q*/Q*^2)^2 is unramified at every odd good prime. For clarity, properness extends a point to the abelian scheme over Z_p; the multiplication-by-2 inverse image is finite etale over Z_p, so its Kummer class is unramified. Each of the two quadratic characters has even valuation at such a prime. Hence the image lies in a vector space of dimension at most 2 omega(|d|)+C_E (sign and fixed primes included), and Mordell--Weil gives rank r_d <= 2 omega(|d|)+C_E. This argument also treats d=+/-1 and does not assume BSD or finiteness of Sha.

**Packing and summation.** Work in the free-part canonical-height lattice of the image of E_d(Q) on the fixed E. Its Euclidean norm is sqrt(hhat); every nonzero lattice vector has length at least sqrt(c_E (1+log|d|)). Points under consideration have squared norm O(log H+1). Disjoint balls of half the minimum distance around them fit in a ball of radius enlarged by that half distance. The number of points, including the uniformly bounded torsion multiplicity, is at most

    C0 (1+C1 sqrt((1+log H)/(1+log|d|)))^(2 omega(|d|)+C2).

The formula is valid in rank zero as well. In particular, choose alpha=rho/4. For |d|<=H^alpha use the weaker uniform gap (drop log|d| from the denominator). From omega(n)!<=n and Stirling, uniformly for n<=H^alpha we have omega(n)<=(alpha+o(1))log H/loglog H. Therefore this part of the sum is H^(2alpha+o(1)), which is O(H^rho). For H^alpha<|d|<=C H^rho the base of the packing bound is bounded by a fixed constant T0, and the bound is at most C3 T^omega(|d|) with fixed T. Take integer l>=max(2,T); on squarefree n, l^omega(n)=tau_l(n), the number of ordered positive l-tuples with product n. Summing by fixing the first l-1 entries gives sum_{n<=D} tau_l(n)<=D(1+log D)^(l-1). Count both signs, with D=C H^rho. This proves the claimed logarithmic-factor bound. This split avoids a nonuniform use of log|d| near d=1. It is essential that the rational-point lattice is that of one twist and not the full rank of E over a varying field.

## 2. Quartic: all three pairs, with the extra scalar-tag unit retained

Let k=2^(a-1), in the pinned paired-scalar receiver. Use X=a0/b, H=max(|a0|,b), and the three fixed positive quadratics r_i=A_i+B_i X^2, with (A_i,B_i)=(2401,B),(2400,B),(32*2401+343,32B) and B=2268945*2^20. At exterior primes the positive odd supports are disjoint, and poles have even valuation. On false inputs the parent scalar tag gives

    v_p(j)-v_p(h) >= N v_p(193)+k mu+1

for positive odd depth mu of a single factor, with h,j nonzero integer labels. Thus the product of the exterior squarefree factors to the (k+1)-st power divides |j|. This retains the +1 also used in the previous genus-two checkpoint. The fixed-exception contribution is uniformly bounded. With d_i=sf(r_i)>0, and the inherited uniform bound log Bmax <= (56/5) log H+O(1), we obtain

    d1 d2 d3 <= C H^(56/(5(k+1))).

Some pair has d_i d_j <= (d1 d2 d3)^(2/3). Its product squareclass d=sf(r_i r_j) divides that pair product. The three pairs are an external finite union, not additional quantified choices. For each pair, the fixed split cubic

    F_ij(u)=u(u+A_i B_j)(u+A_j B_i)

has distinct integer roots by the nonzero cross differences. At u=B_i B_j X^2 the identity F_ij(u)=(B_i B_j X)^2 r_i r_j holds. Since a false input is not X=0, all factors are nonzero and the indicated squareclass is d. Moreover h(u)<=2log H+O(1) and at most two rational X map to each u. Apply section 1 with rho=112/(15(k+1)). The count of distinct accepted nonintegers is O(H^rho (1+log H)^s). In particular the exponent changes as follows, with fixed logarithmic factors in both old and new bounds:

| Circuit | Previous genus-two exponent | New exponent |
|---|---:|---:|
| 102 semilocal (a=6) | 56/165 | 112/495 |
| 107 semilocal or joint-growth (a=11) | 56/5125 | 112/15375 |
| 107 pure sparse (a=21) | 56/5242885 | 112/15728655 |

The scalar-tag and comparison estimates remain those of the pinned parent; this is not a proof of their arithmetic premises or of the additional growth hypothesis for global exactness. There is no change in a residual, power-chain length, coefficient, or width.

## 3. Unrestricted: four-contact windows and a three-contact even-denominator improvement

Retain the 16-coordinate receiver with fixed even m>=466, native exponent D0>=1, and its eight normalizations, fixed prime set S, exceptional branches and sufficiently large permitted anchor. Write x=a/b in lowest terms, b>0, H=max(|a|,b), and tau=1+product_{i=0}^{465}(x-i)^2. Its inherited false-input inequality is

    2D0 sum_{i=0}^{m-1} log O_E(a-i b) <= log Bmax
       <= (21/8) h(tau)+O(1) <= (21/8)*932 log H+O(1),

where O_E retains full positive odd depths outside the fixed exceptions. All translated numerators are nonzero on false inputs. Each position occurs four times in the m cyclic windows of length four; one window W has sum at most 4/m of the total. The squareclass d of the monic quartic f_W(x)=product_{i in W}(x-i) is the class of the integer product of its translated numerators, since b^4 is a square. Each factor's squareclass has absolute value bounded by its odd charge times the fixed product of the exceptional primes. Thus

    |d| <= C H^(4893/(m D0)).

For W={r0,r1,r2,r3}, set c_i=r0-r_i (i=1,2,3) and L=product_i c_i. They are nonzero, pairwise distinct integers. Use the fixed cubic

    F_W(u)=product_{i=1}^3(u+L/c_i),
    u=L/(x-r0).

Its roots are distinct integers; the transformation is defined on every false input and injective. The exact identity is

    F_W(u) = (L/(x-r0)^2)^2 f_W(x).

Also h(u)<=log H+O_W(1). Thus section 1 gives the new exponent 4893/(m D0), replacing 14679/(2 m D0), retaining a fixed power of 1+log H. All window choices are used only in the proof. Neither the ordinate nor the twist parameter is a new rational coordinate. No extra genus-one realization premise is used.

There is a stronger bound on inputs with small denominator squareclass, in particular on **all square denominators**, which are the even-depth moving-prime difficulty of this receiver. Take cyclic windows of length three; each position occurs three times. For one such W the total of its three charges is at most 3/m times the full charge. The monic cubic f_W(x)=product_{i in W}(x-i) has three distinct integer roots. Its squareclass is that of b product_{i in W}(a-i b), not that of the three numerators alone: the extra b is essential. For any fixed beta>=0 and C_b>0, on the domain |sf(b)|<=C_b H^beta, we obtain

    |sf(f_W(x))| <= C' H^(beta+14679/(4 m D0)).

Section 1 applies directly, without a change of x. The accepted-noninteger count on this domain is therefore

    O(H^(beta+14679/(4 m D0)) (1+log H)^s).

At beta=0 this includes every square denominator and, more generally, every prescribed finite set of denominator squareclasses. The exponent is half of the previous six-window bound. For large beta use the unrestricted four-window bound instead. This does not exclude all such false inputs; a genus-one twist can have positive rank, and the argument has an essential height cutoff. The earlier finite-sextic-squareclass exactness (via Faltings) is unchanged, and cannot be inferred for individual elliptic twists.

## 4. Projections, scope and independent checks

Both polynomial projections remain those of the pinned parents. Integer completeness: no modification whatsoever to their equations, fixed choices, guards or order of witness preparation; the counting maps do not impose new rational-point existence on integer inputs. Soundness of the partial result: on every false rational zero the original uniform comparison and native/scalar-tag inequalities give the stated charge bounds, then the external maps above are defined on every such x, with nonzero radicands (the root cases are integers). The auxiliary curves are fixed before x, all bad prime exclusions and height constants are fixed, and the union of choices is finite. The inherited group, modular, trace-height, prime-pattern, mixed-class and BB-converse premises retain their original qualifications. In particular the sufficient anchor remains ineffective; no numerical member is promoted. The 107-variable uniform source-growth endpoint remains unproved.

Run `node check.mjs` (standard-library BigInt, no dependencies). This independent exact checker passed 1,080 scalar-pair identities, 8,592 quartic-window transformations and squareclass bounds, 8,592 cubic-window squareclass profiles (including square denominator cases), 6,402 cyclic incidence profiles, 1,074 homogeneous cubic squareclass/height profiles, and 5,370 twist-scaling identities, plus exact rational exponent checks (31,110 counted checks in total). The counts overlap in their input samples; they are arithmetic assertions, not a census of actual elliptic witnesses or independent checks of the inherited global foundations. It avoids the large-integer factorization bottleneck of the preceding unfinished attempt, using exact cross multiplication on the actual large scalar coefficients and factoring only small translated factors. No full repository verification or PDF rebuild: direct git still fails DNS (retested), so this is a separate research branch, not a record-table or main-branch change. No manifest promotion. The master goal of global literal exactness at both widths remains unresolved.
