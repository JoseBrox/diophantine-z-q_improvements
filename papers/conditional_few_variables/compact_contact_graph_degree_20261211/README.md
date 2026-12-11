# A degree obstruction for quadratic presentations of the six-contact graph

Let \(a,b\in\mathbb Q\) satisfy \(a^2+b^2=1\), \(a\ne\pm1\), and set
\[
 D=1+F^2,\qquad M=\frac{a(F^2-1)+2bF}{D}.
\]
Fix positive distinct rational \(c_1,c_2,c_3\) with \(c_i+c_j>1\) for all \(i,j\). The six branches of the [compact contact construction](../compact_six_line_43_dimension_three_20261211/README.md) are
\[
 x=-c_i,\qquad x=M+c_i \qquad(1\le i\le3).
\]
Make any nonconstant rational base substitution \(F=h(z)\) and any fiberwise Möbius change \(A=\gamma_z(x)\), with \(h\) defined over \(\mathbb Q\) and \(\gamma_z\in\mathrm{PGL}_2(\mathbb Q(z))\). Let \(u(z,A)\) be a rational function with positive odd order on the affine images of the six branches (a branch identically at fiber infinity is omitted). Then the affine closure of its graph in \((z,A,u)\) has degree at least **11**. This bound is sharp. In particular it cannot be the exact dominant projection of a component of quadratic equations in \((z,A,u)\) and only two auxiliary coordinates.

The degree bound holds for arbitrary rational rescaling that keeps the indicated positive orders. It does not assert impossibility for a graph with odd-pole branches, a projection using coordinates already in another part of the construction, a non-fiberwise change of variables, or an arithmetic encoding whose geometric image is larger.

## 1. Degree from the transformed sections

Work geometrically on the projective base and write \(R_i(z)\) for the transformed branch sections, retaining the two triples. Let \(d_i\) be the degree of \(R_i\) as a rational map to \(\mathbb P^1_A\); a constant, including infinity, has degree zero. Write \(f_\infty\) for the number of these sections that take a finite value at \(z=\infty\).

A finite section \(R_i=P_i/Q_i\) written with coprime polynomials gives the irreducible primitive factor \(Q_i A-P_i\) of total degree \(d_i+\mathbf 1_{R_i(\infty)\ne\infty}\). This also holds for a finite constant, including zero. The identically infinite section contributes neither a factor nor a term to the degree formula. Thus the product of the distinct finite branch factors has degree
\[
 B=\sum_i d_i+f_\infty.
\]
If \(u=N/S\) with coprime polynomials, positive order makes all these factors divide \(N\). The graph equation \(Su-N=0\) is irreducible by primitivity and linearity in \(u\). Its degree is at least \(B\).

For sections \(R_i,R_j\) let \(\Delta_{ij}\) denote their local intersection order on the base, the valuation of the determinant of their primitive homogeneous pairs. These orders are nonnegative, and their global sum is \(d_i+d_j\). Therefore the total over all six intratriple pairs and all base places is \(2\sum_i d_i\).

## 2. Lower bound over the rational base

At a pole of \(M(h(z))\) of order \(e\), take one pair \(i,j\) from the first triple and one pair \(k,l\) from the second. The cross-ratio given by the two within-triple differences over the two cross differences has valuation \(2e\) in the original chart, hence also in the transformed chart. In primitive pairs this implies \(\Delta_{ij}+\Delta_{kl}\ge2e\), since the two cross terms are nonnegative. Summing over the nine choices shows that the six intratriple pairs contribute at least \(6e\) there. The function \(M\) has degree two and has no real pole; its numerator is nonzero at \(F=\pm i\). Thus the poles of \(M\circ h\) have total order \(2\deg h\), giving
\[
 \sum_i d_i\ge6\deg h.
\]
This suffices if \(\deg h\ge2\).

Assume \(\deg h=1\). There are two conjugate nonreal simple poles, already contributing at least 12 to the sum of intratriple intersection orders. At every real place the original six values are pairwise distinct: \(M\circ h\) takes values in \([-1,1]\), while \(c_i+c_j>1\). Normalize a local matrix for \(\gamma\) so its entries are integral and not all reduce to zero. At a real place, rank-two reduction keeps the six values distinct; rank-one reduction sends at least five values to one point, since at most one original value lies in the kernel.

If at \(z=\infty\) at least five transformed values are finite, then \(B\ge6+5=11\). Otherwise the matrix there has rank-one reduction and sends at least five values to infinity. Suppose \(B\le10\). If exactly five go to infinity, then \(\sum d_i\le9\), of which \(2\sum d_i\le18\) is the intersection total; the two nonreal poles cost 12 and infinity costs at least four intratriple intersections. If all six go to infinity, \(2\sum d_i\le20\) and infinity costs at least six. In both cases the remaining allowance is at most two. A rank-one reduction at any other real place would cost at least four, which is impossible. Consequently all finite contributions to each intratriple pair are even in total, by complex conjugation.

Let \(j\ge1\) be the order of the determinant of the matrix at infinity. A pair of original values not in the kernel gives transformed primitive vectors with determinant of order exactly \(j\). There are at least four such intratriple pairs among the five colliding values. If \(j\ge2\), their contributions alone are at least eight; in the six-colliding case there are either six nonkernel pairs or also two further pairs with the kernel value, costing at least ten in either case. These bounds exceed the respective infinity allowances \(18-12\) and \(20-12\). Hence \(j=1\). The original kernel value, if one exists, then has transformed reduction different from the common nonkernel reduction: use local Smith form \(\operatorname{diag}(1,\pi)\) and divide its image by the uniformizer \(\pi\). Some full triple is made up of nonkernel values and the three pairwise intersection orders in that triple at infinity are all one. Since their finite contributions are even, all three pairwise sums \(d_i+d_j\) would be odd, impossible. This proves \(B\ge11\).

Sharpness is attained by \(h(z)=z\), \(A=D(x+c_1)\), and the original score \(u=5q D\prod_i(x+c_i)(x-M-c_i)\), with fixed nonzero \(q\). One branch factor is \(A\) and the other five have degree two: their highest \(F^2\) coefficients do not vanish since \(c_i\ne c_1\) in the other fixed factors and \(a+c_i+c_1\ne0\) in the moving factors. The primitive denominator is \(D^5\), so the graph degree is exactly 11.

## 3. Quadratic projection bound

If a component of a common zero set of quadratics in five affine coordinates projects densely onto the graph, its dimension is at least two and its codimension at most three. At its generic point one can take as many generic linear combinations of the quadratic generators as that codimension, making the component an irreducible component of their zero set locally. Affine Bézout, or successive proper cuts through the component, bounds its degree by \(2^3=8\).

Linear projection cannot increase the degree of the closure of an image: intersect the image with a general complementary linear subspace, pull back that slice, and add general linear cuts in the source until the fibers are zero-dimensional. Every point of the general image slice has a nonempty sliced fiber and the number of source points is at most the degree of the original component. Thus the graph would have degree at most eight, contradicting the lower bound. See also [the Stacks Project, *Projections*](https://stacks.math.columbia.edu/tag/0B1N) for the projective projection framework.
