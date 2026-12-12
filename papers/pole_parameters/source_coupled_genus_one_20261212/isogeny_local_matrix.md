# Complete local isogeny descent for the prepared terminal

The two isogeny Selmer groups of the [one-parameter terminal](README.md) can be computed by a finite squareclass matrix. The following table is exact at every place, including the collision primes \(z\equiv\pm1\). Its calculation is unconditional. A rational-point criterion after the calculation uses a separately identified 2-converse; selecting source tuples that satisfy that criterion remains open.

## 1. The squareclass table

Let \(u,z\in\mathbf Q^\times\), \(z\ne\pm1\), and set
\[
 e=z/u^2,\quad D=1-e,\quad b=4z/(1-z),\quad g=4z+b^2
       =z\left(2(1+z)/(1-z)\right)^2.
\]
Assume \(0<e<1\), the class of \(e\) over \(\mathbf Q_2\) is \([-1]\), \(v_2(e)\ge3\), \(v_2(z)\ge4\), and no odd prime has negative odd \(e\)-valuation. These assumptions hold on the prepared source, choosing the dyadic depth as large as needed. The isogenous models, written using \(z\) rather than \(e\) by square changes of the \(x\)-coordinate, are
\[
 E:\ y^2=x[(x-Dz)^2-Db^2x],\qquad
 E':\ y^2=x(x+Db^2)(x+Dg).
\]
Write \(\phi:E\to E'\), \(\psi:E'\to E\) for the two dual isogenies. For \(F=\mathbf Q_v\), \(\alpha_E(F)\) denotes the image of \(E(F)\) by the usual \(x\)-squareclass map, whose kernel is \(\psi E'(F)\); \(\alpha_{E'}(F)\) has kernel \(\phi E(F)\). The class at infinity is trivial and at \((0,0)\) it is the class of the coefficient of \(x\). The desired terminal class in \(\alpha_E\) is \([D]\).

At an odd prime write \(V=\mathbf Q_p^\times/\mathbf Q_p^{\times2}\), \(U\) for the subgroup with even valuation, and use \(1\) for the trivial subgroup. All classes in the table are local. Test rows in the displayed order.

| Condition at \(p\) | \(\alpha_E(\mathbf Q_p)\) | \(\alpha_{E'}(\mathbf Q_p)\) |
|---|---|---|
| \(v(D)\) odd | \(\langle[D]\rangle\) | \(\langle[-D]\rangle\) |
| \(v(z)\) odd, \(-1\) square | \(\langle[z]\rangle\) | \(\langle[z]\rangle\) |
| \(v(z)\) odd, \(-1\) nonsquare | \(1\) | \(V\) |
| \(v(z)\ne0\) even, \([Dz]\ne1\) | \(\langle[Dz]\rangle\) | \(U\) |
| \(v(z)\ne0\) even, \([Dz]=1\) | \(1\) | \(V\) |
| \(z\equiv-1\bmod p,\ [D]\ne1\) | \(\langle[D]\rangle\) | \(U\) |
| \(z\equiv-1\bmod p,\ [D]=1\) | \(1\) | \(V\) |
| \(z\equiv1\bmod p,\ [-D]\ne1\) | \(U\) | \(\langle[-D]\rangle\) |
| \(z\equiv1\bmod p,\ [-D]=1\) | \(V\) | \(1\) |
| \(z\) a unit, \(z\not\equiv\pm1\bmod p\) | \(U\) | \(U\) |

At \(2\) the two images are respectively trivial and all of \(\mathbf Q_2^\times/\mathbf Q_2^{\times2}\). At the real place they are respectively trivial and both signs.

## 2. Proof of the local images

The exact sequence of rational points for the two isogenies gives
\[
 |\alpha_E(F)|\,|\alpha_{E'}(F)|=
 |E(F)/2E(F)|\,\frac{|E'[\psi](F)|}{|\phi(E[2](F))|}.
\]
Both isogeny kernels have order two over \(F\), and the last denominator is \(|E[2](F)|/2\). For \(F=\mathbf Q_p\), a sufficiently deep formal subgroup is isomorphic to an open additive subgroup of \(\mathbf Z_p\); multiplication by two has index one for odd \(p\), and two for \(p=2\). Taking the kernel and cokernel on the finite quotient then gives \(|E(F)/2E(F)|/|E[2](F)|=1\) or \(2\) respectively. The product of local image sizes is thus four at an odd prime and eight at \(2\).

**Odd complement depth.** If \(v_p(D)\) is odd, it is positive: a negative \(D\)-valuation would equal the negative valuation of \(e\), forced even by hypothesis. Thus \(e\) and \(z=e u^2\) are \(p\)-adic squares. The two nonzero 2-torsion abscissae of \(E\) are \(D(\sqrt g\pm b)^2/4\), and the nonzero ones of \(E'\) include \(-Db^2\). These give nontrivial classes \([D]\) and \([-D]\) of odd valuation. The product formula makes both images exact. No condition on the depth of \(1\pm z\) is needed here.

**Odd source depth.** If \(v_p(z)\) is odd, \(v_p(e)\) is positive odd and \(D\) is square. In the equivalent \(e\)-model write \(\beta=b^2/u^2\). Then \(v(\beta)>v(e)\), as \(\beta/e=16z/(1-z)^2\) has depth \(|v(z)|>0\). For \(v(x)\ne v(e)\), the bracket \((x-De)^2-D\beta x\) is a square because the correction has strictly higher valuation. At \(v(x)=v(e)\) the bracket terms have distinct parity: the first has even valuation and the second odd. The \(x\)-class must be \([e]\) if it is not trivial, since the second term can dominate only when \(x/(De)\equiv1\bmod p\). In this case the right side \(x[(x-De)^2-D\beta x]\) has squareclass \([-1]\). Thus \([e]=[z]\) occurs precisely when \(-1\) is square, with \(x=De\) realizing it. The companion visibly contains \([-D]\) and \([-Dz]\); combine with the product formula.

For the other odd rows, replace \(D\) by a unit representative of its squareclass, by scaling \(x\) by a square and \(y\) by the corresponding cube.

**Nonunit even source depth.** Scale \(x\) again by \(p^{v(z)}\), a square, and \(y\) correspondingly. This replaces \(z\) by a unit \(z_0\) and \(b\) by \(b_0=b/p^{v(z)/2}\) of positive depth. In \(E\), any nonsquare \(x\)-class must lie in the reduction class \(x=Dz_0\bmod p\), where its class is \(s=[Dz]\). To realize that class when nonsquare, put \(x=Dz_0t^2\) and \(t^2-1=b_0wt\). For any integral \(w\) the latter is solvable for \(t\) by Hensel at \(t=\pm1\). The right side in \(E\), modulo a nonzero square, is \(D(z_0w^2-1)\). A nonzero square value exists: its residue quadratic character sum is \(-\chi(Dz_0)=1\) in the nonsquare case. For \(E'\), the roots other than zero have valuations \(0\) and \(2v(b_0)>0\); the negative of the unit root has class \(s\). In a model \(x(x-r)(x-r')\) with \(r\) a unit and \(v(r')\) positive even, odd \(v(x)\) is impossible outside \(0<v(x)<v(r')\), and in that interval the right side has class \([-r]\). Thus if \(s\) is nonsquare the companion admits only unit classes, and the product formula gives exactly \(U\). If \(s\) is square the product formula gives the full companion.

**Collision at \(-1\).** Put \(\eta=2(1+z)/(1-z)\); then \(g=z\eta^2\) has positive even depth. Write the \(E\)-bracket as \((x+Dz)^2-Dgx\). A nonsquare class can now occur only near the residue of \(-Dz\), of class \([D]\) since \(-z\) is square. Put \(x=-Dzt^2\) and \(t^2-1=\eta wt\). The remaining squareclass is \([-Dz(w^2+1)]\). The same character sum realizes the nonsquare node class. The companion has one unit root and one root of positive even depth, and the negative of the unit root has class \([D]\); apply the preceding odd-depth argument and the product formula. The character sums in both cases follow by counting the factorizations of a nonzero constant as \((w-v)(w+v)\); this also covers \(p=3\).

**Collision at \(+1\).** Scale the companion by the square \(b^2\). Its roots other than zero are \(-D\) and \(-D(1+4z/b^2)\), both unit with the same residue. A nonsquare \(x\)-class can occur only near that residue, and \([-D]\) is attained at the torsion point. In the correspondingly scaled \(E\)-equation put \(w=z/b^2\) of positive even depth. The right side is \(x(x^2-D(1+2w)x+D^2w^2)\). Odd \(v(x)\) can give a square only when \(0<v(x)<2v(w)\) and \(-D\) is square, because in that interval the middle term dominates and the resulting class is \([-D]\). If \([-D]\ne1\), the product formula therefore gives exactly \(U\) on \(E\); otherwise it gives \(V\).

**Remaining odd primes.** The coefficients of \(x\) are units on both models and all coefficients are integral. For odd \(v(x)\), either the leading cube term or the constant-in-the-bracket term forces odd valuation of the right side. Both images are contained in \(U\), hence both equal \(U\) by the product formula.

**Dyadic and real places.** At \(2\), \(D\) is square and the \(e\)-model scales to \(D=1\), \(e_0\) a unit of class \([-1]\), and a square coefficient \(b_0^2\) with \(v_2(b_0)=2+v_2(z)/2\ge4\). If \(v_2(x)\ne0\) or \(v_2(x-e_0)\le v_2(b_0)-2\), the bracket differs from \((x-e_0)^2\) by a relative correction in \(8\mathbf Z_2\), so its class is square. Otherwise \(x\equiv e_0\equiv7\bmod8\). The homogeneous descent equation for class \(e_0\) would give
\[
 N^2+b_0^2U^2V^2=e_0(U^2-V^2)^2.
\]
A nonzero right side is impossible since \([-1]\) is not a norm from \(\mathbf Q_2(i)\): after removing common powers of two, a sum of two squares of valuation zero has unit \(1\bmod4\). Zero on the right forces \(N=UV=0\) and \(U^2=V^2\), not a projective point. Thus the \(E\)-image is trivial, and the companion image is full. At the real place, \(D,z>0\) imply that negative \(x\) makes the right side of \(E\) strictly negative; the companion contains the negative torsion class \([-D]\).

## 3. Global criterion and exact computation

The isogeny Selmer spaces \(S_E,S_{E'}\) consist of rational squareclasses satisfying their respective column at every place. Possible odd valuation is confined to the factors of \(2zD(1-z)(1+z)\), taking the union of numerator and denominator prime supports of the separate factors. Thus testing the table is a finite binary linear algebra calculation after factoring these integers. The desired class \([D]\) is locally present; the companion classes \([-D]\) and \([-Dz]\) are visible globally. When \(z\) is nonsquare and \(0<e<1\), they are independent by sign and their nonsquare product.

Suppose \(z\) and \(D\) are both nonsquare and \(\dim S_E=1,\ \dim S_{E'}=2\). If \([D]\) were not realized by a rational point of \(E\), its rational image would be trivial, whereas the companion rational image would have size four. The isogeny exact sequence would give rank zero, \(\Sha(E)[\phi]=0\), and \(|\Sha(E')[\psi]|=2\). In particular \(\Sha(E')[2]=\Sha(E')[\psi]\). This is incompatible with a finite 2-primary \(\Sha(E')\): the alternating nondegenerate Cassels–Tate pairing on a finite 2-primary group forces its subgroup killed by two to have even dimension. Thus finite 2-primary \(\Sha(E')\) suffices for the terminal. Alternatively, the same rank-zero case would give full \(2^\infty\)-Selmer corank at most one (its divisible \(\Sha[2^\infty]\) part has corank at most \(\dim\Sha(E')[2]\)). The [pointwise 2-converse for rational two-torsion, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/paper.pdf) then gives the needed finiteness. This last implication uses the cited October 7 preprint as an input; it is not a new proof of the 2-converse. For \(D\) already square, the terminal has a rational point at \(T=0\).

Run `node isogeny_local_matrix.mjs` for the exact reduced scalar example \(c=16/241,\ q=11,\ u=cq^2-7=249/241,\ z=7c\). The basis outputs are \([35009]\) and \([1687],[-35009]\), so the sufficient dimensions do occur on the reduced scalar family. This is not a sample from the full simultaneous contact and reference-point supplier. The separate `--check-rows` run checks 345 odd-prime profiles and 123,731 local point tests by evaluating the Weierstrass equations and testing squares in the relevant completions. It also recovers every allowed class in each of the 690 sampled images. All arithmetic is exact; the finite test is supplementary to the general proof. Trial division in the matrix script is intended for small inputs, not for huge source values.

The remaining selection problem is to obtain a rational point for an actual prepared reference for each integer input. The table shows exactly where new labels and constraints can arise: at moving complement and collision primes, not just at the original selected contact primes. It does not show that the prime supplier can force the two Selmer dimensions, and establishes no variable-count change.

References: [Silverman, *The Arithmetic of Elliptic Curves*, X.4, descent via two-isogeny](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=350); [Fisher, *On binary quartics and the Cassels–Tate pairing*](https://link.springer.com/article/10.1007/s40993-022-00376-z); the 2-converse preprint pinned above.
