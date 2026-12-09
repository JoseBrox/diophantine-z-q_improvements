# Choosing split quartics without rational sum sections or bisections

**Result.** There exist two monic quartics A,B in Z[T], each with four
distinct integer roots, such that the following holds on the minimal
resolution Y of

    q^2=A(x)B(y).

For every geometrically rational curve C meeting the open A(x)B(y)!=0
and on which M=(x+y)/2-16 is nonconstant, the degree of M on the
normalization of C is at least three. In particular there are no
nonboundary rational sections or bisections of this sum map.

The proof uses a classical function-field height theorem, not an
additional number-field conjecture. It gives a terminating algebraic
selection procedure for the quartics, but no evaluated coefficient
pair. It is a choice theorem for one specific obstruction in the
four-by-four route. It does not settle all of the contact exceptional
curves, provide the new pole realization, or prove a lower variable
count.

## 1. A uniform degree bound for any rational section or bisection

First take any two separable quartics over Q, with nonzero leading
coefficients, and let Y be their smooth Kummer resolution. Write
L for the pullback of O(1,1) from P^1 x P^1, so L^2=4. Resolving the
sum pencil requires two successive point blowups over each of the
two geometric points above (infinity,infinity). Let rho:V->Y be this
resolution and F the fiber class of M:V->P^1. As proved in
[the contact calculation](contact_followup.md),

    K_V+F=rho^*L,       K_V^2=-4,       K_V.F=4.

Consequently the generic fiber has genus three and

    K_{V/P^1}=K_V+2F=rho^*L+F,
    K_{V/P^1}^2=12.                                   (1)

The fibration is relatively minimal: K_{V/P^1}=rho^*L+F is nef.
A vertical (-1)-curve would have K_{V/P^1}-intersection -1 by
adjunction, a contradiction. The two second exceptional curves
over the base points are horizontal sections, not curves contracted
from a contact curve on Y.

There are at most seventeen singular fibers. At a finite value of M,
the hyperelliptic fiber has branch points

    roots(A),       2(M+16)-roots(B).

The branch points are distinct except when 2(M+16)=a_i+b_j for one
of sixteen pairs of roots. Away from these values, the two points
at infinity of the fiber are also smooth, as is visible in the second
blowup chart in the contact calculation. The only other possible
singular fiber is M=infinity. Hence s<=17.

The fibration is nonisotrivial. If its genus-three fibers became
constant after a finite base extension, uniqueness of the
hyperelliptic involution would identify their eight branch points,
up to a Mobius transformation, with a fixed set of eight constants.
After fixing the finite permutation, three of the four fixed roots
of A determine that transformation. It must therefore be constant.
It cannot then send the remaining constants to the four genuinely
moving points 2(M+16)-b_j. This is a contradiction.

We use Tan's geometric height inequality in its weaker form valid
whether or not the fibration is semistable. For a relatively minimal
nontrivial genus-g fibration with s singular fibers, a horizontal
curve C of degree e and normalized genus g_C satisfies

    (K_{V/P^1}.C)/e
       < (2g-1)((2g_C-2)/e+3s)-K_{V/P^1}^2.          (2)

For a semistable fibration Tan proves the stronger bound with s
in place of 3s, with equality only if there are no singular fibers.
Here the infinite fiber is singular, so s>0 and (2) follows in
both cases. These conventions and both variants are
explicit in Sheng-Li Tan, *Height inequality of algebraic points on
curves over functional fields*, Theorem A, J. reine angew. Math.
461 (1995), 123--135; see the
[author's MPIM preprint](https://archive.mpim-bonn.mpg.de/id/eprint/1000/1/preprint_1994_55.pdf)
or [arXiv:alg-geom/9502011](https://arxiv.org/abs/alg-geom/9502011).

Now suppose the normalization of C is rational and 1<=e<=2. Its
strict transform on V is again denoted by C, and put
h=L.rho_*C. Equations (1) and (2) give

    (h+e)/e < 5(-2/e+3s)-12,
    h < (15s-13)e-10 <= 242e-10 <= 474.               (3)

Since h is an integer, h<=473.

This bounds the degree on the **fixed Kummer surface**. It is
independent of the coefficients or of later Mobius changes of the
two contact coordinates. In particular it includes singular rational
curves of positive arithmetic genus: (2) uses the genus of their
normalization. A curve on V contracted by rho has already been
excluded from this assertion, since it is not a contact curve on Y.

The selection argument uses the bound 473 throughout. It requires
no additional assertion about semistability of the finite fibers.

## 2. A fixed Kummer surface has finitely many bounded rational curves

Fix elliptic curves E_1,E_2 over Q and let Y be the minimal Kummer
resolution of (E_1 x E_2)/{+/-1}. Let L be the class induced by the two
degree-two quotient coordinates. It is nef and big and contracts
exactly the sixteen resolution curves.

For each fixed N, there are only finitely many geometrically rational
curves C on Y with 0<L.C<=N. One can first choose an ample divisor
H=mL-E, where E is an effective divisor supported on the sixteen
exceptional curves and m is sufficiently large. For a curve C not
among those exceptional curves,

    H.C <= m L.C.

Thus its ample degree is bounded. The Hilbert or Chow schemes for
curves of bounded ample degree have finite type; equivalently, maps
from P^1 of bounded ample degree form a finite-type parameter space.
If infinitely many distinct rational image curves occurred, some
positive-dimensional family would sweep a surface. Since Y is an
irreducible surface, it would be uniruled. A K3 surface in
characteristic zero has a nonzero regular two-form and is not
uniruled. The asserted finiteness follows. The sixteen contracted
curves can be added separately.

This argument concerns geometric rationality, not a bound on the
arithmetic genus, and it does not assert that all rational curves
on a K3 surface form a finite set.

Take N=473 and call the resulting finite union Z. It is a fixed
proper closed subset of Y, defined over a number field and in fact
Galois-stable over Q. Its inverse image in E_1 x E_2, away from
the sixteen quotient singularities, is a proper closed subset.

## 3. Moving the poles while retaining rational split quartics

Choose E_1,E_2 with full rational two-torsion, nonisogenous over
Qbar, and rational nontorsion points P,Q respectively. An explicit
choice is

    E_1: v^2=u(u-4)(u-6),       P=(8,8),
    E_2: v^2=u(u-4)(u+10),      Q=(8,24).              (4)

Here both points are nontorsion. Their doubles are

    2P=(25/4,-15/8),
    2Q=(169/36,-1495/216).

On an integral model v^2=u^3+a_2u^2+a_4u, the integral short-model
change U=9u+3a_2, V=27v sends the displayed doubled abscissas to
105/4 and 241/4, respectively. Nagell--Lutz therefore excludes
torsion; the integral short-model version requiring no minimality
is [Sutherland, Theorem 24.21](https://math.mit.edu/classes/18.782/2023sp/LectureNotes24.pdf).
At the good prime 23 the two point counts are 24 and 32.
Their traces are zero and -8, so the first reduction is supersingular
and the second ordinary. This excludes an isogeny over Qbar,
since such an isogeny would specialize to an isogeny over a finite
extension of F_23 and ordinarity is an isogeny invariant. The
finite-field facts are Theorems 13.2 and 13.3 of
[Sutherland's 18.783 lecture 13](https://math.mit.edu/classes/18.783/2021/LectureNotes13.pdf).

The cyclic subgroup generated by (P,Q) is Zariski dense in
E_1 x E_2. Its algebraic subgroup closure projects onto both factors.
A one-dimensional connected subgroup with that property would give
an isogeny between the factors, while a zero-dimensional projection
would make P or Q torsion. Hence the closure has dimension two.

There are therefore infinitely many positive n for which the quotient
images of both ([n]P,[n]Q) and ([n]P,-[n]Q) avoid Z. Indeed the union
of the two corresponding inverse images is a fixed proper closed
subset of the product. Also exclude the finitely many torsion
boundary conditions. Fix one such n.

For clarity, the coordinate conversion is completely rational.
On E:v^2=u(u-a)(u-b), write [n]P=(s,t), with t!=0. Set

    X=1/(u-s),       W=v X^2/t.

Then

    W^2=A_n(X),
    A_n(X)=X(1+sX)(1+(s-a)X)(1+(s-b)X)/t^2.          (5)

Because t^2=s(s-a)(s-b), this is a monic quartic. Its four roots are

    0,       -1/s,       -1/(s-a),       -1/(s-b),

all rational and distinct. Its two points over X=infinity are
precisely +/-[n]P. Apply the same construction to E_2 and [n]Q.
Multiplying each quotient coordinate by a fixed positive integer
clears the denominators of its four roots; multiplying W by the
square of that integer preserves monicity. This produces two monic
integer-root quartics as claimed. Independent rational translations
or nonzero rational scalings of the contact coordinates are also
allowed before the final denominator clearing.

All these coordinate changes are Mobius transformations on the
two quotient projective lines. They preserve the Kummer surface
and the divisor class L. The two base points of the resulting sum
pencil are exactly the quotient images of ([n]P,[n]Q) and
([n]P,-[n]Q), so neither lies on Z.

## 4. Excluding sections and bisections

Suppose a nonboundary rational curve C had 1<=deg(M|C)<=2 for the
chosen coordinates. By (3), L.C<=473, so C is among the curves in Z.
It thus avoids both base points of the sum pencil. There can be no
cancellation between a pole of x and a pole of y on C: such
cancellation requires x=y=infinity, exactly a base point. Therefore

    deg(M|C)=L.C.                                     (6)

Both x and y are nonconstant on C. For if x were constant and
A(x)!=0, the curve above that vertical fiber would be a smooth
genus-one double cover of the y-line, not rational; the horizontal
case is the same. Put a=deg(x|C), b=deg(y|C).

In fact a,b>=2. If a=1, pull C back along
E_1 x E_2 -> (E_1 x E_2)/{+/-1} and normalize. Its function field
is obtained by adjoining sqrt(A(x)) to Qbar(C). Since x has degree
one, this is the function field of E_1 itself. Its map to E_2 is
nonconstant because y is nonconstant. A nonconstant map of elliptic
curves becomes an isogeny after translation, contradicting the
choice of factors. The same argument excludes b=1.

Consequently L.C=a+b>=4, contradicting (6). This proves the claimed
absence of nonboundary rational sections and bisections.

## 5. Effectivity and the receiver obligations that remain

The proof gives a finite algebraic selection procedure, even though
the required computation has not been performed. For each n, form
the two quartics (5). By (3), any forbidden rational curve admits
a parametrization with deg(x)+deg(y)<=473 and deg(q)<=946. For
e=1,2, write these rational functions with bounded-degree numerator
and denominator polynomials. Also write M as a quotient of two
coprime polynomials of exact map degree e. There are finitely many
choices of the degrees of these numerators and denominators; on each
choice require the appropriate leading coefficients and pairwise
numerator/denominator resultants to be nonzero. Impose
q^2=A_n(x)B_n(y) and x+y=2M+32 after clearing denominators.
Requiring q to be nonzero is a finite union of conditions that one
of its numerator coefficients is nonzero. Each nonzero condition
is imposed by an auxiliary inverse equation, or by saturation.
These are finite polynomial systems over Q. Emptiness over Qbar is
decidable by Groebner-basis elimination. The bound for q follows
from pole divisors in the identity q^2=A_n(x)B_n(y):
2 deg(q)<=4 deg(x)+4 deg(y). Including nonbirational
parametrizations causes no false acceptance: a nonconstant rational
image with M-degree at most two is itself a forbidden rational curve.
The density argument proves that a search through n eventually
certifies absence. This is a terminating prescription, not an
evaluated quartic pair or a numerical coefficient-height bound.

The quartics remain compatible with the *form* of the existing
linear prime packet: after their constants and a canonical scalar
a=M+16 are fixed, the eight offsets a-r_i and -a+s_j are rational
and distinct for all sufficiently large a. Clearing their fixed
denominators returns linear forms of the supplier's usual type.
This checks that irrational contact roots have not been introduced.
It does not prove a new packet-to-pole transfer. In particular, a
four-by-four replacement still needs its exact weight, a uniform
radical estimate including the other exceptional curves, and the
ordered real, dyadic and foreign-prime preparation. The present
theorem does not remove any coordinate from the actual receiver.

## Reproduction

The standard-library checker verifies the relative-canonical
intersection arithmetic and Tan bound, both doubled points and
short-model changes, two independent good-prime point counts, and
the explicit quartic conversion for the displayed generators:

    python -B papers/conditional_few_variables/alpoge_new_routes_20261209/check_low_degree_sections.py

The finite checks do not enumerate the bounded rational curves,
select a successful n, or prove the geometric finiteness and density
arguments. Those conclusions follow from the preceding proof.
