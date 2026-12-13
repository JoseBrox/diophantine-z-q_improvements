# Why a quadratic hidden square does not give the 34-variable unscaled contact chart

13 December 2026. **New obstruction, not a 34-variable definition.**
We work on the 19-coordinate unscaled carrier and the same three
contact, five matrix and seven terminal coordinates. The count 19+3+5+7=34
includes the input. The first result classifies a natural entire family
of attempted quadratic contact discriminants. The second gives actual
noninteger rational lifts for the surviving affine-linear source model,
under the specified canonical-lift hypotheses. Neither is a general
lower bound on quartics.

## 1. The unscaled source and the space of linear functions

Use the [unscaled gamma carrier](conditional_fibers_20261212/quartic_routes_20261213/gamma19_20261212.md)
with the rank-one curve and generator of
[Alternate Deck](../../papers/conditional_few_variables/alternate_carrier_20261213/gamma_minus_deck_20261212.md).
Write K=Q(sqrt(2)), Gamma=3(7-4sqrt(2))^2, E:y^2=x^3-Gamma x.
The actual difference center is C=[m]R+tau with tau in {O,T_0}.
Let A0=Res_{K/Q} E, which is Q-simple by that group/CM calculation.
Its geometric factors are two elliptic curves. On the nonzero-input
chart the three field variables are
\[
 r=W y(C)/x(C),\quad e=2\Gamma W x(C)/y(C),\quad
 w=W(x(C)^2+\Gamma)/(2y(C)).
\]
In particular D=w+r/2=W x(C)^2/y(C).
Each unscaled function r/W,e/W,w/W is a linear combination of
1/y,x/y,x^2/y, since S=y/x=(x^2-Gamma)/y. The change of basis is
invertible when Gamma is nonzero. The four functions
1,1/y,x/y,x^2/y form a basis for H^0(E,O(T_2)), where T_2 is the
reduced sum of the four geometric points of order dividing two.
Indeed they have at most simple poles at these points and no others;
their linear independence follows from y not belonging to K(x),
and Riemann--Roch gives dimension four.

On A0 over an algebraic closure put D_i for the pullback of T_2
on the i-th factor and D=D_1+D_2. The seven-dimensional space V
spanned by 1 and the six rational components of r/W,e/W,w/W
becomes the sum of the two spaces of one-factor functions
H^0(E_i,O(T_{2,i})), sharing the constants. It has a Q-rational
basis. A quadratic expression in these six components and 1 is
in the image of Sym^2 V in H^0(A0,O(2D)). At each crossing of
D_1 and D_2, its section of O(2D) vanishes: in local uniformizers
u,v at a crossing, every product of two basis functions has
poles of total order at most two, and hence is zero there after
multiplication by u^2 v^2. In particular it cannot have a term
u^(-2)v^(-2).

## 2. Classification of hidden quadratic squares

**Algebraic lemma.** Let q be a nonzero rational function in
the image of Sym^2 V, defined over Q. If div(q) is geometrically
even, then q=c l^2 for c in Q^* and l in V over Q. The same
assertion holds over Q(W), with W an independent parameter.

Proof. Work first over an algebraic closure of the coefficient
field. Since div(q)+2D is effective and even, its half defines a
section s of O(D) tensor L, with L a two-torsion line bundle.
The Neron--Severi group of an abelian variety is torsion-free,
so L lies in Pic^0 and on the product is L_1 box L_2, each
L_i of order dividing two. After rescaling, s^2 is the section
associated to q. Thus s vanishes on the 4-by-4 grid D_1 intersect D_2.

On the i-th elliptic factor, the evaluation map
\[
 {\rm ev}_i:H^0(E_i,O(T_{2,i})\otimes L_i)
             \longrightarrow
             \bigoplus_{P\in T_{2,i}}(O(T_{2,i})\otimes L_i)|_P
\]
has kernel H^0(E_i,L_i), of dimension one for trivial L_i and
zero otherwise. The ambient section spaces have dimension four.
The kernel of ev_1 tensor ev_2 is exactly the sum of the two
tensor subspaces having a factor in one of these kernels.
If both L_i are nontrivial, that kernel is zero, contradicting s
nonzero. If precisely one is trivial, s has constant rational-function
factor on the trivial side (its section vanishes along the corresponding
T_2). Its square q therefore depends only on the other elliptic
factor. Conjugation of K/Q exchanges the two factors, and q is
rationally defined; hence q is constant. Otherwise both L_i are
trivial and s as a rational function belongs to the sum V. Since
s^2=q is defined over the coefficient field, each Galois conjugate
of s equals s or -s. Divide by any one nonzero coefficient in a
rational basis of V. All ratios of coefficients then descend, so
s=c_0 l with l rationally defined and c_0^2=c in the coefficient
field. This proves the lemma, including over Q(W).

**Odd-divisor mass (conditional on Alpöge's).** For a fixed
nonzero q in Q(A0) with a geometric odd divisor component, the
sum of log p over rational primes where v_p(q(C_m)) is odd is
gg m^2 for all sufficiently large |m| on either fixed torsion
translate C_m=[m]R+tau.

Here are the height details. Let Z be the reduced union of the
support of div(q), and Z_odd the reduced union of its odd components,
both rationally defined. The latter is nonzero effective and ample
on the Q-simple abelian surface: the connected stabilizer of its
line bundle is a rational abelian subvariety, and a nonzero effective
divisor cannot be the zero numerical class. Resolve the finite
singular and crossing set of Z by point blowups. Empty-boundary
Vojta on this fixed resolution bounds the heights of the exceptional
divisors by epsilon h_A+O_epsilon(1), since the canonical divisor
is effective with positive coefficient on each such exceptional
component and the original canonical divisor is zero. Use truncated
Vojta for the reduced total boundary. Its truncated count agrees
with the count of Z away from fixed bad places; the difference
between full pullback and reduced boundary is an exceptional
height of the preceding size. It follows that
\[
 h_Z(C_m)-N^{(1)}(Z,C_m)\le \epsilon h_A(C_m)+O_\epsilon(1).
\]
Here h_A is any fixed ample height; all epsilon's can be shrunk
before combining finitely many estimates. Proper exceptional sets
project to proper subsets of A0, containing finitely many points
of each cyclic branch by Mordell--Lang and rational simplicity.
At good finite places write j_p for the full multiplicity of Z.
The displayed inequality bounds the omitted fixed/archimedean
proximity and the sum of (j_p-1)log p for j_p>=2, up to bounded
errors; effective divisor heights are locally bounded below at
the omitted places. In particular the loss in the full height of
Z_odd after retaining only simple isolated good hits is
O(epsilon h_A)+O_epsilon(1): for j_p>=2 use j_p<=2(j_p-1).
At every retained odd-component hit v_p(q(C_m)) is odd, irrespective
of the sign of its divisor coefficient. Since h_{Z_odd} on the
actual orbit has a strictly positive quadratic leading coefficient,
choosing epsilon small proves the claim. Any fixed finite list of
squareclasses has bounded odd-prime support, so q(C_m) cannot
belong to it for infinitely many m.

Consequently, if a homogeneous quadratic in W and the six unscaled
center coordinates takes nonzero values in finitely many rational
squareclasses for infinitely many canonical nonzero W=m, it is,
on the genuine center chart, a constant times the square of a
rational homogeneous linear form. Indeed divide by W^2 and apply
the odd-divisor mass followed by the algebraic lemma.

In particular the direct substitution Q=Nm(D) does not supply
a split discriminant. Its unscaled divisor comes from x^2/y,
whose inverse y/x^2 has divisor
\[
 (O)+(\sqrt\Gamma,0)+(-\sqrt\Gamma,0)-3(T_0).
\]
The norm divisor has odd components in both factors, so the
odd-support mass of Nm(D)/W^2 grows at least quadratically in |m|.
Neither fixed scalar multipliers, finitely many torsion translates,
nor a finite squareclass menu repairs the missing square in this
19+15 chart.

## 3. Affine shifts and the nonhomogeneous case

The following extension uses the fixed-field Vojta statements in
dimensions up to three; dimension is not being optimized.

**Theorem.** Let Q be any rational polynomial of total degree at
most two in W and the six unscaled center coordinates. Suppose
it has nonzero values in a fixed finite set of rational squareclasses
on infinitely many canonical pairs (C_m,W=m), allowing the two
torsion translates and sign reversal. Then on the genuine center
chart either Q depends on W alone, or
\[
 Q=c L(W,r_0,r_1,e_0,e_1,w_0,w_1)^2
\]
for a fixed rational c and a rational affine-linear form L.

We give the arithmetic genericity step to make clear that
square values just on the discrete orbit are not silently replaced
by a function-field identity. We use the finite-cover argument of
[Center 35 Covers §§1--3](../../papers/conditional_few_variables/center35_20261212/exceptional-covers.md),
in the following special case.

For any nonzero fixed geometric abelian quotient of A0, the
height of the projected cyclic ray has positive quadratic leading
coefficient. Otherwise its projected generator is torsion,
contradicting geometric density of the ray. Consider a finite
normal cover of A0 over a characteristic-zero field of constants.
If it is ramified, a smooth projective model has nonnegative Kodaira
dimension by pullback of an invariant volume form. Kodaira dimension
zero implies birational abelian by Kawamata's theorem (maximal
Albanese dimension); the finite normalization over A0 would then
be a translation of an isogeny and etale. In Kodaira dimension two,
a canonical multiple dominates any ample height. In dimension one,
the general Iitaka fiber is elliptic and maps nonconstantly into
A0 in a fixed elliptic direction, by rigidity of homomorphisms of
abelian varieties. The induced map to the quotient by that direction
factors through the Iitaka curve. A sufficiently large canonical
multiple minus the pullback of a fixed ample divisor of that
nonzero quotient has a section, by abundance for surfaces and
positive degree on the Iitaka curve. These claims apply also to a
smooth geometric generic surface of a finite normalization over
A0 times P^1. The quotient direction of the constant abelian
surface is defined over a fixed finite extension of Q (abelian
subvarieties of a constant abelian variety are constant). A section
over the geometric generic parameter exists over the resulting
function field by base change. Spread it out on a fixed smooth
projective model and absorb the vertical poles by a multiple of
an ample divisor of P^1. Thus on a common dense open of that
threefold we have
\[
 h_K\ge c_1 m^2-O(h(W)+1),\qquad h_{\rm ample}\ll m^2+h(W)+1
\]
for c_1>0, after restricting to points above the cyclic ray.
The second inequality follows from bigness of the pullback of a
base polarization and the height machine. Apply empty-boundary
Vojta with small error on the fixed model over the fixed field.
All exceptions project properly to the base since the map is
generically finite and the exceptional dimensions are smaller.

Every infinite subsequence of (C_m,m) is Zariski dense in
A0 times P^1. In fact a proper closed component containing
infinitely many such pairs must dominate A0, so has dimension
two and is generically finite over A0. Work on its finite
normalization, ignoring proper projected omissions; they meet
the cyclic ray in finitely many labels. A ramified normalization
contradicts the preceding canonical-height inequality on the
fixed surface. An etale one is a torsor under an abelian surface;
choose a rational point from the putative lifts as origin. Its
rational lifts of the cyclic ray lie in finitely many cyclic
translates (the isogeny has finite kernel and the lifted subgroup
is finitely generated of rank one). The height of the pole
divisor of any nonconstant rational function W on the cover has
a positive quadratic leading coefficient there, by its nonzero
abelian quotient. Resolving the finite base locus of the function
loses at most epsilon times the ample height by empty-boundary
Vojta on the resolution, exactly as in Section 2. Hence h(W)
gg m^2. This contradicts h(m)=O(log(2+|m|)). A constant function
has only one label. Geometrically nonintegral components can
first be replaced by intersections of their distinct conjugates
at rational points. This proves the asserted density.

Pass to one fixed squareclass and torsion translate along an
infinite subsequence. If the quadratic cover adjoining sqrt(Q/c)
were ramified on the geometric generic abelian surface over W,
its fixed smooth threefold model would admit rational points above
these pairs (away from the proper projected omissions), contradicting
the relative height inequality and h(W)=O(log |m|). Thus the
divisor of Q on that generic surface is even. For W nonzero it
lies in Sym^2 V over Q(W). The algebraic lemma gives
Q=b(W) f(W,C)^2, with b in Q(W)^* and f in V over Q(W).

It remains to respect the literal degree. As a polynomial in W
over Q(A0), Q has the form q0+W q1(C)+W^2 q2(C), with q0 a rational
constant, q1 in V, and q2 in Sym^2 V. Geometric integrality of A0
makes Q relatively algebraically closed in Q(A0); irreducible
polynomials over Q remain irreducible there. Absorb the square
part of b into f and use unique factorization in Q(A0)[W] to
write Q=b_s(W) g(W,C)^2 with b_s a squarefree polynomial in Q[W]
including a nonzero rational constant factor, and g polynomial
in W. Indeed every denominator of the square root must cancel
since b_s is squarefree and Q polynomial. The ratio of this root
to the preceding one is a rational function of W: its square
is in Q(W), which is relatively algebraically closed in
Q(A0)(W). Thus every coefficient of g lies in V. Since deg_W Q<=2,
either g is constant in W or g is linear in W and b_s constant.
In the linear case its constant coefficient has square q0/b_s
and hence is rational, while its W-coefficient is in V. This is
the asserted affine-linear form in the stored variables. In the
constant-in-W case, if g is nonconstant in C then b_s(0)=0 by q0
constant. Squarefreeness gives a simple zero at W=0, so the W
coefficient of Q is a nonzero rational multiple of g^2. It lies
in V. But V consists of functions with at most simple poles
along D_1,D_2 and no other poles. A nonconstant square cannot
have these poles. This is a contradiction. The remaining case
is Q depending only on W.

If a polynomial depending only on W of degree <=2 is required
to take values in finitely many squareclasses on *every* integer
W in a fixed nonconstant arithmetic progression, it too must
be a constant times a polynomial square. For any odd-multiplicity
irreducible factor choose a good prime where it has a simple
root (Chebotarev, or Dirichlet for degree two), outside the
progression modulus and fixed squareclass supports, and choose
an integer in the progression lifting that root to exact
valuation one by CRT. This contradicts the required squareclass.
The argument is not a classification of a family that uses
several different discriminants and a noncanonical input/label
relation.

## 4. Arithmetic failure of the affine-linear six-contact replacement

The next result needs no Vojta. It strengthens the geometric
genus-at-most-one warning for this particular contact chart to
actual rational noninteger witnesses. Use the same unscaled
19-coordinate carrier, the same three contact variables
A,P,B with two rows
\[
 4AP=1-F^2,\quad BN_3=\kappa N_1N_2,\qquad
 N_i=\alpha_i A+P/\alpha_i+1,\quad(\alpha_1,\alpha_2,\alpha_3)=(1,3,7),
\]
and the [five-variable centered matrix and seven terminal](../../papers/conditional_few_variables/center35_20261212/README.md#1-polynomial).
The constant scale of the contact rows has been normalized to one.
Allow the unscaled comparison corrections of the
[unscaled surface branch](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c53c57d027b51e7a60107f3d1ea9695f77da4fd2/papers/conditional_few_variables/unscaled_surface36_20261213/README.md).
Here F is a rational affine-linear expression in the unscaled
center variables and W, with no stored scalar. Assume the canonical
integer-lift mechanism works as in the ordered packet: for each
integer W it supplies infinitely many distinct contact values A
with nonzero denominators, distinct nonzero roots, and with the
strict BB preparations (AB positive with squarefree class 7 mod 8,
Hscr positive, a square at 2 and at every prime in that class).
The matrix outputs are rational formulas once the contact and
actual elliptic points have been fixed. The following conclusion
is restricted to those mechanisms, not all conceivable 34 systems.

Fix one center C. With its reference and moving points held
fixed the r,e,w,s,t,L vary linearly in W, while f,g,Z are
constant. Consequently all carrier rows remain valid as W
varies; m and the actual difference U-V are unchanged. The
source F is affine-linear in W for this fixed C. If it is
constant, keep the same contact tuple and vary W in a small
rational neighborhood of an integer lift. The matrix remains
soluble by its rational formulas; its norm identity still holds,
and the strict local preparations persist at the finitely many
primes of the fixed class AB and at 2 and infinity. BB gives
rational terminal witnesses for these varied tuples, including
noninteger W. Thus a constant-in-W source on any such canonical
branch already fails.

Otherwise the affine contact surface for fixed C is the open
of the smooth quadric
\[
 Q_s:4AP+F^2-h^2=0\ \subset\mathbb P^3_{[A:P:F:h]} .
\]
Fix the tested ratio beta=B/A. The generic beta-fiber is the
intersection of Q_s with
\[
 \beta A N_3=\kappa N_1N_2,\quad
 N_i=\alpha_i A+P/\alpha_i+h.
\]
It is a pencil of quadrics on Q_s. There are exactly eight
distinct transverse rational base points. Four come from
A=0, P=-alpha_i h, F=+/-h (i=1,2); four from
A=1, P=alpha_i alpha_3, h=-(alpha_i+alpha_3),
F=+/-(alpha_i-alpha_3) (i=1,2). All listed points have F nonzero.
The complementary factors in each pencil generator are nonzero.
At the first four, A and N_i have independent differentials
on the quadric (solve locally for F); at the last four, N_i
and N_3 do. Thus the pencil is smooth generically at the base
points and by Bertini off them. Its smooth generic complete
intersection is connected of genus one by adjunction. Choose
one of the rational base points as a section after resolving
the pencil. All but finitely many beta-fibers are smooth
elliptic curves with this rational origin.

For fixed F=f0 with f0^2 not 1, the constant-source curve
on Q_s is the smooth irreducible rational conic
4AP=(1-f0^2)h^2. If its six finite roots are distinct and
nonzero, beta on this conic is a nonconstant rational function:
in affine coordinate A it has four numerator roots from N1,N2
and poles from A=0 and the N3 pair. Hence infinitely many
ordered packet A-values give infinitely many beta-values.

Mazur's uniform bound on rational torsion (point order at most
12) shows that the torsion of rational points on every smooth
fiber is contained in the union of the 12 finite torsion
subschemes of this elliptic fibration over its smooth base.
Their closures on Q_s are a finite union of curves and points.
Only finitely many of the distinct constant-F conics can be
components of this union. If f0 avoids this finite list, the
constant-source conic meets the torsion locus in finitely many
points. It therefore supplies nontorsion rational points on
smooth fibers among the infinitely many canonical packet lifts.

For the affine-linear sources under consideration the canonical
f0-values cannot all lie in a finite list unless some canonical
branch has a constant-in-W source. Indeed F=c+W f(C) with f in V
a fixed rational function. If f is nonzero, its value is
bounded away from zero on some regular real open patch of the
two-slot cyclic orbit, also after both sign and torsion choices
if these are used (avoid finitely many proper zero and pole
loci). The real-density assertion of Alternate Deck applies
on the required progression of labels. Arbitrarily large
integer W in that patch have unbounded |F|. If f vanishes
identically the source is constant and the preceding direct
perturbation applies. Choose an integer W and one of its
canonical prepared lifts with smooth beta-fiber and a nontorsion
point as above.

Now stay on that **same fixed elliptic fiber**. Rational
multiples of a nontorsion point recur arbitrarily close to it
at any prescribed finite set of completions and at the real
place. One proof is that the closure of its cyclic subgroup
in the finite product of the compact local point groups is
a compact group; every identity neighborhood is met by
infinitely many distinct multiples. Translate those multiples
by the original point. Work in a small common neighborhood
where the rational chart and comparison denominators are
nonzero. The functions W,F,A,P,B and the actual scaled carrier
and matrix variables vary continuously there. W is a
nonconstant rational function on the fiber: a fixed F gives
finitely many A for fixed generic beta by the nonconstant
contact map (and a smooth genus-one fiber cannot be a
constant-F rational conic). Thus choose distinct rational
points with W different from, but arbitrarily close over R
to, the original integer, within distance less than one half.
They have noninteger W.

For all these points AB=beta A^2 has the same positive
squarefree class j as before. Preserve the open local square
conditions on Hscr at every prime of j and at 2, and its real
positivity. There are finitely many such places because beta
is fixed. The exact centered matrix identity
\[
 (A-S)^2\mathscr H=
 ((A-S)^2-R_gV_g)^2-AB(Y_g+SG/B)^2
\]
holds identically for the rational output formulas, with
S=gamma A and BT=S^2. Therefore Hscr is still a nonzero
rational norm from Q(sqrt(j)). Its positive squarefree
representative k is 1 mod8 and coprime to j, and j,k are
mutual squares at their prime divisors: at primes of j use
the preserved square condition; at a prime of k the norm
identity precludes odd valuation if j is an unramified
nonsquare. These are precisely the hypotheses of
Bhargava--Burungale v2 Theorem 2.3. Apply the same
seven-witness realization as Center 35. For k=1 the elementary
square branch suffices. This gives actual rational terminal
coordinates for the varied noninteger W. No density of
rational points on an unspecified BB slice is assumed.

**Consequence.** The most direct 34-variable strategy
(19-slot unscaled carrier + three split-discriminant contacts +
unchanged five/seven gate) fails if its canonical-lift conditions
are the standard infinitely many strict prepared packet lifts.
The classification above rules out hiding a genuinely nonlinear
square source of this form in a quadratic expression, even with
nonhomogeneous shifts. To evade the result, change the contact
family, introduce a non-square discriminant and a different
rational prime supplier, use a different canonical-lift mechanism,
or eliminate a coordinate of the comparison/terminal block
while retaining the original scaled carrier. This is not a
claim that any arbitrary system of 34 quadrics or any quartic
with 34 variables is impossible.

## References and checks

Kawamata, Characterization of abelian varieties, Compositio Math.
43 (1981), 253--276, Theorem 1 and Corollary 2,
https://www.numdam.org/article/CM_1981__43_2_253_0.pdf.
Mazur, Modular curves and the Eisenstein ideal, IHES Publ. Math.
47 (1977), 33--186, rational torsion theorem.
Bhargava--Burungale, arXiv:2611.16130v2, Theorem 2.3,
https://arxiv.org/html/2611.16130v2#S2.
The finite-cover height use is the stated special case of the
pinned Center 35 proof; Mordell--Lang and fixed-field Vojta
are retained inputs. Run scripts/check_linear_source34.py for the
exact base-point transversality, change of basis and tensor-kernel
checks. The classification and rational perturbation arguments are
proofs, not deductions from finite numerical data. Independent
review of this new obstruction is requested.
