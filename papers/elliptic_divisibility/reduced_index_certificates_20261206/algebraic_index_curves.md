# Polynomial relations on the integer indices

The [diagonal scalar receiver](../shared_scalar_reference_20261206/README.md) uses
two nonzero integer indices \(c,j\), with
\(r=|c|/\gcd(|c|,|j|)=\operatorname{den}(j/c)\).
Its sufficient growth test asks for
\(\log\max(1,|c|,|j|)\ge K r^\eta\) with fixed \(K,\eta>0\)
and with unbounded \(r\) as the forced anchor increases.

**Proposition.** Fix a nonzero polynomial \(F\in\mathbf Q[C,J]\).
On each irreducible component of \(F=0\), there is either a uniform bound
on \(r\) or a constant \(A\) such that every integral point with \(cj\ne0\)
satisfies
\[
 \log\max(1,|c|,|j|)\le A(1+\log r).
\]
The choice between the two conclusions may depend on the component. In particular
a finite list of fixed polynomial relations on the two integer indices cannot
supply the displayed positive-power growth on a sequence with unbounded \(r\).
This also rules out further selection of points *within* that finite union.
Both alternatives occur, for instance on \(j=c^2\) and \(j=c^2+1\).

## Several coordinates and several denominators

Let \(C\subset\mathbf A^s_{\mathbf Q}\) be a geometrically integral
affine curve defined as a closed subvariety. Let \(f_1,\ldots,f_m\)
be fixed rational functions on \(C\). At a nonsingular integral point
\(P=(a_1,\ldots,a_s)\) where all the values are defined, set
\[
 H(P)=\log\max(1,|a_1|,\ldots,|a_s|),\qquad
 L(P)=\log\operatorname{lcm}_{i}\operatorname{den}(f_i(P)).
\]
Either \(L(P)\) is bounded or \(H(P)\ll 1+L(P)\).
Here constants depend on the fixed curve, embedding and list of functions.
A single extra index tied to the others by equations that keep the entire
index locus one-dimensional is therefore covered.

**Proof.** Let \(X\) be the smooth projective normalization of the projective
closure of \(C\), \(I\subset X\) the points over the hyperplane at infinity
and \(U=X\setminus I\). Each \(f_i\) induces a morphism \(X\to\mathbf P^1\),
with constants treated separately. Split its pole divisor as
\(D_i+E_i\), where \(D_i\) is supported in \(U\) and \(E_i\) in \(I\).
These effective divisors descend to the field of definition. If all
\(D_i=0\), each \(f_i\) is regular on the affine normalization \(U\).
Its coordinate ring is integral over the affine coordinate ring of \(C\).
Multiply each monic dependence relation by appropriate powers of one
integer \(b>0\) to make \(bf_i\) integral over
\(\mathbf Z[a_1,\ldots,a_s]\), interpreting the letters as coordinate
functions. At every nonsingular integral point, \(bf_i(P)\) is then a
rational algebraic integer, so every denominator divides \(b\).
[Normalization, Stacks Project, §33.27](https://stacks.math.columbia.edu/tag/0BXQ).

Otherwise fix \(i\) with \(\deg D_i>0\) and lift \(P\) to its unique
rational point on \(X\). For each finite place \(v\), the local Weil
function of the effective divisor \(E_i\) is bounded below on the
projective curve, by constants zero outside finitely many places. By
additivity and pullback from infinity on \(\mathbf P^1\),
\[
 \lambda_{D_i,v}(P)\le\log^+|f_i(P)|_v+O_v(1).
\]
The sum of the positive parts on the right over the finite places is
\(\log\operatorname{den}(f_i(P))\le L(P)\). At the real place,
\(\lambda_{D_i,\infty}(P)\) is uniformly bounded above on the integral
points under consideration. Indeed choose a compact neighborhood of \(I\)
in \(X(\mathbf C)\) disjoint from \(D_i\). On this neighborhood the
local height is bounded above. Its complementary closed region away from
\(I\) has bounded affine coordinates, hence contains only finitely many
integral points. A slightly smaller open neighborhood of \(I\) with
closure in the first justifies taking this complementary closed region.
We have proved \(h_{D_i}(P)\le L(P)+O(1)\).

Write \(H_0\) for the pullback of the projective hyperplane class. For a
large fixed integer \(k\), \(kD_i-H_0\) has positive degree and is ample
on \(X\). Its height is bounded below, since some positive multiple
induces a projective embedding. Thus
\(H(P)=h_{H_0}(P)+O(1)\le k h_{D_i}(P)+O(1)\), proving the assertion.
The argument actually gives this inequality for the *individual* denominator
of every \(f_i\) with a finite pole.
[Bombieri and Gubler, *Heights in Diophantine Geometry*, §§2.2–2.4](https://doi.org/10.1017/CBO9780511542879.004).

For the proposition take \(s=2\) and \(f=J/C\), omitting components on
which \(cj=0\). Zero-dimensional loci and singular points of the reduced
curve supply only finitely many values and are absorbed into constants.
A rationally irreducible but geometrically reducible component has rational
points only in the finite intersections of distinct Galois conjugates.
This proves the assertion for an arbitrary \(F\), including repeated factors.

## Number fields and the archimedean term

Over a fixed number field \(K\) use absolute heights, with local weights
\(n_v=[K_v:\mathbf Q_v]/[K:\mathbf Q]\). Write \(L_K(P)\) for the sum
of \(n_v\max_i\log^+|f_i(P)|_v\) at finite places. This is the log norm
of the least common denominator ideal divided by \([K:\mathbf Q]\).
The no-finite-pole alternative still bounds every denominator ideal at
\(\mathcal O_K\)-integral points by one fixed ideal, by the same integral
dependence argument. When \(D_i\ne0\), the general conclusion is
\[
 h_{H_0}(P)\ll 1+L_K(P)+
   \sum_{v\mid\infty}n_v\max(0,\lambda_{D_i,v}(P)).
\]
The proof is the same local inequality and ample comparison. In
particular, the rational-index obstruction still holds when both the
index curve and its affine coordinates are defined over \(\mathbf Q\),
the coordinates of \(P\) are rational integers, and the functions
\(f_i\) have coefficients in a fixed number field. Apply the archimedean
compactness argument to each conjugate of the functions and divisor.
This extension adds no witness coordinates.

For general \(\mathcal O_K\)-integral indices the archimedean term matters.
On the line \(j=1\) over \(K=\mathbf Q(\sqrt2)\), take
\(c=m(1+\sqrt2)^h\) for positive rational integers \(m,h\). The
denominator ideal of \(j/c\) is exactly \((m)\), whose normalized log norm
is \(\log m\). The height of \(c\) tends to infinity with \(h\) at fixed
\(m\), and can exceed any prescribed function of \(m\) as \(m\) varies.
A field-valued index application must therefore supply an archimedean
hypothesis, control the units, or retain the local proximity term.

This restriction concerns algebraic curves of integer indices. A genuine
surface of three independent index roles with one equation, a relation
depending on the input, or a predicate on the elliptic *point coordinates*
can have different behavior. The proposition establishes no variable-count
record.
