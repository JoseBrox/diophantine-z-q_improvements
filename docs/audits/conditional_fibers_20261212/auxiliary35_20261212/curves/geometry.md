# The two pencils and the odd marks

12 December 2026. Working proof. All count statements concern the
geometric normalization of a rational plane curve. The degree bound for
the finite generic choices is taken before specializing the family of
line arrangements, as in the main height argument.

## Coordinates and parameters

In the homogeneous plane \([x:F:G]\) put
\[
 z=(F-G)/(2x),\qquad w=(-F-G)/(2x).
\]
Thus the six contacts in the open set \(x\ne0\) are
\(z=\alpha_i,\ w=\alpha_i\), and the ratio of the two source lines is
\(f=F/G=(w-z)/(z+w)\). The primary product has squareclass, up to a
nonzero constant,
\[
                 \prod_{i=1}^3(z-\alpha_i)(w-\alpha_i).            \tag{1}
\]
Unless stated otherwise a simple or odd mark means a geometric point
on the normalization. Count once each point with odd order of f and,
in addition, each odd primary order off the omitted centers. These
additional marks include odd primary order over an even zero or pole of
f. They need no comparison center there. The gate excludes simple hits
at an even pole and at an even zero the prime divides the label, up to
the errors allowed in the height argument. Write \(r\) for the total
and \(o\) for the number of the f-odd marks. By the prime lock a
**mixed** point must exist, where f and (1) both have odd order. No
point over an omitted center can be mixed, as \(f=\pm1\) there.

Work with \(\mathbf P^1\times\mathbf P^1\), on which the coordinate
functions z and w have degrees p and q on the normalization, and let
\(L=p+q\). Exclude a constant f and any named component. The
line \(x=0\) is excluded by the contact rows. A common fractional
linear transformation makes the three shifts fixed at \(0,1,\infty\).
Call the images of the original \(\infty,0\) respectively \(a,b\).
The three original shifts vary so \(a,b\) are independent parameters.
Indeed, one may take any two distinct values off the fixed triple
and choose a fractional linear map taking \(\infty,0\) to them,
then pull back the three fixed marks. The unused scale multiplies the
three original shifts by a common factor. Write \(Z,W\) for the new
coordinates. The divisor of f is now the diagonal minus the graph
of the unique nonidentity involution with fixed points \(a,b\),
called the G graph. Formula (1) transforms by replacing its numerator
by the six fixed fibers and subtracting three times each of the two
fibers at a. Thus a preimage on just one shifted fiber is counted,
except possibly when the other coordinate equals a. A point above
\((a,a)\) off the exceptional directions can have odd f order but
does not give a new shifted fiber.

In each bounded degree all the arguments may be made over the
geometric generic point, on finite-type strata, by recording the
normalization maps with relatively prime binary forms and ordering
their finitely many relevant preimages. One fixes the orders, the
coincidences and the specified incidences. If domination fails for
a stratum the Zariski closure of its parameter image can be omitted.
After a finite separable extension on a dominant stratum, one can
differentiate the data at the generic point. If additional independent
parameters of the stratum are present, keep them fixed in taking
the derivatives. This convention can equally be applied to an
algebraic multisection of the stratum.

## A normal-section estimate

Let D be the six fixed fibers together with the diagonal in the new
coordinates. Its pullback has degree \(4L\). For any derivative of
the family with nonconstant image motion, the normal determinant
of the derivative against the source differential is a nonzero
section of degree \(2L-2\). Indeed the determinant is a section
of the pullback of the anticanonical bundle tensored with the
cotangent bundle of the parameter line of the normalization. Its
vanishing identically would imply that the motion is everywhere
tangent, which gives zero derivative on the image curve. One can
also see the last statement by differentiating an irreducible equation
of the image on its smooth open and then using divisibility by that
equation. Reparametrization in the source direction does not affect
the determinant.

Here are the lower bounds compared to half the D contact order. All
centering of local expansions is at the corresponding moving preimage.

* At a point on one smooth component with order j the bound is
  \(j-1\). This has a deficit of \(1/2\) only for \(j=1\).
  If the image point on that component is fixed, the bound is
  at least j, a gain of at least \(1/2\) for a simple point.
* For two transverse components with orders i and j the bound is
  \(i+j-1\), with no deficit.
* At \((\alpha,\alpha)\) for one of the three fixed marks the
  three local orders are \(m,m,t\) with \(t\ge m\). Two components
  of largest combined order are transverse, giving \(m+t-1\).
  There is a deficit of \(1/2\) only at \(t=1\), where f has a
  simple zero. If the point is mixed, the two shifted orders are
  unequal with odd sum and the diagonal order is odd. Hence m is
  odd and \(t>m\) is even. The bound is then at least half the total,
  although the point is counted among the f-odd marks.

All these estimates follow by putting the centered local coordinates
into the determinant and differentiating. The derivative of the moving
center itself gives a multiple of the source differential and cancels.

## Fixed curves before the G pencil

Suppose first that the image in the normalized coordinates is
independent of b, so b is generic over that curve. Equivalently
we may keep a and the three shifts fixed up to translation, and
vary the denominator \(z+w\) by a constant. In coordinates where a
is infinity write \(h=z+w\) and use \(f=(w-z)/(h-\tau)\) up to
a nonzero constant, with \(\tau\) generic. The integer
\(d=\deg h\) counts the d isolated simple odd poles added this way.
They are away from all named incidences by separability. The mixed
point must be at a triple \((\alpha_i,\alpha_i)\), with unequal
shifted orders. In fact at finite unequal coordinates where f has
odd order the point is one of the generic isolated poles, and at
simultaneous poles of z and w, an odd order of f requires equal
pole depths and hence even order of (1). When only one is polar
the ratio has order zero. The triple condition implies that both
maps are nonconstant and that h is nonconstant: the shifted
orders would be equal on a line \(h=\text{constant}\).

If the curve moves with a, apply the determinant estimate in the
normalized coordinates. A simple D-contact not already yielding
a mark must occur at a shifted fiber with other coordinate a, or
at a diagonal point over \((a,a)\). Each of the former consumes at
least one pole of h. At the latter write \(u=1/z, v=1/w\) in
the coordinates where a is infinity. A simple diagonal contact has
order one in \(u-v\). If its f order is even, the order in
\(u+v-\tau uv\) is odd. Since at least one of u and v has order
one, that last order is one, except possibly when both orders are
one and the leading terms in \(u+v\) cancel. In that case the
generic choice of \(\tau\) gives order two and the f order is odd.
Thus each uncounted deficit consumes a pole of h. There are at most
d such deficits, all paid by the d generic isolated poles. The mixed
point itself incurs no deficit. The resulting bound is
\[
                        2L-2\ \ge\ 2L-(r-1)/2 .
\]
In particular \(r\ge5\).

Otherwise the curve is also independent of a. Generic a and b now
give \(d=p+q=L\), since the poles of z and w are simple and disjoint.
If \(r\le4\), the mixed point gives \(d\le3\). A pair of
degree-one maps cannot have unequal orders at the required triple.
Consequently the degrees are 1 and 2, the three isolated poles and
the mixed point use up all four marks, and no other mark is allowed.

To exclude this last case take the first map for the parameter and
write the second as a quadratic rational map Q. The mixed point means
that a marked value is a ramified fixed point of Q. The other two
marked values must map to marked values, since otherwise they leave
a simple shifted contact. Neither maps to the ramified fixed value.
If their images are distinct, each corresponding fiber must be
ramified to avoid an extra simple preimage. This would give at least
three ramification points of Q. Thus both map to the same remaining
mark, necessarily a fixed point, and the final marked value is a
branch value. Conjugate the ramified fixed point, the other fixed
point and the final mark to \(\infty,0,1\). Then \(Q(t)=c t(t-1)\)
and the remaining branch value is \(-c/4=1\). The derivative at zero
is 4. This gives another simple diagonal intersection and an extra
odd zero of f, a contradiction.

For \(r=5,o=4\), the mixed point leaves \(1\le d\le3\). At
\(d=2,3\) the generic isolated denominator fiber of d points is
Galois invariant and cannot be hit at the large prime. For \(d=1\)
each mixed point is rational because the function h has degree one
and the image \(2\alpha_i\) is rational. The complement of the
mixed point hit at the prime gives three Galois-invariant missed
points. These statements use the original rational coordinate system
and a rational normalization. The analogous assertions for a curve
with no rational smooth point are unnecessary.

## Motion of the two graph parameters

Suppose first that the image depends on a alone, in the sense of
nonzero image motion only for that parameter. This is exactly the
case just treated. If it depends on b alone the same argument
interchanges a and b. Indeed for generic a no shifted-fiber
preimages can lie on a fiber at a, so the possible extra exclusions
at fibers over b in the interchanged argument can only decrease the
interchanged mark count. In the case \(r=5,o=4\), the generic
denominator graph still supplies \(d\) isolated missed points and
any mixed point is a fixed triple.

Suppose now that the image moves in both directions. Count the
following lost simple preimages of D.
* In \(n_a\) count simple diagonal points over \((a,a)\) with
  even order of f and simple shifted contacts with the other
  coordinate a.
* In \(n_b\) count simple diagonal points over \((b,b)\) with
  even order of f.

The lists are disjoint. They cover all the simple D deficits not
already giving a mark. Indeed the diagonal and the G graph meet
only at \((a,a),(b,b)\). A simple contact with a single shifted
fiber in the open set gives a mark even if it is on G. If G has
odd order there, the odd f point replaces the shifted mark. If
G has even order, the primary comparison at a pole applies.
The triple deficits counted earlier give odd f zeros.

The determinant in the a direction gains at least \(1/2\) above
the baseline at each lost b point, whose image is fixed, and
has a deficit of at most \(1/2\) at each lost a point. Interchange
the two for the b direction. Write u for the number of counted
marks whose D contribution does not have a deficit. This includes
every mixed triple and every isolated odd G pole away from D. Hence
\[
  4\le r-u+n_a-n_b,\qquad 4\le r-u+n_b-n_a.                     \tag{2}
\]
In particular \(r\ge4\). For \(r=4\) both bounds are exact:
\(n_a=n_b=n,\ u=0\). There is no mixed triple. Every mixed
point is at G and on a single shifted fiber with shifted order
one. Each lost diagonal point has G order one as well. To see the
last assertion, work with the fixed point held still. In local
target coordinates \(x,y\) vanishing there the varying graph
pencil has equation \(x+y+cxy=0\). If its contact order were
at least two, its derivative with respect to the moving coefficient
would vanish to order at least two on the branch after centering.
Differentiating the determinant in coordinates the diagonal and
the current G graph would then give order at least two, contrary
to the exact gain of \(1/2\). At a lost simple shifted point the
pole-fiber order is one by the same exact gain, using the determinant
of the shifted and pole-fiber coordinates at its fixed image.

Remove the common prescribed vanishing factors from both normal
sections. At equality the two residual sections have degree n,
with zeros exactly the lost points of the opposite list. Thus
if \(n=0\) the image rank is one. If \(n>0\) it is two, and
the ratio of sections has degree n. At every mixed point over the
shift \(\alpha\), this ratio takes the same value
\[
  \frac{\partial_a I(\alpha)}{\partial_b I(\alpha)}
      =\left(\frac{\alpha-b}{\alpha-a}\right)^2,\qquad
 I(z)=\frac{(a+b)z-2ab}{2z-a-b}
\]
in any affine frame where the displayed operations are finite.
Indeed the shifted preimage is simple and the motion along its
fiber is exactly that of the other coordinate \(I(\alpha)\).
Consequently there are at most n such points per shift in the
rank-two case.

## The equality case of rank one

Fix one mixed shift \(\alpha_i\) and its moving partner
\(y=I(\alpha_i)\). The image curve is fixed over the pencil of
involutions interchanging \(\alpha_i,y\). Indeed image motion of
rank one has a one-dimensional kernel, which fixes the partner
because the curve has only finitely many intersections with the
shifted fiber. The kernel is therefore precisely that of the motion
of y. In characteristic zero this gives independence of the other
parameter, up to a finite field extension.

The G pencil has base points \((\alpha_i,y),(y,\alpha_i)\).
The general member meets the normalization simply outside the
base points by separability, away from any further fixed incidences.
Such a hit is an isolated odd G pole, impossible at equality.
Consequently the restriction of the pencil to the curve is
constant. The curve is a component of a member of this pencil.
A reducible member is a union of rulings, and the rulings at
\(\alpha_i\) are excluded. The other possibilities are the two
rulings at y. In original coordinates these read
\(z=-\alpha_i\) or \(w=-\alpha_i\).

An irreducible member is a Möbius involution graph. Its two fixed
points give distinct diagonal intersections. Away from the two
base points they both give marks, since the base points are
off the diagonal and a general other member avoids the fixed
points. Its two contacts at the base points are mixed. Thus all
the remaining four shifted preimages must be paired. A shifted
fiber meeting a fixed diagonal point is allowed in this count.
The involution permutes the other two marks. It cannot fix both:
an involution with two prescribed fixed points interchanges
\(\alpha_i\) with only one possible partner, whereas y is generic.
It therefore interchanges the remaining pair of marks. These are
the three graphs treated by the separate line and graph exclusions.
