# Dimension of the seven ordered Sun–Li point witnesses

The seven elliptic points in the cubic Pell version of the Sun–Li construction have a Zariski-dense set of canonical witnesses in the product of seven abelian surfaces, even when the input is retained as an extra coordinate. Thus no algebraic reparametrization by thirteen rational point coordinates and finitely many algebraic choices can preserve the whole ordered preparation. Including the slope, structural cover coordinate and two terminal parameters gives density in all nineteen ordinary coordinates that precede the final finite-algebra selector. The result restricts algebraic reparametrizations preserving these witnesses. It gives no lower bound for defining the integers.

## Statement

Put \(K=\mathbb Q(\sqrt2)\), \(a=3-\sqrt2\), \(E:y^2=x^3-a^2x\), and \(A=\operatorname{Res}_{K/\mathbb Q}E\). Let \(P\in A(\mathbb Q)=E(K)\) be any nontorsion point. Write \([v]P\) for its multiple by the integer \(v\). Let \(G\in\mathbb Z[X]\) be nonconstant with \(G(X)\ge2\) for all sufficiently large positive integers \(X\).

For every such \(X\) put \(n=G(X)\). Choose any infinite set of positive exponents \(j\), which can depend on \(X\). Define integers \(u,z,t\) by
\[
  u+z\sqrt{n^2-1}=(n+\sqrt{n^2-1})^j,\qquad t=nz+u-1.
\]
For each retained \((X,j)\) take any infinite set of integers \(h\), which may depend on all the previous choices. Form the tuples
\[
 (X,\ [n]P,\ [t]P,\ [z]P,\ [h]P,\ [nh]P,\ [th]P,\ [zh]P).                 \tag{1}
\]
Their Zariski closure over \(\mathbb C\) is \(\mathbb A^1\times A^7\), of dimension fifteen.

In the [cubic source on its pinned research branch](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md), \(G(X)=21952X^4+307950X^2+1080001\). The ordered preparation chooses cofinally many Pell exponents for each input and, after the auxiliary primes are chosen, cofinally many reference indices \(h\). Application to that preparation retains the source's cofinality inputs. The algebraic density theorem above does not require any prime-distribution or height hypothesis. Replacing \([z]P\) by the stored \([z/M]P\) on the cofinal subsequence where \(M\mid z\), or using affine preimages of the seven points under a fixed multiplication, preserves the dimension conclusion: the recovering morphisms are finite. The corresponding abscissa maps on the restriction of scalars are also generically finite.

## The cyclic carrier

The conjugate curve \(E^\sigma\) is the quadratic twist of \(E\) by \(7\), since \(\sigma(a)/a=7/a^2\). An isomorphism to \(E^\sigma\) over the real field \(L=K(\sqrt7)\) scales \((x,y)\) by \((d^2,d^3)\), with \(d=\sqrt7/a\). It changes by \([-1]\) under the nonidentity automorphism of \(L/K\). Every endomorphism of \(E\) over \(L\) is integral multiplication: the geometric endomorphism ring for \(j=1728\) is \(\mathbb Z[i]\), and complex conjugation takes \(i\) to \(-i\). Consequently a nonzero \(K\)-homomorphism \(E\to E^\sigma\) cannot exist. Composing with the inverse of the twist isomorphism would give a nonzero integral multiplication over \(L\) sent to its negative.

A proper positive-dimensional abelian subvariety of \(A\) defined over \(\mathbb Q\) would be an elliptic curve. Over \(K\) its projections to \(E\) and \(E^\sigma\) are conjugate, and hence both are nonzero isogenies. Composing one with the dual of the other contradicts the preceding paragraph. Thus \(A\) is simple over \(\mathbb Q\). The identity component of the Zariski closure of \(\mathbb ZP\) is defined over \(\mathbb Q\); it has positive dimension because \(P\) is nontorsion. In particular every nonzero integral multiple of \(P\) generates a Zariski-dense subgroup of \(A\).

## Fixed input

Fix \(X,n\). Apply the characteristic-zero Mordell–Lang theorem to the finitely generated group \(\Gamma=(\mathbb ZP)^5\) in \(A^5\). If a proper closed subset contained all the tuples with integer indices
\[
      (t,z,h,th,zh),
\]
they would lie in a finite union of cosets of subgroups of \(\mathbb Z^5\) of rank below five. A rank-five subgroup contains \(m\mathbb Z^5\) for some positive \(m\), whose image is Zariski dense in \(A^5\). Every lower-rank coset lies in a nontrivial affine hyperplane with integer coefficients.

Such finitely many hyperplanes cannot cover the displayed tuples. Write one equation as
\[
 c_0+c_1t+c_2z+h(c_3+c_4t+c_5z)=0.
\]
For fixed \(j\), infinitely many \(h\) are covered. At least one hyperplane must have both affine forms in \((t,z)\) equal to zero. Hence some hyperplane has both forms zero for infinitely many \(j\). As \(j\to\infty\) along them, \(z\to\infty\) and \(t/z\to n+\sqrt{n^2-1}\), an irrational number. An affine form with rational coefficients vanishing on these pairs must vanish identically. This contradicts nontriviality. We have proved density in \(A^5\) for these five labels.

It follows that the closure of (1) over this input contains the entire locus \(N=[n]P\), \(U_1=[n]H\), with the other four point slots unrestricted and \(H\) arbitrary. This conclusion refers to algebraic closure of witnesses and makes no assertion about which individual rational points satisfy the tests.

## Varying the graph of multiplication

In fixed projective embeddings of a complex abelian variety \(A\), no nonzero section of any one fixed external-product very ample line bundle on \(A\times A\) vanishes on the graph of \([n]\) for sufficiently large \(n\). Here is a uniform argument. For a fixed line bundle on \(A\), translates \(v+A[n]\) eventually impose injective evaluation on its space of sections, uniformly in \(v\). Otherwise normalize nonzero sections vanishing on such translates to norm one in the fixed finite-dimensional section space and take a convergent subsequence. On the compact complex torus the translates of the \(n\)-torsion are uniformly \(O(1/n)\)-dense for a flat metric. Uniform convergence in a Hermitian metric then makes the limiting section vanish everywhere, contradicting its norm. A section vanishing on the graph vanishes on \(([n]^{-1}y,y)\) for every \(y\); restricting to the first factor and applying injective evaluation proves the assertion. The same evaluation bound works with all other factors of a larger product fixed arbitrarily.

Now take a multihomogeneous equation vanishing on (1) in a product-projective embedding, homogenizing \(X\) in \(\mathbb P^1\). Fixed-input density allows all other free slots in the previous section to vary arbitrarily. The graph assertion, applied to the \((H,U_1)\) slots, implies that for every sufficiently large \(X\) this equation vanishes on the entire fiber over \((X,[G(X)]P)\), with all six other point slots unrestricted. The degrees of the equation are fixed throughout.

## The input and its index point

The pairs \((X,[G(X)]P)\) for positive integers \(X\) are Zariski dense in \(\mathbb A^1\times A\). To see this, take the closure \(T\) of \(\mathbb ZP\) in the real compact Lie group \(A(\mathbb R)\) and choose an integer \(m>0\) killing \(T/T^0\). Then \(mP\) generates a dense subgroup of the torus \(T^0\), since \(mT=T^0\). Its Zariski closure is \(A\) by the cyclic-carrier argument.

On the subsequence \(X=mk\), the points \([G(mk)]P\) are a translate of the sequence of multiples of \(mP\) indexed by \((G(mk)-G(0))/m\), a nonconstant integral polynomial in \(k\). Every nontrivial character of \(T^0\) sends \(mP\) to an irrational circle angle. Weyl's polynomial equidistribution theorem and the character criterion imply that the sequence is dense, including every tail, in the indicated translate of \(T^0\).

If an equation in \((X,N)\) vanished on these pairs, write it on the affine input chart as \(\sum_{i=0}^e X^i f_i(N)\) in sections of a fixed line bundle. Divide by \(X^e\) and take subsequences tending to infinity and to any point of the compact translate in the second coordinate. The lower terms tend uniformly to zero and \(f_e\) vanishes on the translate, whose Zariski closure is \(A\). Removing that coefficient and repeating makes the whole section zero. Applying this conclusion with each of the other six slots fixed proves the theorem.

## The free slope, cover and terminal witnesses

Under the source's full ordered completeness hypotheses, the canonical tuples are Zariski dense in the affine space of the nineteen displayed coordinates
\[
 (X,\ \text{fourteen abscissa coordinates},\ \eta,\ u_1,\ s,\ t_p)
\]
before adjoining the last rational-character selector. Here \(t_p\) denotes the second terminal parameter and is distinct from the Pell index \(t\).

First fix \(X,n,t,z\). The position-dependent prime supplier supplies infinitely many distinct slopes \(\eta\). Indeed, Sun–Li Proposition 4.4, equation (4.10), gives \(u/w^2\to+\infty\); in (7.1) the slope is this ratio divided by a fixed positive \(D\Lambda^2\). The nine-position refinement applies the same proposition with the reduced fixed list. For each such slope the CRT progression gives infinitely many \(h\). The graph \(H\mapsto (H,[n]H,[t]H,[z]H)\) is a closed immersion, and any infinite subset of the cyclic group in \(A\) is Zariski dense by Mordell–Lang and simplicity. Thus over the fixed triple the closure contains the same graph for every one of the infinitely many slopes, hence for every complex slope. Fixing the slope arbitrarily and repeating the preceding density proof gives the entire product \(\mathbb A^1\times A^7\times\mathbb A^1\). The substitution from stored preimages and abscissas has finite fibers as above.

Second, after the reference points are fixed, the arithmetic realization on the genus-one covering yields infinitely many points satisfying the finite-place and real open conditions. An infinite progression of a nontorsion point returns infinitely often to any of its nonempty open neighborhoods in the compact local product. The coordinate \(u_1\) takes infinitely many values, since the covering equations determine all remaining coordinates up to finitely many choices over \(u_1\). These are actual prepared inputs for the terminal predicate.

Finally, for each such terminal input \(0<b<1\) let \(j_0=\operatorname{sqf}(b)\) and \(k_0=\operatorname{sqf}(1-b)\). Bhargava–Burungale, Lemma 2.2, proves that the conditions of their Theorem 2.3 hold. The latter supplies \(D>0\) such that both congruent-number curves \(E_D\) and \(E_{Dk_0}\) have rank one and a point with abscissa in \(b\mathbb Q^{\times2}\). Its statement includes \(k_0=1\). On either curve add arbitrary doubles of a nontorsion point to the representative. The abscissa squareclass is invariant by two-descent; deleting finitely many points ensures the ordinate is nonzero and all formulas are defined. For every resulting point \((x,y)\) on \(E_d\), choose \(r\) with \(x=br^2\). The parameter \(s_d=y/(r(x-d))\) satisfies
\[
 s_d^2=b\frac{x+d}{x-d},\qquad s_d^4-b^2\in bd\,\mathbb Q^{\times2},
\]
as in the proof of Lemma 2.2. Distinct abscissas give distinct values of \(s_d^2\), so each of the two parameter sets is infinite. All pairs from their Cartesian product satisfy the terminal squareclass relation and hence admit the finite ordinate. Their Zariski closure is the entire affine terminal plane. This works even when the two curves coincide, since the choices of points are independent.

For each prepared trunk consisting of the input, point data and slope, the closure therefore contains the terminal plane over infinitely many \(u_1\), hence the entire affine three-space in those slots. The preceding trunk density proves the nineteen-coordinate conclusion. In particular a sum of polynomial constraints obtained merely by deleting the selector and preserving these canonical parameters cannot cut out the required rational solutions: every such polynomial would vanish identically.

## Consequence for the variable budget

A finite menu of charts with \(X\) and at most thirteen ordinary rational parameters, finite algebraic choices over those parameters, and rational formulas for all seven points has image of dimension at most fourteen. Guards and closures of the images do not increase that dimension. It therefore cannot cover (1). Here “finite choices” requires zero-dimensional fibers on the permitted charts, including any exceptional strata admitted by the guards.

The argument allows the chart coefficients to depend algebraically on \(X\). It does not require the chart to be a group word. It leaves open restricting the Pell and reference choices jointly, using other already free coordinates to recover part of the point data, or replacing the formal comparison entirely. In particular it supplies neither a lower bound for a sixteen-variable integer definition nor an obstruction to one canonical tuple per input. The cofinal preparation hypotheses are essential.

## References

- Sun and Li, [*ℤ is Diophantine over ℚ with 19 unknowns*, §§2, 12–13](https://hexagonmath.org/pdf/2612.00115v1).
- Bhargava and Burungale, [*A Diophantine definition of ℤ in ℚ*, v2, Lemma 2.2 and Theorem 2.3](https://arxiv.org/html/2611.16130v2).
- Faltings, *The general case of S. Lang's conjecture*, in *Barsotti Symposium in Algebraic Geometry*, Perspectives in Mathematics 15 (1994), 175–182. The finitely generated coset statement used here is also [Theorem 1.1 of Ghioca and Tucker](https://doi.org/10.1112/S0010437X07003260).
- Weyl, *Über die Gleichverteilung von Zahlen mod. Eins*, Math. Ann. 77 (1916), 313–352. For the torus character formulation see [Tao, Equidistribution of polynomial sequences in tori](https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/).
