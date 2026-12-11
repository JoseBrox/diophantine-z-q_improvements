# Degree-three rational graphs for the unequal split cubics

Let the four branch places of the source and target be \(\{-1,0,1,\infty\}\) and \(\{0,1,3,\infty\}\), in either order. There is no degree-three rational map \(R\) over \(\mathbb Q\) such that the geometrically connected curve
\[
 w^2=A(x)B(R(x))
\]
has genus zero, where \(A,B\) have the indicated branch configurations. The result is unchanged by rational Möbius coordinates and constant quadratic twists. It adds to the [degree-two exclusion](unequal_pair_low_degree.md), and does not address unbounded-degree rational graphs or a Diophantine variable count.

## Branch enumeration

Write \(b\) for the number of odd preimages of the four target branches, and \(\ell\) for their overlap with the four marked source places. Genus zero gives \(b=2\ell-2\). Riemann–Hurwitz gives \(b\ge4\): above the four target places, count an odd preimage of ramification index \(e\) by \(e-2\lfloor e/2\rfloor\) and use \(\lfloor e/2\rfloor\le e-1\). Hence \((b,\ell)=(4,3)\) or \((6,4)\).

For \(b=4\), the genus-one cover with squareclass \(B(R(x))\) has four rational branch points (three marked and the remaining singleton). Its natural degree-three morphism to the target elliptic curve becomes a rational isogeny on choosing a rational branch origin and translating the image to the origin. Its dual would be a rational cyclic 3-isogeny from the target. The two target 3-division polynomials are \(3x^4-6x^2-1\) and \(3x^4-16x^3+18x^2-9\), neither with a rational root by the [exact replay](check_degree_three.mjs). Both nonidentity points of a cyclic order-three kernel have the same \(x\)-coordinate, so a rational cyclic kernel would give a rational root. For the standard division-polynomial and dual-isogeny facts see [Silverman, *The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-1-4612-0851-8).

For \(b=6\) exactly three units of \(\sum\lfloor e/2\rfloor\) occur over the four target places. There are two possibilities: one index-three ramification point and two simple ramification points there, or three simple ramification points there and the fourth simple ramification point over a non-target value. Their target values are distinct because a cubic fiber cannot contain two ramified points. Their points and values are rational: the target values are rational by hypothesis and in a degree-three fiber the ramified point is unique.

If there is index-three ramification, send that point and value to infinity and the two other critical points and values to \(0,1\). The cubic becomes \(3x^2-2x^3\). Three rational odd preimages are \(-1/2,3/2,\infty\); the remaining target level belongs to the target cross-ratio orbit. For \(\{0,1,3,\infty\}\) none of its six values gives a rational preimage. For \(\{-1,0,1,\infty\}\), only the level \(1/2\) gives a rational preimage, namely \(1/2\). These assertions are rational-root tests in the replay. The only possible four-point set in the latter case is harmonic (the three finite places form an arithmetic progression), whereas the source is the nonharmonic configuration. Thus index-three ramification cannot occur.

## Three simple critical points over target places

Normalize these points and their values to \(0,1,\infty\). The map has a double zero at zero and a double pole at infinity; the value and derivative at one give
\[
 R_a(x)=\frac{x^2(x-a)}{(3-2a)x+a-2},\qquad a\in\mathbb Q .
\]
Exclude \(a=0,3/2\) (index-three or lower degree) and \(a=1,2\) (cancellation). Three simple companion points are \(a,\ a-2,\ (2-a)/(3-2a)\). The remaining target level \(\rho\) lies in its six-value or three-value cross-ratio orbit; its preimages are the roots of
\[
 f(x)=x^3-ax^2-\rho(3-2a)x-\rho(a-2).
\]
They are distinct and disjoint from the companions, since the fourth ramification lies away from the target set. All four source places must be among these simple odd preimages and have the source cross-ratio. In particular at least one of the source places comes from \(f\).

* **One point from \(f\).** With all three companions \(p,q,u\), set \(T(x)=(x-p)/(x-q)\). One must have \(T(x)=kT(u)\) for some \(k\) in the source cross-ratio orbit. Substitute the corresponding rational function of \(a\) into \(f\) and clear denominators. Rational-root tests leave only discarded \(a\)'s.
* **Two points from \(f\).** Choose the two companions \(p,q\) and transform by the same \(T\). If \(F\) is the degree-at-most-three polynomial obtained by clearing denominators in \(f(T^{-1}(t))\), then \(\operatorname{Res}_t(F(t),F(kt))=0\) for some \(k\) in the source orbit. No legitimate preimage is lost: the two \(f\)-roots are not companions, so their transformed values are finite and nonzero. Rational-root tests of all resultants, followed by exact specialization of \(f\) at each nondegenerate candidate \(a\), show that each such specialized cubic has fewer than two rational roots. Thus even a candidate introduced by clearing denominators cannot yield a valid map.
* **Three points from \(f\).** For each remaining companion \(p\), evaluate the relative binary quartic invariants \(I,J\) of \(f(x)(x-p)\) after clearing denominators. The two sources, represented by \(XZ(X-Z)(X+Z)\) and \(XZ(X-Z)(X-3Z)\), have \((I,J)=(3,0),(7,20)\). Hence one must have \(J=0\) or \(343J^2-400I^3=0\), respectively. See [Fisher, *On binary quartics and the Cassels–Tate pairing*](https://www.dpmms.cam.ac.uk/~taf1000/papers/bq-ctp.pdf). Exact rational-root tests of these polynomials in \(a\) leave only discarded parameters.

The [standalone BigInt replay](check_degree_three.mjs) performs all of these finite tests by exact rational-root enumeration after symbolic elimination. In particular this is not a bounded-height search for maps.

