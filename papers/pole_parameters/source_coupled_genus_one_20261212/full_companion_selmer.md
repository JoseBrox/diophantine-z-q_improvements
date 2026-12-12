# Full 2-descent can certify the one-parameter terminal

Let \(E,E'\) be the curves of the [local isogeny matrix](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/50cd5e8fb46b70a4651b4b45a2a18b960f541444/papers/pole_parameters/source_coupled_genus_one_20261212/isogeny_local_matrix.md), with \(\phi:E\to E'\), \(\psi:E'\to E\), and \([D]\in S_E=\operatorname{Sel}_{\psi}(E')\) the locally admissible target. The companion \(E'\) has full rational 2-torsion. Write \(S_{E'}=\operatorname{Sel}_{\phi}(E)\).

**Criterion.** If \(\dim_{\mathbf F_2}\operatorname{Sel}_2(E')\le3\), then the target class is represented by a rational point on \(E\), under the same pointwise rational-two-torsion 2-converse used for the previous two-isogeny criterion. Indeed, failure gives a nonzero class in \(\Sha(E')[\psi]\subset\Sha(E')[2]\). The full Kummer exact sequence has dimension sum
\[
 \dim\operatorname{Sel}_2(E')=2+\operatorname{rank}E'(\mathbf Q)+\dim\Sha(E')[2].
\]
Hence rank is zero and \(\Sha(E')[2]\) has dimension one. In particular the full \(2^\infty\)-Selmer corank is at most one. The [pointwise 2-converse, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/paper.pdf) gives finiteness of \(\Sha(E')\). A finite 2-primary group with the nondegenerate alternating Cassels–Tate pairing has even dimension in its subgroup killed by two, a contradiction. Equivalently, one can assume finiteness of the 2-primary group directly. No new proof of either deep input is claimed.

Because \(E'[2]\) is split, \(\psi E'[2](\mathbf Q)=E[\phi](\mathbf Q)\). The composition-of-isogenies Selmer sequence therefore gives an injection \(S_E\hookrightarrow\operatorname{Sel}_2(E')\), with quotient equal to the subspace of \(S_{E'}\) that lifts. Thus the old dimensions \((1,2)\) imply the bound. On the prepared nonsquare \(z,D\) case, the two visible companion classes \([-D],[-Dz]\) are independent and already lift (they come from rational torsion). Therefore the new criterion still requires \(S_E\) to have exactly dimension one, but only asks that the **liftable** part of \(S_{E'}\) have dimension two. One need not eliminate nonlifting classes at the isogeny stage.

## Exact full 2-descent computation

For \(E':y^2=x(x+A)(x+B)\), \(0<A<B\), the two Kummer coordinates are \(([x],[x+A])\); the third is determined by their product. At \(x=0,-A,-B\), the representatives are \((AB,A),(-A,-A(B-A)),(-B,-(B-A))\); infinity is trivial. The relevant rational squareclasses are supported on \(-1\), 2 and the numerator/denominator primes of the separate rational values \(A,B,B-A\). Indeed, outside that set the three roots are integral and distinct modulo the odd prime. At a polar \(x\) all three factors have the same negative valuation, necessarily even if the product is square. At integral \(x\) at most one factor can have positive valuation, which must be even. The whole local image is therefore unramified there, since it has size four. At the real place the signs are \((+,+)\) or \((-,-)\). At each other prime, the local image has size four for odd \(p\) and eight for \(p=2\), from \(E'(\mathbf Q_p)/2E'(\mathbf Q_p)\) and split \(E'[2]\).

The attached exact sampler computes that image by generating it from certified local points and stopping at its known size. It also has a finite exhaustive bound. Scale \(x\) by a square power of \(p\) to make all roots integral. Let \(L\) be the maximum valuation of their pairwise differences, plus two at \(p=2\). For any finite nontorsion abscissa, choose a closest root \(r\), and set \(k=v_p(x-r)\). If \(k<-2\), all differences have the class of \(x\), hence all are square when the product is square. If \(-2\le k\le L\), replacing its unit parameter \((x-r)/p^k\) by one of the units modulo \(p\) (modulo 8 at 2) preserves the classes of all differences: their depths are at most \(k\). If \(k>L\), all the other differences already have the classes of the corresponding root differences. Replace \(k\) by the matching parity in \(\{L+1,L+2\}\) and again replace the unit parameter by a representative. This preserves all three classes. Torsion and infinity are inserted explicitly. Thus finitely many exact rational \(x\) tests capture the image. No approximation to a real or \(p\)-adic point is used.

Pulling back the annihilators of these local images to two copies of the signed prime generators gives the full Selmer kernel by binary row reduction. The local pair encoding uses valuation parity and the nonsquare-unit bit at odd \(p\), adds the two unit bits for \(-1,5\) at 2, and uses the sign bit over the reals; second coordinates are bit-shifted.


## Closed local rows on the prepared source

The sampler works on general positive nondegenerate scalars. On the preparation of the isogeny note, the full rows also have closed forms. At an odd prime write \(V_p=\mathbf Q_p^\times/\mathbf Q_p^{\times2}\), \(U_p\) for the unit-class subgroup, and \(\Delta V_p\) for the diagonal. Entries are pairs \(([x],[x+A])\); use the first applicable row.

| Condition | Full local image |
|---|---|
| \(v_p(D)\) odd | \(\langle(1,[D]),([-D],[-1])\rangle\) |
| \(v_p(z)\) odd | \(\langle([z],1),([-1],[-z])\rangle\) |
| \(v_p(z)\ne0\) even | \(\Delta V_p\) if \([Dz]=1\); otherwise \(U_p\times U_p\) |
| \(z\equiv-1\bmod p\) | \(V_p\times\{1\}\) if \([D]=1\); otherwise \(U_p\times U_p\) |
| \(z\equiv1\bmod p\) | \(\{1\}\times V_p\) if \([-D]=1\); otherwise \(U_p\times U_p\) |
| \(z\) a unit, \(z\not\equiv\pm1\bmod p\) | \(U_p\times U_p\) |

In the first row \(z\) is locally square, and in the second \(D\) is locally square, by the same valuation argument as in the two-isogeny table. In both cases the displayed pairs come from the torsion representatives and their parity vectors are independent, accounting for the whole order-four image.

For the three cluster rows use the following elementary calculation. After square scaling and translation, the curve has the form \(y^2=x(x-a)(x-b)\) with \(v_p(a)>0\) even and \(b\) a unit. Use the Kummer coordinates of the two clustered roots \(0,a\). The unramified diagonal is always present. If \(b\) is nonsquare, use the torsion point \(x=b\) for the nonsquare diagonal class. If \(b\) is square, scale \(b\) to \(1\) and choose a unit \(x\) of nonsquare residue but with \(x-1\) a nonzero square residue. Such an \(x\) exists since \(\sum_t\chi(1+t^2)=-1\); then \(x-a\) has the class of \(x\). If \([-b]\ne1\), the torsion pair at \(0\) is \(([ab],[-a])\), a unit pair with nonsquare product. Together with the unramified diagonal it gives all unit pairs. If \([-b]=1\), every pair is diagonal: near the cluster \(x-b\) has square class, and elsewhere \(x,x-a\) have the same class. An \(x\) of depth one inside the cluster gives the odd diagonal since \(v_p(a)\) is positive even. This proves the claimed alternatives. For nonunit even \(z\) the cluster is \(0,-A\) and the negative of the outsider root has class \([Dz]\); at \(-1\) the cluster is \(0,-B\) and the outsider has negative class \([D]\); at \(+1\) scale by \(b_{\mathrm{isog}}^2=(4z/(1-z))^2\), the two nonzero roots cluster and the negative of the translated outsider has class \([-D]\). The unused coordinate is the product of the other two, so transforming back gives the table. The remaining good-reduction case is the unramified one above.

At \(2\) the full image is generated by \(([-1],1),([2],[2]),([5],[5])\). To see this, scale the square \(D\) to \(1\) and scale \(e\) to a unit \(e_0\equiv7\bmod8\) in the \(e\)-model. The companion is \(y^2=x(x+b_0^2)(x+4g_1)\), with \(v_2(b_0)\ge4\), \(g_1=e_0+b_0^2/4\equiv7\bmod8\). The first generator is the torsion pair at zero. At \(x=8\) the first two factors have the class of \(2\) and the third \(4(g_1+2)\) is square. At \(x=4(4-g_1)\) the first two factors have the class of \(5\) and the third is \(16\). These three independent pairs exhaust the order-eight image. The real row is unchanged. The script compares the exact sampled rows to these closed forms whenever the input satisfies the preparation.


## A pairing that computes the liftable first-coordinate classes

The same local data give a smaller matrix if only liftability is needed. Write the Hilbert symbol additively as \(h_v\). Let \(L\) be the sum of the local squareclass spaces over the finite prime support and infinity, and \(G\subset L\) the image of rational squareclasses supported there. Global reciprocity makes \(G\) isotropic for \(h=\sum_v h_v\). It is self-orthogonal: if there are \(n\) odd finite primes, \(L\) has dimension \(2n+4\), and \(G\) has dimension \(n+2\) by the independent prime and sign generators. The map is injective by their valuations and the real sign.

Let \(M_v\) be the full local pair row, and \(K_v=\{b:(1,b)\in M_v\}\). The row \(M_v\) is self-dual for \(((a,b),(a',b'))\mapsto h_v(a,b')+h_v(a',b)\), by local Tate duality (or directly from the closed table). Therefore \(K_v^\perp\) is its first projection. Put \(K=\bigoplus_v K_v\). For \(a\in S_{E'}=G\cap K^\perp\) choose any \(b_v\) such that \((a,b_v)\in M_v\). The form
\[
 P(a,t)=\sum_v h_v(t,b_v),\qquad t\in S_{E'},
\]
is independent of the choices and bilinear. Its radical equals the liftable first projection: the choice of second coordinates forms the coset \(b+K\); it meets \(G\) if and only if \(b\in G+K=(G\cap K^\perp)^\perp\). Outside the support all unit pairs are permitted, so no additional edge conditions are omitted.

The form is symmetric by local pair orthogonality and is alternating. Indeed, the Steinberg relation \(h_v(-x/A,1+x/A)=0\) rewrites on each Kummer pair as
\[
 h_v(a,b_v)=h_v(a,A)+h_v(-A,b_v).
\]
It also holds at torsion and infinity by continuity of Kummer classes. The first summed term vanishes by reciprocity. The second vanishes because \([-A]\) is the first coordinate of the rational torsion point at \(x=-A\): pairing with its global second coordinate and applying reciprocity proves that this class is in the radical. This argument uses no finiteness of any Tate–Shafarevich group. In particular the codimension of the liftable subspace in \(S_{E'}\) is even. For the nonsquare prepared case, obtaining precisely the two visible liftable classes is equivalent to this pairing having rank \(\dim S_{E'}-2\).

The script implements this pairing via the Hilbert symbols and checks that its radical equals the first projection from the independently obtained two-coordinate matrix. For the \(112/313\) example below it gives rank four on six isogeny classes. For instance, first coordinate \([-2]\) pairs nontrivially with \([-35]\), with the three nontrivial local symbols at infinity, 2 and 7. Thus \([-2]\) is isogeny-admissible but does not lift.

## Strict reduced examples

- \(c=16/1193,\ q=1\): \(z=112/1193,\ u=-8335/1193\). The isogeny dimensions are \((1,4)\), while the full matrix has 24 columns, rank 21, and kernel generated by \((8351,1),(-69338609,-8351),(1,69338609)\).
- \(c=16/313,\ q=15\): \(z=112/313,\ u=1409/313\). The isogeny dimensions are \((1,6)\), while the full matrix has 20 columns, rank 17, and kernel generated by \((2191,1),(-78009,-2191),(1,78009)\). The isogeny \(E'\)-side basis is \([-2],[3],[-35],[85],[-1565],[-26003]\), whereas its liftable subspace has basis \([2191],[-78009]\), exactly the visible rational torsion directions. Here even the free norm/trace score identity holds for \(W=(3+4\sqrt2)/5\), but this is not a value certified on the actual reference chart. It need not obey the stronger score congruence of that chart. Both are reduced scalar examples, not contact/compiler witnesses.

Run `node full_companion_selmer.mjs` for the first example, or `node full_companion_selmer.mjs 112/313 1409/313` for the second. The earlier baseline `112/241 249/241` also gives full dimension three. The script uses trial division and is intended for small exact fixtures. Its `--check-grid` sweep compares the two independent local calculations on 342 prepared reduced scalars and 3,412 finite-place rows, alongside 342 real rows; 57 additional scalars fall outside the preparation and are not counted in the comparison. It does not settle selection of a suitable actual \(H\) and contact scalar for every input, and no variable count changes.

References: [Poonen–Rains, *Random maximal isotropic subspaces and Selmer groups*](https://math.mit.edu/~poonen/papers/selmer.pdf); [Poonen–Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*](https://math.mit.edu/~poonen/papers/descent.pdf); [Skorobogatov–Swinnerton-Dyer, *2-descent on elliptic curves and rational points on certain Kummer surfaces*](https://doi.org/10.1016/j.aim.2005.06.005); [Fisher, *On binary quartics and the Cassels–Tate pairing*](https://link.springer.com/article/10.1007/s40993-022-00376-z); the 2-converse cited above.
