# Uniform contact mass on a fixed curve of positive logarithmic genus

**Conditional theorem.** Assume the fixed-degree clause of the supplied
Vojta statement for all the fixed varieties and bounded field degrees
used below. Let S be an abelian surface over a number field K, and let
P_n=[n]G+T be a fixed translate of a Zariski-dense cyclic subgroup of
S(K). Let g be a fixed nonconstant rational function on S such that
g(P_n) is rational and nonnegative at the indices under consideration.
Let C be a fixed smooth projective geometrically integral curve, let
mu:C->P^1 be a nonconstant morphism, and put

    D_C=(mu=infinity)_red,  delta=2 genus(C)-2+deg(D_C).

Suppose delta>0. Fix a positive integer r and constants a,b>=0.
Then there are a finite set B_bad of rational integers and a constant
c>0, all independent of the positive integer B, such that the following
holds. If

    [F:K]<=r,  Q in C(F),  R>=0,
    log rootDisc(F)<=a R+b,
    mu(Q)=B+8g(P_n),  B>0,  B not in B_bad,

then, wherever g(P_n) is defined,

    h(mu(Q))+n^2 <= c(R+1).                         (1)

Finitely many indices omitted while choosing a domain for g cause no
problem if its actual values there are separately defined and fixed:
the fixed-index curve argument in Section 4 applies to them.

This is a qualitative, uniform-in-B height theorem. It does not assert
the existence of contact points or prime packets. In the intended
quadratic contact lift, one has

    log rootDisc(K(sqrt(u))) <= R_u/2+O_K(1),

where R_u is the sum of log p over the odd valuations of the rational
u. Thus (1) is a positive contact-mass estimate, with an unspecified
constant. It can absorb sufficiently high comparison precision. It
does not give a new quartic circuit or a variable count by itself.

## 1. The logarithmic-form lemma

The geometric assertion needed for the theorem is independent of
arithmetic conjectures. Let omega be a nowhere-vanishing regular
two-form on S. On S x C consider the rational function

    F_0=mu-8g.

Take a smooth projective resolution

    rho:V -> S x C

on which F_0 is a morphism to P^1 and D=(F_0=infinity)_red is a
simple-normal-crossing divisor. Write pi_C for the map to C. Then

    K_V+D-pi_C^*(K_C+D_C)                           (2)

has an effective representative. Equivalently, the natural rational
map of line bundles

    pi_C^* omega_C(D_C) -> omega_V(D)

obtained by wedging with the pullback of omega is regular and nonzero.

Here is the divisorial check, including the divisors over cancellation
points of the sum pencil. Let eta be a local generator of
omega_C(D_C). Away from the poles of mu the form

    rho^*(omega wedge eta)

is regular. At a pole of mu of order e>=1, a local parameter t gives
eta a pole of order at most one, whereas dmu has a pole of order e+1.
Consequently eta/dmu vanishes to order at least e there. As a rational
top form on V,

    rho^*(omega wedge eta)
      = pi_C^*(eta/dmu) rho^*omega wedge dF_0,       (3)

because omega wedge dg=0 on the two-dimensional factor S.

At a divisor lying over that pole where F_0 is finite, dF_0 is regular.
The coefficient in (3) vanishes, and the pullback of omega is regular,
so the top form is regular. At a divisor where F_0 has a pole, the
original expression is at worst logarithmic: locally it is the
pullback of a regular two-form wedged with dt/t times a regular
coefficient. The pullback of dt/t has at most a simple pole along any
prime divisor, since t is a unit times a power of its uniformizer.
These are all divisors. The divisorial criterion on the smooth V now
proves that the line-bundle map is regular, proving (2).

One can also take a high basepoint-free tensor power of K_C+D_C:
each of its global sections gives a section of the same tensor power
of K_V+D. Basepoint-freeness makes the effectivity explicit. No claim
that the full unreduced polar height of g survives a cancellation is
needed.

Since delta>0, K_C+D_C is ample. If H=h(mu(Q)), the height of that
line bundle is at least c_C H-O(1), for some c_C>0. This uses an
ample-height comparison, not the generally false assertion that two
equal-degree line bundles on a positive-genus curve have heights
differing by O(1). The support of the effective divisor in (2) may
be added to a proper exceptional set when applying this comparison.

## 2. Source heights and the first, fixed exceptional set

For every nonzero effective divisor E on an abelian variety, its
canonical quadratic height is positive on a point generating a
Zariski-dense cyclic subgroup. Indeed E is nef, its polarization
kernel is an abelian subvariety, and the induced polarization on the
positive-dimensional quotient is ample. The image of G in that
quotient is nontorsion. Translation and the Picard-zero part contribute
only O(|n|+1).

Apply the resolved-pencil argument of the pinned
[etale polar theorem, Section 4](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/19658d6/docs/exceptional47_etale_polar_degrees_20261208.md)
to g. On the resolution, the base-point correction is bounded by a
fixed multiple of the effective canonical discrepancy. Fixed-field
Vojta with empty boundary makes that correction o(n^2). Classical
Mordell--Lang removes the proper exceptional images: every infinite
subset of the present cyclic orbit is Zariski dense. It follows that

    h(g(P_n))=c_g n^2+o(n^2),  c_g>0.              (4)

After changing a constant, this supplies a uniform lower bound by a
positive multiple of n^2. The same argument applies after a fixed
finite extension, isogeny, residue-class split or torsion translation.

At the actual rational values, positivity and B>0 imply

    H=h(B+8g(P_n)) >= h(g(P_n))-log 8.             (5)

For example, write g(P_n)=v/d>=0 in lowest terms. The denominator of
B+8v/d is at least d/8, and its unreduced positive numerator is at
least 8v. Thus the bound is independent of B. Also H>=log B when
g(P_n)>=0. Consequently n^2=O(H+1), uniformly in B.

Choose the resolution in Section 1 to be an isomorphism where g and
mu are finite. Every tuple under consideration lies there. A fixed
ample height on V is bounded by a constant times the sum of an ample
height of P_n and h(mu(Q)), plus O(1), by the standard height bound
for a fixed rational map. It is therefore O(H+1), uniformly in B.

At such a tuple F_0=B is an integer. Outside a fixed finite set of
places determined by the models, its truncated count for D is zero;
the remaining normalized contribution is O(1), uniformly in the
bounded-degree field F and in B. Apply fixed-degree Vojta on V with
epsilon small relative to c_C and the preceding ample-height bound.
Using (2) gives

    H+n^2 <= c_0(R+1)                             (6)

outside one fixed proper closed set Z. The models, local heights,
epsilon and Z were all chosen before B. This is the quantifier order
that a separate application to the B-dependent equation
mu(Q)=B+8g(P_n) would not supply.

## 3. Dominating surface exceptions: ramified covers

The image of Z in S x C has dimension at most two. A surface component
dominating S is generically finite over S. Normalize S in its function
field, obtaining a fixed finite normal cover Y->S. On fixed dense
opens it is birational to that component. Birational boundaries and
lower-dimensional subsets project to proper subsets of S and meet
the actual orbit in only finitely many indices.

Suppose Y->S is ramified. Kawamata's Theorems 4 and 13 give, after a
fixed finite extension, a finite etale cover Y'->Y and a decomposition

    Y' = A x W,

where A is abelian, W is normal projective of general type, and
dim(W) is positive. Moreover W is finite over the corresponding
abelian quotient of S. In dimension two there are two cases:

* dim(W)=2: a smooth model of W is a surface of general type. Its
  canonical divisor is big. Kodaira's lemma, followed by fixed-degree
  Vojta with empty boundary, gives
  h_ample(W)<=c_1(R+1) off a fixed proper subset.
* dim(W)=1: W is a smooth curve of genus at least two, finite over an
  elliptic quotient of S. The image of G in that quotient is
  nontorsion, so the height of the actual W-coordinate is bounded
  below by c_2 n^2-O(|n|+1). Curve Vojta with empty boundary gives
  n^2<=c_3(R+1), off finitely many W-points.

Here Vojta may be applied to the lifted points without losing the
linear discriminant bound. The proper etale Chevalley--Weil argument
spreads Y'->Y to a finite etale map over the integers away from fixed
primes. A point over F lifts over an extension F'/F of bounded degree
unramified outside those primes. Because all absolute degrees are
bounded, the possible local discriminant exponents at the fixed
primes are bounded. The discriminant tower formula therefore gives

    log rootDisc(F') <= log rootDisc(F)+O(1).        (7)

The same estimate applies after adjoining any fixed coefficient
field. Thus all Vojta degree bounds and additive constants are fixed
before B. One does not assume a single field containing all the
lifts of points of varying F.

The proper exceptional subsets from the W argument, multiplied by A
where necessary, have dimension at most one. Under the finite maps
their images in S are proper, hence meet the actual orbit only at
finitely many indices. Outside those indices the result is
n^2=O(R+1). Since Y->S is finite, the pullback of an ample divisor
on S is ample. The fixed rational map from Y to C gives

    H <= c_4(n^2+1)

on its defining open. This proves (6) on every ramified dominating
surface exception. All discarded fixed-index fibers are handled in
Section 4.

For the surface case the use of Kodaira's lemma is precise: choose
an ample divisor A_W and a positive rational lambda such that
K_W-lambda A_W has an effective representative. Add its support to
the exception and use Vojta with epsilon<lambda. For the curve case,
the exceptional points have only finitely many images on the elliptic
quotient; their preimages in S are proper fibers.

## 4. Etale covers and finitely many source indices

If Y->S is etale, proper Chevalley--Weil over the fixed field K gives
one fixed finite extension containing every geometric point of Y over
every P_n. This is the stronger fixed-field conclusion appropriate to
this case; it is not being asserted for ramified covers.

After a fixed extension, Y is an abelian surface and the cover is an
isogeny up to translation. As in the pinned etale theorem, split n
into finitely many residue classes and pull all coordinates back by
translated isogenies from S. On each branch the function

    b_branch = mu(Q)-8g(P_n)

is one fixed rational function on S evaluated along a fixed translate
of a dense cyclic orbit. Its value must be the integer B.

A nonconstant rational function on an abelian variety has only
finitely many integral values along such an orbit under fixed-field
Vojta. To see the required height assertion, resolve its polar
support. The strict reduced polar height has a positive quadratic
coefficient along the orbit; the exceptional correction is o(n^2)
by empty-boundary Vojta, as in Section 2. Vojta with that reduced
boundary and the fixed number field then contradicts integrality at
all sufficiently large indices. Its proper exceptional images meet
the orbit finitely. All places needed for the fixed models are
absorbed into one finite set.

Therefore every nonconstant b_branch contributes only finitely many
indices and values B. A constant branch contributes one value; if
that value is a positive rational integer put it into B_bad. There
are finitely many covers, residue classes and branches, so B_bad is
finite. This is where a forbidden constant family is excluded, with
no circular enlargement of B after a B-dependent exceptional set.

Finally fix any one of the finitely many remaining source indices n.
Now g(P_n) is a fixed rational number, and

    mu(Q)=B+8g(P_n)

has bounded denominator outside a fixed finite set of places. Apply
fixed-degree Vojta directly on C with the reduced boundary D_C.
Since K_C+D_C has positive degree, this gives

    H <= c_n(R+1)

away from a finite set of geometric points, whose mu-values are
bounded anyway. Taking a maximum over the finite set of indices
proves (1). This also covers non-dominating components of the original
exceptional set, including components whose fiber over one P_n is the
whole curve C.

## 5. Constant g, finite menus and comparison precision

If g is a fixed rational constant, the curve argument in the last
paragraph gives H=O(R+1), uniformly in B. It gives no bound on n,
which is then unrelated to the equation; an n^2 bound in that case
would be false. In the receiver's actual nonzero-input etale branches
g=f^4+f^2 r, the earlier polar theorem forces g nonconstant whenever
f is nonconstant. If f is a nonzero constant, r is nonconstant and
so is g. The remaining f=0 branch is already the integer input zero.
Thus the nonconstant case above is the one needed there.

The theorem applies to a fixed finite menu of contact curves and
source functions by taking maxima of constants and unions of the
finite forbidden sets. All curves and functions must be fixed before
B and before the eventual detector precision is chosen.

For example, suppose a false tuple on these branches satisfies the
arbitrary-precision comparison estimate

    k R <= h(X)+log(1+|n|)+O(1),

with h(X)<=c_X(n^2+1). Choose the finite comparison precision k
strictly larger than c c_X, after the fixed menus and c are chosen.
Substituting in (1), and absorbing the logarithm, bounds both n and
H independently of B. Taking B sufficiently large contradicts
H>=log B. Constants in the comparison estimate may depend on the
chosen k, which is now fixed; this causes no quantifier problem.

This proves a positive-mass route once all exceptional contact curves
have positive logarithmic genus. The separate
[universal low-pole choice](../universal_low_pole_contacts_20261209/README.md)
supplies that geometric property for rational curves under the
all-degrees Vojta clause. Positive-genus curves with nonconstant mu
already have it. The separate
[high-anchor free-input theorem](high_anchor_free_input.md) now
controls the source fibers with freely varying X described next,
after choosing a sufficiently large even exponent from the contact
menu. A complete new receiver still requires the revised source
construction, the actual ordered integer realization and a literal
circuit with compatible quantitative margins. In particular no
known small comparison precision or fixed small anchor exponent
follows from the qualitative constants in (1). Larger exponents and
precision may add quartic registers. The inequality alone supplies
neither those witnesses nor a numerical variable saving.

There is a further distinction concerning the original source
exceptional set. Section 4 fixes both n and the value g(P_n).
It does **not** handle a discarded source fiber on which the carrier
index is fixed but the input X remains free. Positive logarithmic
genus alone cannot give the same conclusion for an arbitrary such
fiber at a fixed anchor exponent. For example, on C=P^1 take

    h(t)=1/t+1/(t-1),
    mu(t)=t+8h(t)^k+8r_0 h(t)^2,

where k>=4 is even and r_0>=0 is rational. The function mu has exactly
three poles, so its logarithmic genus is positive. Nevertheless every
integer B>=3 gives t=B, X=h(B) nonintegral, and

    mu(t)=B+8(X^k+r_0 X^2)

over Q, with zero field discriminant. This is an abstract fixed-fiber
example, not an asserted curve on the chosen Kummer surface. It shows
why an additional argument is required for freely varying X at the
finitely many discarded carrier indices. The linked high-anchor
theorem supplies that argument when its strict degree threshold is
met; this example is outside its threshold. A numerical small-anchor
receiver still needs its own compatible bound.

## Sources and scope

* The assumed Vojta statement is the recovered primary
  `VojtaConjecture.lean`, fixed-degree clause of `VojtaBothDegrees`.
  The archive SHA-256 is
  `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
* Kawamata, *Characterization of abelian varieties*, Compositio
  Mathematica 43 (1981), Theorems 4 and 13, printed pages 254 and 257:
  [primary paper](https://www.numdam.org/article/CM_1981__43_2_253_0.pdf).
  Theorem 13 includes finiteness of W over the abelian quotient;
  this is used for the height lower bound in the curve case.
* Corvaja--Demeio--Javanpeykar--Lombardo--Zannier, *On the distribution
  of rational points on ramified covers of abelian varieties*,
  Compositio Mathematica 158 (2022), Section 3.3, Theorem 3.8 and its
  spreading-out proof:
  [primary paper](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-the-distribution-of-rational-points-on-ramified-covers-of-abelian-varieties/775198D2DDCD37DC7E16DF3406EA70CB).
  Formula (7) is the bounded-degree discriminant consequence of that
  spreading-out argument, using the discriminant tower formula and
  bounded local extensions at the finite bad-prime set.

The proof is qualitative. It does not compute the finite covers,
forbidden B-values, mass constant, comparison precision, or final B.
It does not use a point-existence conjecture and makes no new variable
claim. No finite sample can verify the universal Vojta or geometric
steps; the displayed forms and height arguments are the certificate.
