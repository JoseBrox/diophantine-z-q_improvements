# Seventeen coordinates: folding the Lucas-free amplifier into the Sun–Li cover

## Scope and theorem

Retain the arithmetic inputs of Sun–Li, [Z is Diophantine over Q with 19 unknowns, v1](https://hexagonmath.org/pdf/2612.00115v1), in the precise sense of the [nine-contact audit](../../pole_parameters/sun_li_shared_cover_20261202/README.md): the cyclic carrier and trace-height estimates, five-contact exponent-24 height bound, fixed-length position-dependent prime supplier, pointwise 2-converse/finiteness implication for the coefficient-five twist, and Bhargava–Burungale v2 Lemma 2.2. The earlier arithmetic input checks are not independent proofs of these premises. Use the same curve K=Q(sqrt(2)), E:y^2=x^3-(3-sqrt(2))^2 x, and the same generator P of the cyclic image of fixed even multiplication [m] as in Sun–Li §2.

Under the weighted odd-mass hypothesis (WM) below, there is an unrestricted-degree defining polynomial with **17 total rational coordinates (16 existential)**. The hypothesis (OM) of the [18-coordinate route](../mixed_pole_odd_mass_20261125/README.md) implies (WM) on the same carrier. For the comparison between carrier conventions retain the old rank-one description E(K)=Z R_0 + E(K)[2], R_0=(1+sqrt(2),2sqrt(2)); the old generator is 2R_0 up to sign, and the new generator is a fixed nonzero integer multiple of it. Uniform OM transfers to its subsequence of indices. No proof of WM without an additional mass premise is supplied, and the present theorem also uses the Sun–Li-specific arithmetic inputs. Thus this does not replace the non-mass 20- or 22-coordinate results or the old 18-coordinate result under its own distinct premises.

The improvement folds four valuation sources into the three-source cover by a common twist and reuses a single terminal BB predicate. One extra normalization coordinate is used; this is essential to the completeness proof given here. The exact finite coefficient prescription is below; its sufficient constants are ineffective, and no expanded polynomial or degree bound is claimed.

## 1. Weighted mass and the amplifier

For Q=[c]P, c nonzero, write y(Q)=y_0+y_1 sqrt(2). Fix an odd positive integer s and epsilon in {1,2}, and set

$$
\ell=y_0^s+\epsilon y_1^{s+2}.
$$

Guard ell nonzero. Outside a fixed finite set S of rational primes containing the bad and ramified primes, define

$$
L_s(c)=\sum_{\substack{p\notin S\\v_p(\ell)<0,\ v_p(\ell)\ {\rm odd}}}(-v_p(\ell))\log p.
$$

(WM) asserts that for some fixed s, epsilon, C>0, eta>0 and c_*, every |c|>=c_* with ell nonzero satisfies L_s(c)>=C|c|^eta. No positivity condition on c is required. The set S may be enlarged by any fixed finite set: at a fixed prime the denominator depth of [c]P is O(1+log|c|), by multiplication into a fixed deep formal subgroup and the local logarithm. The minimum of the rational component valuations of y is bounded below by minus three times the maximum depth, outside the fixed ramified primes. Thus the loss in L_s at any newly excluded good prime is O(1+log|c|).

For OM with maximum depth bound d take s=6d-1. If the maximum odd depth is a<=d, the minimum of the two rational ordinate-component valuations is -3a (integral basis at a good unramified odd prime). If y_1 attains that minimum its (s+2)-power strictly dominates. Otherwise the s-power of y_0 has strictly smaller valuation, since v(y_1)>=-3a+1 and s>6a-2. In either case v(ell) is odd negative with absolute value at least 3sa. This proves OM => WM for either fixed epsilon. The proof does not claim that the logical implication is strict. Unlike OM, WM does not truncate the counted depths.

For T=[j]P, j nonzero, let z_E=-x/y. Use the actual amplifier functions of the [18-coordinate source](../mixed_pole_odd_mass_20261125/README.md):

$$
Z_\ell=\ell^2/x(T)^{24},\quad \chi=(1+Z_\ell)^{-1},\quad
F=z_E(T)/z_E(Q),\quad J_\ell=F^2/(\ell^{-1}+F^2),\quad
C_\ell=2-\operatorname{Tr}_{K/\mathbb Q}(\chi(1-J_\ell)).
$$

All denominators are guarded. At a good odd prime with nu=v_p(ell)<0 odd, the two expressions chi and J_ell are integral at every slot, with residues in {0,1}, by distinct valuation parities (v(Z_ell) is twice an odd integer). If v_p(C_ell)>0, both residues of chi(1-J_ell) are 1 at split primes, and the inert trace likewise forces residue 1. Hence T is formal at every slot and 2v(F)>-nu there. Some slot of Q is formal, since a negative ell valuation requires an ordinate component pole. At such a slot the formal-logarithm identity gives v(F)=v_p(j)-v_p(c). Consequently p^{floor(-nu/2)+1} divides j, and

$$\log|j|\ge L_s(c)/2.$$

This needs only a tag-one test on C_ell, not a separate amplifier pole and not a bounded-depth condition. For fixed Q and ell, making T sufficiently deep at any prescribed finite set of places makes C_ell arbitrarily small there. This is the ordered completeness mechanism of the old amplifier.

## 2. Five points and the folded scale

On the nonzero input branch use the five point charts N,B_0,T,H,U in the cyclic image [m]E(K). Write N=[n]P, Q=[M]B_0=[c]P, T=[j]P, H=[h]P, U=[u]P. Here M is a fixed sufficiently large positive integer, and Q is a computed point, not another chart. Keep nonidentity and logarithm/comparison guards of Sun–Li §2. In particular |c|>=M, n,j nonzero, and H and H-[64]P are nonidentity. Set

$$
\beta=X^2,\quad b_0=2401+343\beta,\quad
r_0=b_0(b_0-1)(32b_0+343),\quad
r=\mu_r r_0,\quad L_g=\mu_g\ell/(1+\ell)^2 .
$$

The nonzero rational multipliers mu_r,mu_g range over finite menus of signed squarefree products of a fixed finite set S of primes; mu_r is positive. They implement the finite squareclass normalizations in §6 below. Guard ell != -1 and all raw source denominators. In particular r>0 and r0 is an integer for integral X. In soundness outside S every multiplier is a unit.

Let rho=kappa r for a fixed positive integer kappa supported on S; its choice in completeness is given below. Write R=Tr(x(N)+x(Q)+x(T))/2, and B=max(1,|n|,|c|,|j|). The retained trace-height bound gives B^2 << 1+h(R). Positivity at both embeddings follows from the carrier being in the doubled subgroup. The ordinate height and rational-component projections give h(L_g)=O(1+c^2), uniformly over the finite multiplier menu.

Use a sufficiently large fixed positive integer D and the new scale

$$
V=R^D,\qquad Y=L_g V^2,\qquad W_0=\frac{Y}{(1+Y)^2},\qquad
A=\left(5(1+\rho^2)\frac{W_0^2+\rho}{W_0^2+(1+\rho^2)\rho}\right)^2.
$$

All divisions, A and R are guarded nonzero. For reduced Y=a/b, the numerator ab and denominator (a+b)^2 are relatively prime, and max(|ab|,|a+b|^2)>=max(|a|,|b|)^2/4. Thus h(W_0)>=2h(Y)-log 4. Proposition 4.1 of Sun–Li gives h(A)>=4h(W_0)-10h(rho)-O(1). Since h(Y)>=2D h(R)-h(L_g), taking D large enough to absorb h(L_g) by the trace-height bound proves

$$
 B^2\ll 1+h(A)+h(r).
$$

All constants are independent of X, the point indices, and M. At p outside S with odd v_p(r), that valuation is positive: poles at the denominator of X have even depth. Hence rho has positive odd valuation, and the exact scale identity of Prop. 4.1 gives A congruent to 25 mod p, a unit, regardless of W_0. Also, at any prime where rho and 1+rho^2 are units and v_p(L_g) is odd, v_p(Y) is odd and v_p(W_0)>0, so A congruent to 25 there. At positive real rho,L_g,R the scale is a square greater than 25.

### Independence of cross coefficients, without a shift coordinate

For fixed positive rho,L_g consider A as a rational function of V. For each distinct nonzero ratio d=theta'/theta of the nonzero five-contact positions below, the four zeros of the source A_rho(w)-d are simple, finite, nonzero and disjoint from the zeros for other ratios (Sun–Li §4.1; positive ratios <16). The degree-four map V -> L_g V^2/(1+L_g V^2)^2 has critical values only 0,1/4,infinity. Thus at least three of those four zeros have four simple inverse images, giving at least twelve distinct simple zeros of A(V)-d. No other ratio contributes at those zeros. For each nonempty subset of ratios and each member of any prescribed finite constant squareclass space, the corresponding square-root equation defines a curve of genus at least five after normalization. Faltings gives only finitely many rational V satisfying it. Therefore all but finitely many V have independent classes [A(V)-d] modulo the prescribed finite space. This proves precisely the cross-coefficient independence needed in §7, while preserving the scale congruences at both the scalar and amplifier supports.

## 3. Cover and parity routing

Use one rational slope eta_0 and the nine-contact charts of the earlier refinement. Let Tset={0,-1/2,-1,1/2399,-32/407}, F_5(t)=product(t-theta), F_4(t)=F_5(t)/t, and put

$$
t_0=\eta_0,\quad t_1=A\eta_0,\quad
R_0=\frac{F_5(t_0)}{(t_0-3)^6},\quad
R_1=\frac{A^{-4}F_4(t_1)}{(t_1-3)^6},\quad
G_1=\frac{F_4(t_1)}{(t_1-3)^4}.
$$

Guard all raw contact functions and denominators nonzero. Use the same five-contact bound for both t_i, at the five finite positions Tset. The infinite contact occurs only in the scalar configuration. Enlarge S by the fixed coefficient/difference primes, by the nonzero differences of the two lists and normalizers at A=25, and by the fixed source exceptions. These choices do not depend on the input or points.

Use one rational cover coordinate z and three finite roots

$$
u_s^2=rL_g(z+3),\quad u_0^2=-R_0L_g(z-1),\quad
u_1^2=-5R_1L_g z .
$$

Guard all three squares nonzero, and z != 2, 1+F_z !=0, where F_z=z(z-1)(z+3). At a good prime outside S let (a,b,c_1,g) be the valuation parities of (r,R_0,R_1,L_g). If a=1 then A=25 mod p; the contact/pole positions in the two lists are disjoint except the zero position, omitted from R_1. At a polar slope R_0 has valuation -v_p(t_0), R_1 even valuation. Thus a=b=c_1=1 is impossible. More precisely, if a=c_1=1 then R_0 is a unit, and if a=b=1 then G_1 is a unit. The latter includes polar slopes because its numerator and denominator have equal degree. The fixed exclusions ensure the same assertions at finite contacts.

The cover parities are (a+g,b+g,c_1+g) modulo two. For integral z the possible parities are zero or a singleton, because the three contacts are distinct; for polar z they are zero or all three. This leaves exactly the following eight cases, checked independently in the verifier:

| raw (r,R_0,R_1,L_g) | folded parities |
|---|---|
| 0000 | 000 |
| 0001 | 111 |
| 1000 | 100 |
| 0111 | 100 |
| 0100 | 010 |
| 1011 | 010 |
| 0010 | 001 |
| 1101 | 001 |

In particular the only invisible pattern is the zero pattern, every odd scalar source reaches a finite branch, and every odd growth weight reaches a finite or infinite branch. Define

$$
g_i(z)=\frac{\prod_{j\ne i}(z-c_j)}{(1+z^2)(z-2)},\quad
(c_s,c_0,c_1)=(-3,1,0),\qquad
g_\infty=\frac{F_z}{1+F_z}.
$$

At singleton i its own gate has valuation zero, the other finite gates and g_infty have positive valuation (a pole of 1+z^2 at the active contact can only occur at excluded fixed primes). At the all-three pattern z has negative odd valuation, all finite gates have positive valuation, and g_infty is a unit.

## 4. One scalable product detector

The scalar list is the six rational components of the three functions 1/x(H), 1/x(Q), z_E(Q)/z_E(H). Tag them 1,1,1,1,k_s,k_s, with fixed k_s chosen so that 24/k_s<eta in WM. Adjoin C_ell of tag one to this list, obtaining seven scalar/growth tests. The ordinary list is exactly the one-role input list of Sun–Li (2.9)–(2.10), with the original safe precisions: V_0=H-[64]P, V_1=U-[64]N, the four reciprocal-abscissa tests on H,V_0^sigma,U,V_1^sigma (tag one), the difference of the two order-528 truncated logarithm quotients (tag 528), and the primary quotient minus beta (tag 16). Its proof is Sun–Li Lemma 2.1: comparing both slots, at least one of the indices h,h-64 is a p-unit, and subtracting the multiplied quotient congruences extracts n-beta. With all these tests at their tags one obtains v_p(n-beta)>=16. Use the same logarithm polynomials and guards; this does not assume exact multiplication for arbitrary witnesses.

For each ordinary test D_i with tag k, its slope-j normalization is D_i/(t_j-3)^{2k+1}. Route test occurrences with rational raw gates as follows:
- source s: seven scalar/growth tests with gate g_s; both ordinary slope lists with gate g_s r;
- source 0: both ordinary slope lists with gate g_0; seven scalar/growth tests with gate g_0 R_0;
- source 1: slope-one ordinary list with gate g_1; seven scalar/growth tests with gate g_1 G_1;
- infinity: C_ell with gate g_infty.

This gives 19+19+13+1=52 factors. The extra R_0,G_1 gates are used at ordinary contacts for completeness and are units when the scalar parity needs the complementary branch.

Introduce one ordinary nonzero rational q. Let J_*=(4/101)^2, and put

$$
\mathfrak d=5rR_0R_1 L_g,\qquad J=\mu_J\mathfrak d q^2,\qquad
U_*=(J_*-J)/(J_*+J).
$$

The finite positive integer menu mu_J represents every local pair of squareclasses at 2 and 7 (CRT). Include its prime supports, 101 and the primes of the fixed constants, in S. Let D_S=product_{p in S}p^2. The clip and gate are

$$
\mathcal C_J(a)=a^2/(1+Ja^2),\qquad
\mathcal G_J(a)=a^2/(a^2+J).
$$

For every occurrence (test a, tag k, raw gate G) take a factor

$$
1+J^{1-4k}
 \bigl[U_*\,\mathcal G_J(D_S\mathcal C_J(G))^{2k+1}\,
 \mathcal C_J(a)\bigr]^2.
$$

Multiply in K to form W, and set Theta=Tr(W^{-1}), b=112J/Theta^2. Guard nonzero J, W, Theta and all divisions. The single terminal predicate is BB v2 Lemma 2.2:

$$
Z_p^2=(1-b)(v^4-b^2)(w^4-b^2).
$$

Here v,w are two ordinary rational parameters and Z_p is finite (zero permitted). All nonzero guards are on denominators, points or raw sources, not on the numerators of tests or gates.

For soundness take any p outside S with odd depth d=v_p(J). At each slot the inverse of each factor is integral with residue 0 or 1, since its second term has odd valuation if nonzero. The terminal negative-odd-valuation exclusion gives d>0 and v_p(Theta)<d/2. Hence at some slot v_p(W^{-1})<d/2; each factor there has valuation >-d/2. For a raw gate with v_p(G)<=0, the outer gate and U_* are units (J_* has even valuation). Since v_p(C_J(a))=max(2v_p(a),-d), the factor inequality implies v_p(a)>(k-3/8)d, hence at least k. The assertion includes zero tests. In the case d=1, if the gate is inactive (v_p(G)>0) or its test has valuation >=k, the factor is congruent to 1. At a fixed p in S with d=1 the suppressor D_S makes the outer gate have valuation >=1, even for an arbitrary raw gate pole; the power 2k+1 ensures every factor is congruent to 1. These inequalities are also verified over a finite grid in check.py. The argument, not the grid, proves their full valuation ranges.

The folding table and the routing show:
* At odd r outside S, all six scalar tests reach their tags, because on complementary branch 0 or 1 the extra gate R_0 or G_1 is a unit. Since they are rational components, both slots of the scalar points are formal, and the logarithm ratio gives p^{k_s}|c.
* At every negative odd ell outside S, the amplifier C_ell has an active gate: this includes the infinity branch and the two complementary scalar/growth branches. Thus log|j|>=L_s(c)/2.
* At an ordinary odd-depth contact with r a unit outside S, the corresponding slope's normalized list is active: either its own singleton or the scalar complementary branch. For the zero contact of t_1 omitted from R_1, v_p(t_1)>0 odd implies v_p(t_0) odd since A is a square. Whether t_0 is zero-mod-p or polar, R_0 has odd valuation and the slope-one list is included in source 0 or its complement. At the relevant contact its normalizer is a unit. This proves p^{16}|num(beta-n) for nonzero beta-n at every such prime.

The parity of J is the sum of the four raw parities, hence odd at each nonzero admissible pattern. No condition on the normalization q's height was used.

## 5. Height contradiction

At the scalar five-point contact coordinate b_0, infinity and 2401 have even positive depth whenever they occur outside S; the remaining three odd contacts are exactly the odd valuations of r. The retained exponent-24 bound and scalar tag imply

$$
 h(\beta)\ll 1+|c|^{24/k_s},\qquad h(r)\ll 1+h(\beta).
$$

Suppose N_res=|num(beta-n)|>0. The ordinary contact radicals, with all fixed exclusions, may omit the variable primes at which r is not a unit for the local extraction, but not for the height theorem: their total product is at most exp(2h(r)). Therefore each full radical is at most exp(2h(r)) N_res^{1/16}. Applying the same five-contact bound to t_0,t_1 gives h(t_i)<<1+exp(48h(r)) N_res^{3/2}. Together with the scale height estimate and h(A)<=h(t_0)+h(t_1) this yields

$$
 B^2\ll 1+h(r)+\exp(48h(r))N_{\rm res}^{3/2}.
$$

Since N_res<=(B+1)exp(h(beta)), taking logarithms gives log B<<1+h(beta)<<1+|c|^{24/k_s}, with a uniform constant. But WM and the amplifier give log B>=C|c|^eta/2 for all sufficiently large |c|. Since 24/k_s<eta, take M larger than the fixed contradiction threshold. Then N_res must vanish, beta=n is an integer and X is an integer. The separate branch X=0 is included by multiplying the final defining polynomial by X.

## 6. Ordered preparation of scalar and growth supports

Here the change of prime pattern, not just its finite graph, is necessary. We provide it relative to the retained Sun–Li prime supplier. Start with a fixed core S_0 containing its fixed exceptions and the coefficient/difference, normalization and small-prime supports specified above. Choose two disjoint sets of fixed marker primes outside the core, one for each of the 16 profiles ((-1/p),(3/p),(2/p),(5/p)) in bit notation, for the scalar and growth weights respectively. Include two additional growth markers of zero profile. Choose all sufficiently large for the nine-position character estimate of Lemma 4.3; their existence is Dirichlet/CRT. S is the union of the core and markers. These markers are excluded in soundness but those having odd prepared valuation participate in the support sign prescriptions, not in the polar-slope core congruences.

For nonzero integral X choose n=beta, and normalize r by a finite product mu_r of core and scalar marker primes and, if necessary, growth marker primes. The target squareclass is 2 times the product of a set B of odd primes, disjoint from the core and growth markers. Toggle each core prime as needed, and toggle the scalar markers to make the parity of the number in each profile zero except for the four profiles

$$
(0,0,1,0),\quad(0,1,0,0),\quad(0,0,0,1),\quad(1,1,1,1),
$$

which must be odd. Partition B into four nonempty groups of these respective aggregate profiles, by placing the excess same-profile pairs in any group. This is the finite normalization of the earlier source with separate marker sets. Put kappa equal to the product of all growth markers, so rho has positive odd depth there; r has even nonnegative depth at those primes.

Fix a preliminary nonidentity H in the deep formal groups at B with index divisible by 64 and with the ordinary finite guards. Select Q=[c]P, c a multiple of M, arbitrarily deep at B relative to this H. Impose even ell valuation at every prime in Supp(rho(1+rho^2)) outside the growth markers and core. This parity adjustment is possible before T or the contact primes are chosen. Indeed, at each fixed good odd p take a fixed integer m_p so [m_p]P is sufficiently deep at every slot. As c=m_p u tends to zero p-adically, the two rational components of y(Q) have Laurent expansions whose leading terms are constants times u^{-3}, with at least one constant nonzero; the remaining terms have positive order in u. This follows from the isometric formal logarithm and the short j=1728 equation. If the leading coefficient of y_1 is nonzero, the leading term of ell has order -3(s+2), otherwise -3s. Both are odd; for sufficiently large v_p(u), the ell valuation is a fixed constant minus this positive odd integer times v_p(u). Either parity is achieved at arbitrarily large depth. The assertions hold also in the unramified nonsplit case by expressing the local Laurent coefficients in the integral quadratic basis. CRT allows these finitely many parity and depth choices simultaneously with M|c. At B, the scalar tests achieve their tags in an open neighborhood of the preliminary H.

Now choose mu_g (including sign) from a fixed finite menu supported on the core and markers, with L_g>0 and squareclass the product of the primes of a nonempty set G disjoint from B and the core. Kill all odd valuations on the core and scalar markers, and adjust growth markers so the number of primes in every profile is even; if necessary activate the two extra profile-zero markers. All other primes of G lie outside Supp(rho(1+rho^2)) by the preparation of ell. In particular L_g has square local class at 2,3,5. The scalar and growth sets have disjoint support, and at every p in their union the new scale is 25 modulo p: for B and growth markers use the positive odd rho valuation, at the other growth primes use the odd L_g valuation and rho and 1+rho^2 units.

Choose T=[j]P sufficiently deep at B and G to make C_ell satisfy tag one, and avoid the finite point/function guards, increasing j in the resulting index progression. The fixed Q,ell,L_g do not depend on T. The trace height grows unboundedly along this progression, so R^D escapes every finite set. By §2 choose T also so that all cross-coefficient classes are independent modulo the finite span of the core, marker, scalar and growth supports and the fixed coefficient primes. Now fix all roots N,Q,T and the scale A before selecting any denominator, slope, or ordinary contact primes. This is the required noncircular order.

## 7. The enlarged Selmer graph and the actual prime pattern

The twist level for the folded cover is d_E=5rR_0R_1L_g^3. In the Kummer coordinates ([x+3d_E],[x-d_E]) its class is ([5R_0R_1],[-5rR_1]); the torsion pair ([3],[-d_E]) at x=-3d_E switches to the positive class (Sun–Li (6.3)). Multiplication by this pair gives ([15R_0R_1],[R_0L_g]), the class used in the normalized Lemma 6.1 test. Both classes are equivalent modulo rational 2-torsion.

Retain the denominator D_eta=2 D_0 product(a), with D_0 congruent to 83 mod 120 and profile-zero auxiliary primes a congruent to 1 mod 120. The exact nine-position prime pattern is

$$
\eta_0=u/(D_\eta\Lambda^2 w_0^2),\quad
I_i=u-D_\eta\Lambda^2\theta_i w_0^2\ (0\le i\le4),\quad
J_j=u-D_\eta\Lambda^2(\theta_j/A)w_0^2\ (1\le j\le4).
$$

Here u,w_0 and Lambda are chosen witnesses/clearing constants in the prime theorem, not additional ordinary coordinates. All nine values are distinct primes of zero profile, by the source norm congruences (in particular 1 modulo 120). As in the previous nine-contact refinement the exact squareclasses are

$$
[R_0]=[D_\eta\prod_i I_i],\qquad [R_1]=[\prod_j J_j].
$$

Indeed the remaining factors are respectively the squares of Lambda*w_0/(u-3D_eta Lambda^2 w_0^2)^3 and D_eta Lambda^2 w_0^2/(Au-3D_eta Lambda^2 w_0^2)^3. All supports of B,G,D_0,auxiliaries and selected primes are disjoint. Thus the positive squarefree representative of d_E has residue 17 modulo 24, and the folded sources have the same local classes at 2,3,5 as the old nine-contact source.

The compressed graph now has 16 vertices ordered (5,B_1,B_2,B_3,B_4,D_0,G,I_0,...,I_4,J_1,...,J_4). Its profile vectors (s,lambda,t,phi) are
(0,1,1,0) at 5, the four specified scalar profiles at B_i, (1,0,1,1) at D_0, and zero at G and contacts. The exponents of the two normalized target coordinates are the following (u,v) labels: 5:(1,0), B:(0,0), D_0:(1,1), G:(0,1), I:(1,1), J:(1,0). With delta=epsilon=1, the equations of Sun–Li Lemma 6.1 are

$$
Ku+D_\lambda v=\lambda+t,\quad (K+D_s)v=t,\quad
(s+\lambda)^Tv=1,\quad s^T(u+v)=0,\quad
(s+t)^Tu=t^Tv.
$$

Here K is the directed Laplacian of the Legendre-bit graph (row sums zero), D denotes the diagonal matrix of its vector, and reciprocity is K+K^T=ss^T+D_s. The required ranks are 15 and 16 for K and [K|lambda].

Prescribe the following fixed edges: from 5 use phi; B mutual edges zero; B_i to D_0 are e_i with even sum, B_i to G are arbitrary bits g_i; D_0 to all contacts are 1. The I internal block is the five-contact block O=(01111,10110,11011,11100,10100) from the previous audit. The J block is its minor omitting 0, and the I_0/J row is the first row of O off the diagonal. The remaining 62 edges are the five B/G rows to the nine contacts, the four-by-four cross block away from I_0, and D_0 to G. Reverse edges are determined by reciprocity. The accompanying checker constructs and verifies one solution of all target and reciprocity equations and both ranks for each of the 8*16=128 possibilities (e,g). Its search for a suitable element of the affine space is deterministic with a fixed seed; every returned matrix is checked by exact binary elimination, with failure if any boundary case is missing. This is a finite exhaustive boundary certificate, not a probabilistic rank assertion.

### Lifting the graph

Contract each B_i group and the G group by the profile-zero degree-two denominator auxiliaries of Sun–Li Lemma 6.5 (the actual primes are chosen later). All members of a contracted group have identical target labels. The degree-two auxiliary has label (1,1), and its row equation holds because the two endpoint labels coincide. After contraction the B-B bits are symmetric since only one aggregate B profile has s=1. Use the degree-three auxiliary of Lemma 6.5 for each nonzero B-pair bit, attached to representatives of those two groups and D_0. It cancels that bit and toggles two B-D_0 bits. Start the direct B-D_0 bits at zero; their final aggregate e has even sum. The degree-three auxiliary label (1,1) satisfies its row equations, since the B labels are (0,0) and D_0 has label (1,1). Leave the B-G bits as the arbitrary aggregate g. The degree-two and degree-three Schur complements increase both ranks by exactly the number of eliminated vertices in reverse.

Choose D_0 after this calculation by Dirichlet/CRT, giving its prescribed direct symbols with B and the certificate's D_0-G aggregate (the G aggregate profile is zero, so reciprocity introduces no obstruction). Choose the auxiliaries successively with their required Legendre bits against all the fixed support vertices, D_0 and previously chosen auxiliaries, all profile zero. Their symbols against contacts will be zero, as in the source congruences. Avoid the support of the cross coefficients and all previously chosen primes. This uses only finite congruences before the prime-pattern counting limit.

To see explicitly that the scalar/growth contact bits lift, for a physical B/G prime p let a_p=sum W_pq(u_p+u_q), b_p=sum W_pq(v_p+v_q) over noncontact edges, with W the Legendre-bit adjacency matrix. For B (u=v=0), the required row sums toward I,J are respectively t_p+b_p and lambda_p+t_p+a_p+(t_p+b_p). For G (u=0,v=1), the required J sum is t_p+s_p+b_p and the I sum is t_p+a_p+(t_p+s_p+b_p). These follow by substituting the I and J labels into the two row equations. Summing in each group gives the certified compressed row sums: the contraction operations cancel internal terms and give exactly the specified B-D_0 toggles. The elementary binary row/column margin construction therefore lifts each group row to its physical primes with the prescribed individual row sums and compressed column sums. The contact equations survive because group labels are constant; the D_0,5 and auxiliary equations also survive. Thus the physical graph satisfies the same target conditions and both requisite ranks. This explains why checking only a 16-vertex matrix without the lift would not suffice.

### Realizing the bits by nine simultaneous prime positions

The cross-coefficient independence proved in §2 supplies the private primes of Sun–Li Proposition 5.2 before denominator selection. The ratio set is the same as in the earlier nine-contact proof; at each private prime the matching-cluster construction gives the desired independent cross bits. At B and G, A=25 mod p, so all nine residues are distinct. The character estimate in Lemma 4.3 gives the prescribed nine independent norm signs, compensating the common multiplier D_eta Lambda^2, while avoiding the two normalizers and the roots. Enlarge the fixed core at the outset so the estimate still has positive margin after these finitely many exclusions. The prescribed nonzero norms admit Gaussian lifts with both order norms nonzero. At D_0 use norm 2; at all auxiliaries use norm 1. At the remaining core and coefficient primes use the same local congruences as the nine-contact proof, including the rays at 16 and 7; any marker used in B or G receives the support-sign prescription rather than the core polar prescription. All other fixed primes receive a compatible nonzero norm. The within-list and I_0/J bits are precisely those supplied by the unchanged coefficient factorization. The independence space includes B,G and all fixed coefficient supports, so private primes do not conflict with their sign prescriptions.

Before applying Proposition 4.4, fix preliminary H in the scalar index progression, and U=[n]H, avoiding the finite set of point/test guards. At D_0 and the denominator auxiliaries fix a sufficiently small local neighborhood of these two points; their ordinary raw test values are bounded below in valuation. Take w_0 sufficiently polar in the slope prescription at these primes to make both ordinary normalized lists achieve every tag, at both slots. Since A is already fixed, this is possible by the exponent 2k+1. Include the relevant local index modulus and prime order avoidance in the finite Gaussian congruences. Apply precisely the retained fixed-length prime theorem with k=9. This gives arbitrarily large distinct prime values and eta_0>3 satisfying the prescribed norm signs and exact factorizations; no variable prime position is used before its coefficient is fixed.

With these selected primes, finish the simultaneous local preparation by the source §12 generalized CRT for h, keeping the scalar and denominator neighborhoods and the index divisible by 64. Use h congruent to 0 modulo the lcm of the first reduction orders and 64 modulo the lcm of the conjugate reduction orders. Their gcd and odd-order avoidance are exactly those of the source proposition with fixed length nine. Put U=[n]H. At each selected prime the six ordinary tests meet their tags in the designated slot since the two truncated logarithm quotients agree with n. Both normalizers are units there. The nonselected fixed places used in the scalar and denominator preparations keep their bounds. No separate free index or U multiplication witness is needed. This completes the actual prime-pattern step under the stated prime-supplier premise.

By the physical rank calculation and the unchanged local 2,3,5 tests of Lemma 6.1, the normalized target class lies in a 2-Selmer group of dimension three. Sun–Li Corollary 6.7 (with its retained pointwise 2-converse/finiteness input) supplies a nontorsion rational representative of the cover class. It is not a 2-torsion class, as follows also from its distinct nonempty B,I,J supports. At each singleton odd prime, Lemma 9.1 moves odd multiples towards the corresponding torsion contact. At each prime of G all three folded sources are odd; the Kummer parities are (0,0) since both defining products contain L_g^2. The four local classes are distinguished by parities at such odd twist primes, so the representative is in 2E_d(Q_p), hence in the nonsingular reduction group. Odd multiples divisible by sufficiently large powers of p move it arbitrarily deep into the formal group. In the normalized x/d_E coordinate this is a pole of negative odd valuation. Thus we may simultaneously arrange all the finite-branch and infinity-branch gate depths by one odd progression. Avoid the finitely many cover guards. The rational point yields the three required squares. All singleton preparations and the added infinity preparation are on one and the same rational point.

At B the scalar and growth tests pass; the factor r in the ordinary raw gate makes it inactive. At G only the infinity growth test is active and C_ell is deep by construction. At the selected I/J primes the ordinary tests pass in one slot; the R_0 or G_1 gates have positive valuation, suppressing the scalar/growth list. At denominator primes of odd R_0 the slope is polar, R_0 has positive valuation and the ordinary normalized tests have already been prepared. At all these primes increasing the cover movement suppresses every other raw gate, even with arbitrary fixed test or raw gate poles. The actual scalar/growth support primes have slopes avoiding both contact lists and normalizers, so this step uses no unproved sign condition. There are no foreign odd primes outside S and the stated sets, by the exact squareclass identities.

## 8. Normalization and terminal completeness

For the completed tuple before q is chosen, mathfrak d is positive (eta_0>3, A>25 and L_g,r positive). Choose mu_J from its fixed menu so that mu_J mathfrak d has square local class at 2 and 7. By rational weak approximation choose nonzero q with v_p(J)=1 at every odd-valuation prime of mu_J mathfrak d other than 2,7; these are finitely many exact integral-depth constraints on v_p(q). Also arrange J arbitrarily close to J_* at the real place and at 2 and 7. The latter is possible because J_* and the normalized raw class are local squares there. No new odd support is introduced by q. At all exterior odd primes the active tests meet their tags and the other gates have positive valuation, and therefore W^{-1} has residue 1 in the prepared slot, 0 or 1 in the other (or trace twice 1 at inert primes). Theta is a unit, so b has positive valuation one. At any other fixed odd prime different from 7 of odd J valuation, D_S ensures both slots have inverse product residue 1, giving positive b valuation as well.

At J=J_*>0 all clip/gate denominators are nonzero: every field argument has real embeddings, their squares are nonnegative, and the same nonzero algebraic numbers remain nonzero locally. Since U_* vanishes, W tends to 1 and Theta to 2. Thus b tends to 28J_* at these three places. Choose the approximation so that 0<b<1, v_2(b)=6, b has local squareclass 7 at 2 and positive valuation at 7. At all primes outside 2,7 with even v(J), b has even valuation; at the odd primes it has nonnegative valuation as just proved. Thus b has square denominator, with positive squarefree representative congruent to 7 modulo 8, and satisfies the BB dyadic-depth bound. The actual BB theorem supplies v,w,Z_p. Nonzero denominators can also be maintained by the real open condition. This proves all-integer completeness for the folded predicate.

The adjustable square normalization is what allows arbitrarily large raw source depth, particularly at the growth support and denominator primes, while tests need only their fixed tags. It also avoids having to control the real and dyadic arcs of the older three-source normalization simultaneously.

## 9. Exact compilation, count and limitations

Fix the constants s,epsilon,k_s,D,M as above (the last two sufficiently large), the finitely many exceptional primes, markers and multiplier menus, and the explicit rational functions and tags of §§1–4. In the input-nonzero branch, use the affine-preimage point charts of Sun–Li §13 for the five points, each with two ordinary rational components and finite ordinate choices (rank at most four). Adjoin the three cover square roots and one terminal square root by monic denominator-cleared equations. All other operations, including the fixed multiplications [m],[M],[64], are rational functions with finitely many charts. All identities and nonzero guards are imposed on the same rational character. The guarded finite-algebra compiler of §13 gives a single integer polynomial using one further ordinary selector; finite menus/disjunctions are combined by products of polynomials. Multiplication by X adds the zero input branch. This is an exact coefficient recipe, not an instruction to choose extra rational prime or index parameters in the polynomial. Their occurrence in the proof is exclusively for existence.

| Component | Ordinary coordinates |
|---|---:|
| Input X | 1 |
| Five elliptic point charts | 10 |
| Slope | 1 |
| Folded cover coordinate z | 1 |
| Square normalization q | 1 |
| Terminal BB parameters | 2 |
| Finite-algebra selector | 1 |
| Total | **17** |

The 16-coordinate restriction q=1 preserves soundness but no all-integer realization of that restriction is proved. In particular the raw odd valuations would no longer be normalized to one, and the simultaneous terminal squareclass/real preparation would be lost. The main open arithmetic issue is still proving a sufficient uniform weighted mass lower bound or replacing this growth amplifier entirely. No conditional hypothesis has been removed from the non-mass record. The previous 18-variable OM proof and the 20-variable non-mass Sun–Li route are preserved.

Reproduction: python check.py. This verifies 128 exact compressed Selmer matrices, the eight surviving parity patterns, and the gate inequalities on a finite valuation grid. It does not prove WM, the retained height/prime supplier or the rational realization implications. The full mathematical argument above specifies where each of those inputs is used.

## Continuation

The [normalizer-free continuation](without_normalizer.md) proves a different 16-variable source under the same WM and Sun–Li premises, by redesigning the normalization and detector; it does not assert completeness of the old q=1 specialization. The full-depth two-weight theorem and the unresolved odd-mass gap are recorded there.
