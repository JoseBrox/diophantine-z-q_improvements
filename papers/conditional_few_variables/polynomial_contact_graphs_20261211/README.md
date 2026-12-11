# Low-genus graphs for two split cubic contacts

Let \(A,B\) be squarefree cubics over a characteristic-zero field. For a nonconstant polynomial \(R\) of degree \(d\), consider the smooth projective double cover of the \(x\)-line defined by
\[
 v^2=A(x)B(R(x)).
\]
If it is geometrically connected of genus \(g\), then
\[
 d\le 2g+2\quad(d\ {\rm even}),\qquad
 d\le 2g+3\quad(d\ {\rm odd}).
\]
These bounds are sharp for every \(g\ge0\), even for split cubics over \(\mathbb Q\).

For the specific pair \(A(x)=x(x-1)(x+1)\), \(B(x)=x(x-1)(x-3)\), the connected genus-zero **polynomial** graphs over \(\mathbb Q\) are exactly the 18 affine maps matching two finite roots, in either direction. Among **Möbius** graphs there are exactly 96 in either direction, including those 18 affine maps. These results restrict low-genus graph strata of the double cover \(v^2=A(x)B(y)\); they do not exclude other rational graphs, higher-bidegree curves, or isolated rational points.

## 1. Sharp polynomial degree bound

Let \(b\) be the number of geometric places where \(B(R)\) has odd order, and \(\ell\) the size of their intersection with the four odd places of \(A\). Let \(\delta\) be the parity of \(d\). There are \(b-\delta\) odd places over the three finite roots of \(B\), since \(R\) has just one pole, at infinity. Over the \(i\)-th finite root, if \(b_i\) points have odd local degrees, there are at most \((d+b_i)/2\) distinct points in all: each remaining local degree is even and at least two. Thus the finite ramification over these three roots is at least \((3d-b+\delta)/2\). The full finite ramification budget of a degree-\(d\) polynomial is \(d-1\), by [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B). Therefore \(d\le b-\delta-2\).

The product \(A(x)B(R(x))\) has \(4+b-2\ell=2g+2\) odd places. If \(d\) is even then \(\ell\le3\), and if \(d\) is odd then \(\ell\le4\). Substituting \(b=2g-2+2\ell\) gives the assertions. The same proof for a squarefree target polynomial of degree \(s\) gives \((s-2)d\le b-\delta-2\), now with \(\delta\equiv sd\bmod2\). No estimate of this form follows for rational \(R\) merely by also counting the preimages of infinity.

For sharpness take \(R=T_d\), the degree-\(d\) Chebyshev polynomial, and source roots \(-1,1,2\), target roots \(-1,1,T_d(2)\). The only critical values of \(T_d\) are among \(\pm1\); the \(d-1\) critical points are simple, and the endpoints \(\pm1\) are unramified. These facts follow from \(T_d(\cos\theta)=\cos(d\theta)\) and its derivative (see [DLMF, §18.5](https://dlmf.nist.gov/18.5) and [§18.9](https://dlmf.nist.gov/18.9)). Hence the two fibers at \(\pm1\) contribute two odd places total, while the fiber at \(T_d(2)>1\) contributes \(d\) simple places. Thus \(b=d+2+\delta\), \(\ell=3+\delta\), and the number of odd places of the product is \(d-\delta\). Choosing \(d=2g+2\) or \(2g+3\) realizes equality.

## 2. Genus-zero polynomial graphs for the unequal pair

For the specific root triples \(\{-1,0,1\}\) and \(\{0,1,3\}\), connected genus zero allows only degrees one, two, and three.

If \(d=1\), then genus zero requires an overlap of exactly two of the three finite roots. The map is determined by the source pair and its ordered target pair. Each of the \(3\cdot6=18\) choices is different, since no affine map sends all three source roots to all three target roots: only one triple is in arithmetic progression.

If \(d=2\), equality in the ramification bound forces the unique critical point to lie over a target root. The other two levels have four simple lifts in total, three of which must be the finite source roots. The two source roots at the same level determine the critical point as their midpoint. Relative to the critical value, the ratio of target-value differences is the square of the ratio of the third source root's distance from this midpoint to the paired distance. For source \(\{-1,0,1\}\) the only nonzero possible square ratio is \(9\), whereas the ordered ratios of differences at the target are \(3,1/3,-2,-1/2,2/3,3/2\). In the reverse direction the possible squared distances are \(25,1/9,4\), whereas the target ratios are \(2,1/2,-1\). Neither direction is possible.

If \(d=3\), equality forces both finite ramification contributions onto target roots, and each odd lift is simple and each even lift double. The two critical points lie above distinct target roots (a degree-three fiber cannot have two double points), and each is rational because the double point over its rational critical value is unique. Normalize the points to \(0,1\) and their values to \(0,1\); the polynomial becomes \(3z^2-2z^3\). The only odd lifts over the critical values are \(3/2,-1/2\). The third target level normalizes to one of \(3,1/3,-2,-1/2,2/3,3/2\) for the target \(\{0,1,3\}\), or \(2,1/2,-1\) in the reverse direction. The rational-root theorem gives no rational lift for any of these levels except \(1/2\), whose unique rational lift is \(1/2\). In that case the three available odd rational lifts are in arithmetic progression, unlike the source triple \(\{0,1,3\}\). But genus zero here requires all three finite source roots to be among the odd lifts. This excludes the cubic cases.

## 3. All degree-one rational graphs for genus zero

For a Möbius map, the odd branch sets each have four points and genus zero is equivalent to an overlap of three. No overlap of four is possible in either direction: the two cross-ratio orbits of the four-point sets including infinity are \(\{-1,1/2,2\}\) and \(\{3,1/3,-2,-1/2,2/3,3/2\}\), which are disjoint. Choosing three source points, three target points, and a bijection determines a unique rational Möbius map; there are \(4\cdot4\cdot6=96\) of them with no duplicates, as a duplicate would match four points. Exactly 18 match infinity to infinity: choose the two remaining points in each triple and their order. The other 78 have a finite pole. In each case the normalized double cover is rational over \(\mathbb Q\), since it has two rational branch places and hence a rational point.

The polynomial degree bound cannot be carried over to rational maps. For example, compose any of the 96 degree-one maps with the maps on the target \(x\)-line induced by multiplication by positive integers on the elliptic double cover \(w^2=B(x)\). The pullback squareclass of \(B\) does not change: the \(w\)-coordinate after multiplication is odd under negation and therefore is \(w\) times a rational function of the old \(x\)-coordinate. The same genus-zero lifts therefore occur at unbounded rational map degrees.
