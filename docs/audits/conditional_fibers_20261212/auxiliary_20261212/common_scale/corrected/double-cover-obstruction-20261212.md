# A three-witness obstruction on the common-scale base

12 December 2026. This addresses the missing case in ../open.md, and
builds on ../terminal_obstruction.md. It is a limitation of a particular
algebraic construction. It gives no universal lower bound on witness counts.

Keep the six input entries \(a,b,T,U,V,W\) with the relation
\[
                        VW=T^2-ab .
\]
An auxiliary system consists of any finite list of equations of *total*
degree at most two in these entries and three further rational coordinates.
Suppose one irreducible component over \(\mathbf Q\) dominates the base \(B\)
and carries rational functions whose squares are
\[
      ab(U^2-V^2),\qquad ab(U^2-W^2).
\]
Then the same component carries a square root of \(c\,ab\) for a fixed
\(c\in\mathbf Q^\times\). In fact its function field is obtained by adjoining
the two proposed roots and this third one. In particular every rational point
of a dense open in the component has the *same* squareclass for \(ab\).
One cannot use such a component for Zariski-dense lifts with varying
squareclass on every dense open. This leaves arithmetic-only arguments,
nongeneric specializations, different base coordinates and uses of extra
auxiliary relations from a gate open.

## A generic line

Write \(B_0=\{VW+ab=T^2\}\), \(B=B_0\times\mathbf A^1_U\). Consider
an isotropic vector two-plane \(\Pi\subset B_0\) and a general affine line
in \(\Pi\times\mathbf A^1\). This family fills \(B\). For a general choice
the six linear forms \(a,b,U+V,U-V,U+W,U-W\) have distinct finite roots
on the line. In fact there is an open real family giving *no real points*
on the normalized curve below. For instance use the line
\[
 V=1,\quad W=t,\quad T=3(1+t)/10,\quad U=3(1+t)/4,\quad
 a=(9t-1)/10,\quad b=(t-9)/10.
\]
Put \(A=ab,\ B_1=U^2-V^2,\ B_2=U^2-W^2\). The roots occur in order
\(-7/3,-3/7,1/9,1/3,3,9\), with no interval on which all three signs
agree. At every root the other two signs differ. At infinity the leading
signs are \(+,+,-\). Thus the three pairwise products cannot simultaneously
be squares even allowing zero. These conditions persist on a real open.
The family is geometrically irreducible. A rational chart is given by
\(V=s,\ a=t,\ T=\alpha s+\beta t,\ W=\alpha^2s+(\alpha\beta+\gamma)t,\
 b=(\alpha\beta-\gamma)s+\beta^2t\). Hence the open is Zariski dense.

The two proposed roots on the line give a biquadratic curve
\(\pi:C\to\mathbf P^1\). Here and below a curve used in a genus or
line-bundle calculation means its smooth normalization. The inertia groups
at the six roots each have order two, with no other branch points. Hence
\(2g(C)-2=-8+6\cdot2=4\), so \(g(C)=3\). Write \(D_i\) for the reduced
inverse image of the zero pair of \(i=A,B_1,B_2\), and \(H=\pi^*(\infty)\).
The geometric classes \(\delta_i=D_i-H\) have order two.
The two prescribed square roots give
\(\delta_A+\delta_{B_1}=\delta_A+\delta_{B_2}=0\).
Moreover \(\delta_A\ne0\) since \(ab\) is independent of the two defining
squareclasses in the line function field. Consequently
\[
                K_C\sim-2H+D_A+D_{B_1}+D_{B_2}\sim H+\delta_A.
\]
The étale double cover trivializing \(\delta_A\) is obtained by adjoining
\(\sqrt{ab}\).

If the proposed component has positive relative dimension, cut the generic
fibre by general affine hyperplanes in the extra coordinates to obtain a
nonempty generically finite system, avoiding the lower-dimensional subsets
where the rational roots are undefined or other components intervene.
Eliminating at least one of the extra variables linearly, then restricting
to a generic base line, gives quadrics in affine space of dimension at
most three dominating \(C\). This is impossible by the first curve test
in ../terminal_obstruction.md. Thus the original component is already
generically finite.

Restrict the system to a general base line above. At its generic point any
relevant geometric component gives an irreducible curve in affine four-space
with one coordinate \(t\), and is a component of the quadrics there. One
can work over an algebraic closure of the parameter field of the chosen line.
Take the projective closure of this curve, call it \(X\), and write
\(\widetilde X\) for its normalization. Its degree is at most eight.
Indeed take three general linear combinations of the quadrics successively,
at each cut retaining a component through the generic point and dropping
components not containing that point. Each step doubles the degree bound
at most. If degree eight is attained, all steps are quadrics and every cut
has its full degree on the one component, with multiplicity one. The
resulting projective complete intersection is pure and has no embedded
components, so it is exactly \(X\). This argument also allows extra
components at infinity in the original system.

The degree of the map \(t:\widetilde X\to\mathbf P^1\) is divisible by four
because it factors through \(C\). It is at most the degree of \(X\).
If this map has degree four, its normalization is \(C\).
A degree at most six embedding would span a space of dimension at most
three by Riemann–Roch on \(C\), and would still be a component on restriction
to its span, contradicting the same curve test. Thus every contributing
curve has projective degree at least seven. The projective Bézout bound
on the sum of degrees of the isolated curve components implies it is unique.
In particular it descends to the line field. Over the real open above the
degree cannot be seven, since a real hyperplane would cut out an odd
degree divisor on a curve whose normalization has no real points. The
generic degree is therefore eight. This argument works after shrinking
the parameter space to the usual Zariski open of constant geometric degrees.
It remains important to distinguish projective degree from projection degree.

In the projection-degree-eight case \(X\) is a complete intersection of
three quadrics in \(\mathbf P^4\) with arithmetic genus five. A double
cover of \(C\) has genus at least five. Thus \(X\) is smooth of genus five,
its map to \(C\) is étale, and projection to \(t\) has no base points on
\(X\). Adjunction gives
\[
         K_X=\mathcal O_X(1)=t^*\mathcal O_{\mathbf P^1}(1).
\]
In particular \(K_C-H\) pulls back trivially. Thus \(ab\) becomes square
by the divisor formula and algebraic closedness of the constants. The
degree-eight field on this line must therefore be the field obtained by
also adjoining \(\sqrt{ab}\).

## Passing from lines to the base, assuming projection degree eight

Work over an algebraically closed characteristic-zero field \(k\).
Here is the descent argument for any component whose generic-line field
has degree eight. Write \(L\) for the function field over \(k(B)\) given
by the two proposed roots. The quadratic extension of \(L\) then has the
form \(L(\sqrt f)\). Along a generic line \(f/(ab)\) is a square in the
corresponding biquadratic curve field. It is therefore also a square over
the preimage of a generic \(\Pi\times\mathbf A^1\), over algebraically
closed parameter fields. Otherwise the induced quadratic cover is irreducible
over a dense open of that preimage, and two general hyperplane cuts from
this affine three-space keep it irreducible by Bertini irreducibility,
contrary to the line calculation.

Regard \(L\) over \(k(B_0)\), with \(U\) variable. This is a regular
function field over \(k(B_0)\), as the four branch points \(U=\pm V,\pm W\)
give two independent squareclasses even over its algebraic closure.
The preceding square on the general plane in particular makes
\(f/(ab)\) a square after extending \(k(B_0)\) to its algebraic closure,
since the plane incidence dominates \(B_0\). Thus \(f/(ab)\) represents a
class \(g\in k(B_0)^\times/k(B_0)^{\times2}\). Indeed a quadratic extension
that becomes trivial over the algebraic closure of the constant field is
a constant quadratic extension. On the generic plane this \(g\) itself
restricts to a square by the same regularity with \(U\) variable.

The affine quadric cone \(B_0\) is factorial. Localizing at \(V\) gives a
Laurent polynomial ring, and \((V)\) is prime, so this follows from
Nagata's criterion. Its units are constants. Any nonsquare \(g\) must
therefore have a prime divisor of odd order. A general isotropic two-plane
meets that divisor transversely at some smooth point off the other divisors
of \(g\) and off the vertex. To see this, the restriction of its defining
nonconstant polynomial to a general plane is nonconstant since the planes
fill the cone and pass through the origin. Its zero set on that plane is
positive-dimensional. Away from the vertex the orthogonal group acts
transitively, so generic transversality for translates gives the asserted
simple intersections and avoids intersections with the other prime divisors
except at finitely many points on the plane. Thus the restriction of \(g\)
could not be a square, a contradiction.

Finally, for the degree-eight component defined over \(\mathbf Q\), the
degree bound eight shows that it is geometrically integral. Applying the
same constant-extension argument over \(\mathbf Q\) to \(f/(ab)\) gives the
claimed constant twist.

## Lemma on low-degree hypersurfaces

Work on \(B\) over an algebraically closed field \(k\) of characteristic zero.
The normalization of its biquadratic cover has no rational section over
the generic point of any irreducible hypersurface of degree one or two
in its coordinate ring. Here degree is total degree of a representative
modulo \(VW+ab=T^2\). It suffices that the three functions
\(AB_1, AB_2, B_1B_2\) cannot all be squares in that residue field.
The same is true at a generic direction at infinity, since on the
homogeneous cone they are already nonsquares. Scalar extensions by
independent transcendentals do not affect these assertions.

For a polynomial independent of \(U\), use \(U\) transcendental. If \(A\ne0\)
at least one of \(B_i\) has distinct simple roots there, since \(V=W=0\)
has codimension two. At \(A=0\) use the simple roots of \(B_1B_2\).
A hypersurface linear in \(U\) would give a point over
\(k(B_0)=k(V,W,a)(T)\), with \(b=(T^2-VW)/a\).
Adjoin \(s^2=T^2-VW\). The extension is rational in one variable over
\(k(V,W,a)\). Dividing the two roots by \(s\) gives a point on the fixed
genus-one curve
\[
          x^2=U^2-V^2,\qquad y^2=U^2-W^2.
\]
Its genus follows by the same biquadratic calculation with four branch
points. Every such point over the rational function extension is constant
by Riemann–Hurwitz. But \(s\mapsto-s\) would have to negate both \(x,y\),
impossible as \(V^2\ne W^2\). This includes \(U=\pm V,\pm W\).

It remains to consider a monic irreducible quadratic
\(P(U)=U^2+L U+Q\), with \(L\) affine and \(Q\) of degree at most two
on \(B_0\). If \(L=0\), put \(J=-Q\). A square of the form
\(A(J-V^2)\) in \(k(B_0)(\sqrt J)\) has class either one or \(J\)
in the base field. The latter is impossible. Indeed
\(J(J-V^2)\) would have class \(ab\). If \(V\mid J\), divide out
\(V^2\) to get two affine factors differing by \(V\) with product class
\(ab\), forcing them to be scalar multiples of \(a,b\), impossible.
Otherwise \(J,J-V^2\) are coprime. A nonsquare \(J\) of degree at most
two can then only be proportional to \(a,b\), or \(ab\), by factoriality
and additivity of degree in the graded domain. In the first two cases
\(J-V^2\) would have to be proportional to the other linear factor,
impossible by degree. In the last case \(J-V^2\) would be a square, so
factoring the difference \(J=(J-V^2)+V^2\) over \(k\) contradicts the
independence of \(a,b,V\). The same proof works with \(W\). Thus
\(J-V^2\) and \(J-W^2\) would both be proportional to \(ab\), impossible.

If \(L\ne0\), taking norms requires \(P(V)P(-V)\) and \(P(W)P(-W)\)
to be squares. Each pair is either proportional or consists of two
squares by factoriality and the degree bounds. In the non-square case
a common squarefree part of positive degree leaves no room for a
nonconstant square factor. In the proportional case
\[
                       Q+V^2=c V L .
\]
In the square case subtract the squares to get \(2VL\). Factoring
over \(k[B_0]\) gives
\[
             Q+V^2=c^2V^2+d^2L^2,\qquad 2cd=1 .
\]
These descriptions allow constant \(L\), and hold likewise with \(W\).
Subtract the two descriptions. Every resulting quadratic identity in at
most the three affine forms \(V,W,L\) holds already in the ambient
polynomial ring, because a nonzero multiple of the defining homogeneous
quadric of degree two has rank five. If \(V,W,L\) are linearly independent,
the coefficients of their pairwise products must vanish. With either
pair proportional the coefficient of \(V^2\) or \(W^2\) precludes this.
With both pairs square one gets \(c^2=1,d^2=1/4\) for each pair, so
\(P\) is a square. Thus \(L\), and hence \(Q\), depend only on \(V,W\).
But now \(T\) stays transcendental even after adjoining \(U\), and
\((T^2-VW)(U^2-V^2)\) cannot be square. This proves the lemma.

## Projection degree four and the fixed plane at infinity

Assume now \(X\) has degree eight but projection degree four. Its
normalization is \(C\). Write \([s:t:y_0:y_1:y_2]\) for ambient
coordinates. The projection centre \(s=t=0\) is the same plane on every
line restriction. Its intersection with \(X\) is cut out by the three
fixed leading auxiliary quadrics \(q_i(y)\). Use the same three general
linear combinations of the original equations for generic lines.
The intersection is finite. Let \(B_*\) be the base divisor of the
two sections \(s,t\) on the normalization. Its degree is four since
the moving part is \(H\). Also
\[
 h^0(C,H)=2
\]
by Riemann–Roch and \(H\not\sim K_C\). The restrictions of the five
coordinate sections to \(B_*\) therefore have rank exactly three.
The calculation uses the nondegeneracy of this complete intersection.

Whenever a normalized preimage of a fixed centre yields a *unique*
point above the intersection of our line with a fixed base hypersurface,
it gives a rational section over that generic incidence point. Indeed
uniqueness gives descent, also when the two possible intersections with
a quadric are conjugate. The fibre of the incidence of our lines through
a general point of any such hypersurface is geometrically integral.
In the cone the isotropic two-planes through a nonzero vector are
parametrized by the isotropic lines in its orthogonal complement modulo
that vector, a smooth conic. The subsequent line directions form an
open of a projective plane. The analogous assertion for directions at
infinity follows by choosing the isotropic two-plane containing the
direction and choosing a parallel line. Thus the incidental extension of
function fields is regular, so no nonsquare from the original function
field becomes square. A fixed hyperplane, or quadratic hypersurface,
met on a generic line in this way is met in generic points of its
divisor components. One can also see this directly by factoring the
restriction in the incidence variety over the hypersurface and using
the indicated geometrically integral fibres. The preceding lemma
therefore forbids such a unique preimage.

There is no smooth point of \(X\) in the centre. Fix such a point \(P\)
temporarily and dehomogenize in a nonzero auxiliary coordinate. Let \(j\)
be the rank of the Jacobian of the three \(q_i\) in the two plane
coordinates there. It is at least one at a smooth point since \(s,t\)
supply only two other columns. The linear terms in \(s,t\) in the
original equations at \(P\) come from fixed affine forms on the base,
restricted and homogenized on the line.
If \(j=2\), taking the unique left relation on the plane columns gives
one nonzero linear condition on the tangent direction \([s:t]\), and
hence the projected point is on a fixed hyperplane or at infinity.
It has a unique preimage at \(P\), impossible by the preceding paragraph.
If \(j=1\), solve one equation for one plane coordinate as a power series
in the other coordinate \(v\) and in \(s,t\). The remaining two equations
have an invertible linear matrix in \(s,t\), again from fixed affine
forms. Their restrictions to \(s=t=0\) are fixed power series in \(v\),
not both identically zero by finiteness of the plane intersection.
Let \(m\ge2\) be the first order with a nonzero coefficient vector.
The leading vector of \((s,t)\) is of order \(m\), and maps under the
linear matrix to the negative of that fixed vector. Its direction is
therefore again determined by a fixed hyperplane condition, impossible.

At any singular point of the centre, restriction of linear forms to
the part of \(B_*\) above that point loses at least one dimension.
If there are several branches their constant values must agree in a
common local frame. For a single branch the normalization differential
vanishes, so both \(s,t\) vanish at least twice and the first jets
of all coordinate sections vanish in such a frame. Since the total
rank on the divisor of degree four is three, there is just one such
point \(P\). On the real open above it must be real. Its preimages must
be nonreal conjugate pairs, and the rank loss allows at most two branches.
Thus there are two branches, each with \(s,t\) of common minimal order
two. These conclusions hold generically by the density of the real open.
Their plane tangent vectors must be independent to give rank three.
Hence \(j=0\). Move \(P\) to \([1:0:0]\) in the fixed centre plane.
Each \(q_i\) is a binary quadratic in \(y_1,y_2\); their span has
dimension at least two by finiteness of the plane intersection. The
two smooth transverse branches give an ordinary node with two-dimensional
tangent space. In particular the matrix of the three linear terms in
\(s,t\), the restriction of three affine base forms \(L_i\), has rank two.
Equivalently this follows because the local ring at a reduced two-branch
singularity with independent embedded tangents is the fibre product
of the smooth branch rings over their common residue field.

If the binary quadrics span dimension three, their values on a nonzero
tangent vector trace a Veronese conic in the projective plane.
On each branch the order-two terms of the equations give
\[
                  q_i(\xi)+L_i(s_2,t_2)=0
\]
for the plane tangent \(\xi\) and the leading pair \((s_2,t_2)\).
The two distinct tangents yield distinct points on this conic, so the
projected points are determined by a fixed quadratic equation on the
base, with a unique branch at each of its two intersections with a
generic line. This contradicts the hypersurface lemma.

## The binary pencil case

The only remaining possibility is a base-point-free two-dimensional
pencil of binary quadrics in \(y_1,y_2\). Make constant changes of
coordinates and equations over the algebraically closed field to put
the system in the form
\[
 x^2+\ell_1 z+\ell_{11}x+\ell_{12}y+F_1=0,\qquad
 y^2+\ell_2 z+\ell_{21}x+\ell_{22}y+F_2=0,\qquad
 Lz+M_1x+M_2y+F_3=0 .
\]
Here \(x,y\) replace the two transverse coordinates, \(z\) replaces
\(y_0\), all the displayed lower-case \(\ell\)'s and \(L,M_i\) are
affine forms on \(B\), and \(F_i\) have degree at most two.
The diagonal form follows since the pencil meets the conic of binary
squares twice in distinct points. A tangent pencil would have a base point.
The form \(L\) is nonzero. Otherwise the node would have no quadratic
tangent equation after elimination of \(s,t\) by the two independent
linear equations, contradicting the ordinary node.
Both branches project to \(L=0\), by their order-two equation in
the last row. If \(L\) is constant they both project to line infinity.
That is impossible because the four points over the generic direction
at infinity are a transitive set over the line parameter field. The
classes \(AB_1,AB_2\) on a generic direction are independent, and the
incidence has geometrically integral fibres as above. Hence \(L\)
is nonconstant and cuts a genuine affine hyperplane.

Let \(Z_1,Z_2,Z_3\) denote the three character roots
\(\sqrt{AB_1},\sqrt{AB_2},\sqrt{B_1B_2}\), with compatible signs.
Eliminate \(z\) by the last row. We obtain equations
\(x^2=a_{11}x+a_{12}y+b_1,\ y^2=a_{21}x+a_{22}y+b_2\), with
\(a_{ij}=\ell_iM_j/L-\ell_{ij}\), \(b_i=\ell_iF_3/L-F_i\).
The trace averages of \(x,y\) under the four sheets are
\(a_{11}/2,a_{22}/2\). For example when \(a_{12}\ne0\) eliminate
\(y\); \(x\) generates the degree-four field and its monic quartic
has cubic coefficient \(-2a_{11}\). If \(a_{12}=0\), \(x\) satisfies
a quadratic and cannot lie in the base field, since \(y\) then has
degree at most two. The other trace is similar.

Write \(m=L a_{11}/2,\ n=L a_{22}/2\). Then
\[
             Lx=m+\sum c_i Z_i,\qquad Ly=n+\sum d_i Z_i
\]
with **constant** coefficients \(c_i,d_i\). To see this, restrict to a
generic line. The functions \(x,y\) have poles of order at most one
above line infinity since the base divisor is over \(L=0\). At the two
branches in that divisor they have at most simple poles because their
projective numerator vanishes at the node while the chart denominator
has order two. Thus \(Lx,Ly\) have no finite poles and have poles of
order at most two at infinity. So do their character projections.
Dividing by the corresponding character root gives a rational function
of the line parameter with no poles. At a finite zero of the character
root a nontrivial pole of a rational function would have order at least
two on the ramified curve, whereas the root has only a simple zero.
At infinity each root has a pole of order two. Hence the coefficients
are constant along every generic line in the family. They are constant
globally, since at a general point these line directions span the tangent
space. In the cone this follows because the null vectors in the
three-dimensional orthogonal quotient span it.

Neither vector of coefficients is zero. Comparing the nontrivial
characters in the square of \(Lx-m\) gives
\[
    2(c_2c_3 B_2,\ c_1c_3 B_1,\ c_1c_2 A)
                 =L a_{12}(d_1,d_2,d_3),
\]
and the interchanged relation holds with \(L a_{21}\).
Thus neither vector has three nonzero entries. If one has two,
the other is supported on just the complementary entry. If both have
one, the entries differ since \(x,y\) generate the field.

First suppose \(L=0\) is not one of the six branch hyperplanes.
Above its intersection with a generic line, two of the four points must
make both \(x\) and \(y\) finite. Single distinct characters cannot do
this: specifying the two signs determines just one point. Thus, after
exchanging the two coordinates if necessary, the first vector has two
entries and the second one. The two finite points have the same sign of
the latter character and opposite signs of both characters in the first
vector. Hence at these points the first two character terms cancel.
The ratio of their squares is constant on \(L=0\), so two of \(A,B_1,B_2\)
are proportional there. This is possible only for \(L\) proportional to
\(V-W\) or \(V+W\), and the proportional pair is \(B_1,B_2\).
Indeed the leading degree-two part of a proposed relation modulo the
base equation must be divisible by the linear part of \(L\), hence have
rank at most two. For \(B_1-\lambda B_2\), subtracting a nonzero multiple
of \(VW+ab-T^2\) already gives rank at least three in \(a,b,T\).
Without subtraction, rank at most two forces \(\lambda=1\).
For \(A-\lambda B_i\), either the \(ab\) part has rank two and the
\(U^2\) part adds one, or cancellation of the \(ab\) part leaves rank
four. The asserted hyperplanes now follow by factorization.

Consequently \(c_1c_2d_3\ne0\), and modulo \(L\) the displayed
character relation makes \(\ell_1 M_2\) proportional to \(A\).
Also \(2n\equiv\ell_2 M_2\) is proportional to \(B_1\) by the
cancellation of the \(y\)-numerator. Thus \(A,B_1\) would share
a nonconstant affine factor on \(V=\pm W\). The common factor \(M_2\)
cannot be constant by degree. This is impossible since on this
hypersurface all components of \(ab=0\) allow \(U\) free, whereas
\(B_1=U^2-V^2\) does not vanish identically on any of them.

Finally let \(L\) be a branch factor, belonging to one of \(A,B_1,B_2\)
denoted \(I=L I'\) after constant rescaling. Denote the other two
by \(J,K\). The two preimages are now ramification points. A rational
trace term in \(x,y\) with a pole would have order at least two there,
so \(m,n\) vanish modulo \(L\). The character with square \(JK\)
cannot occur either, since dividing it by \(L\) would also yield a
double pole. Thus \(x,y\) use single distinct characters with squares
\(IJ,IK\). In particular \(a_{12}=a_{21}=0\). Multiplying each
eliminated square equation by \(L\) and reducing at the two points
gives
\[
            \ell_1 F_3 \sim I'J,\qquad \ell_2 F_3\sim I'K
                              \quad\text{on }L=0 ,
\]
where \(\sim\) here means equality up to a nonzero constant. The terms
involving \(a_{ii}\) vanish since the trace averages are regular.
Thus \(J/K\) is a ratio of two affine forms there. If \(I=A\), this
is impossible by viewing \(B_1,B_2\) as coprime quadratics in \(U\).
If \(I=B_i\), the ratio would be that of \(ab\) and \(V^2-W^2\) up
to inversion and a constant. Setting \(a=0\) and \(b=0\) successively
on the remaining cone \(VW+ab=T^2\) forces the same nonzero affine
form to be proportional to both \(a\) and \(b\), impossible.
This exhausts the projection-degree-four case and finishes the argument.

## Finite calculations

Run `python -B check_double_cover_20261212.py` with SymPy. This verifies
the line and plane identities, the sign pattern including all roots and
infinity, the relevant quadratic ranks and the character-square identities.
The geometric arguments are independent of these finite calculations.
