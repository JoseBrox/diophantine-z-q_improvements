# Guarded circuit and degree certificate

The script degree.py implements an upper bound for the following
particular circuit. Use the 14 slope components of the 7 point
preimages, X,T,w,s,v and one selector variable, hence 20 in total.
All ordinary input coordinates have weight one. Over the base ring
adjoin b0,b1 of weight two for each preimage of slope u=u0+sqrt(2)u1
by the two components of
\[
 (b_0+\sqrt2 b_1)^2=u^4+4(3-\sqrt2)^2.
\]
The basis 1,b0,b1,b1² has weights 0,2,2,4. Indeed after extension to
Q(sqrt(2)) the two independent roots b0±sqrt(2)b1 obey monic
quadratics and have the usual product basis. The basis change to the
displayed elements is invertible with constant determinant and
respects the filtration both ways by the two quadratics. This proves
freeness and the filtered multiplication bounds before extension.
Take x=(u²+b)/2, y=u x. The equation and u nonzero imply x,y
are nonzero at either embedding. Every required nontorsion double
has such a preimage.

Use Jacobian coordinates x=A/C², y=B/C³ of weights 2r,3r,r
with r=1 for the starting chart and r=0 for constants. Guard
C at every step. For doubling put d=3A²−(3−sqrt(2))² C^4,
C'=2BC, A'=d²−8AB², B'=d(4AB²−A')−8B^4.
This gives r'=4r. For addition negate B of the second point if
subtracting. With D=A2 C1²−A1 C2², E=B2 C1³−B1 C2³ use
C'=D C1 C2, A'=E²−D²(A1 C2²+A2 C1²),
B'=E(D² A1 C2²−A')−B1(D C2)^3. Then r'=3(r1+r2).
Use six doublings for [64]. All forbidden additions are avoided
on true data by choosing h outside the finite forbidden set.

For any rational expression over Q(sqrt(2)) record a numerator
weight a and a scalar denominator weight b. Products add the pairs
and sums use a common product denominator. Inversion guards the
norm of the numerator and multiplies by its conjugate, so has pair
(a+b,2a). This remains valid for scalars. Conjugation and tracing
keep the same bound. The formal logarithm through degree 64 is the
degree-61 polynomial
\[
 \sum_{j=0}^{15}(-1)^j {2j\choose j}(3-\sqrt2)^{2j}
 z^{4j+1}/(4j+1),\qquad z=-AC/B.
\]
Use one common denominator raised to 61. The other rational operations
are exactly those in README with d=1. Constants, including all
powers of q_s, have weight zero. At each rational square root of
A/B of pair (a,b) guard B, adjoin the monic root of A B with
weight ceil((a+b)/2), and use that root divided by B. Include
all nonzero guards listed in README as factors of the guard,
taking quadratic-field norms for nonzero tests. No terminal-root
nonzero guard is imposed.

This gives four additional monic quadratic roots. Their weights
are bounded by 8,6781,20333,89322019898. The final algebra has
rank 262144, with 18 generators, basis weights at most
89322047048, generator weights at most 89322019898 and product
guard weight at most 112742091358. Apply the localized trace selector
of the [guarded trace construction](../localized_trace_selector_20261210/README.md)
to this basis, guard and generators. The branch product is one
polynomial in the 20 ordinary variables after clearing constant
denominators; it handles nilpotents and zero terminal roots.
The coarse degree ledger there yields the bound
\[
 1180328458956959147742048748945541386182066176 < 2^{150}.
\]
The estimate allows the full degree before cancellations.
