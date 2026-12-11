# Difference-point descent for early sources in the unchanged paired receiver

## Source geometry

Let \(K\) be a number field, \(E/K\) a fixed elliptic curve, \(R\in E(K)\) nontorsion, and \(F\in K(X,E_U,E_V)\) a rational function. Put \(A=U-V\), so use \((X,A,U)\) as the product coordinates and regard \(F\) as rational in \(U\) over \(K(\mathbb P^1_X\times E_A)\). In the canonical paired family set
\[
 X=m,\qquad A=[m]R,\qquad U=[mj]R,\qquad V=[m(j-1)]R,
\]
with \(m,j\) integers. Conversely one may use any prescribed nonconstant fixed-degree reparameterization of \(X\) by \(m\), provided the resulting pairs \((X,[m]R)\) satisfy the same density argument below. Fixed torsion translations or inverse signs in the point chart are absorbed into the coordinate change.

**Unconditional descent criterion.** Suppose for infinitely many nonzero integers \(m\) there is an unbounded sequence of anchor indices \(j\) on which \(F\) is defined and \(h(F)=o_m(j^2)\). Then
\[
                        F\in K(X,E_A);
\]
it is independent of \(U\) after the change of coordinates, i.e. depends only on the numerical input and the difference point. The conclusion still holds if one has only \(\liminf h(F)/j^2=0\) on an unbounded admissible subsequence for each such \(m\).

To see this algebraically, write \(F=N/D\) in the function field of the product. After clearing coefficients in the first two factors, express \(N,D\) using one common finite list \(g_1,\ldots,g_s\) of \(K\)-linearly independent rational functions on \(E_U\):
\[
 N=\sum_i a_i(X,A)g_i(U),\qquad D=\sum_i b_i(X,A)g_i(U),
 \qquad a_i,b_i\in K(X,E_A).
\]
Such expressions exist by taking a fraction of finite sums of pure tensors on product affine coordinate rings and extending the combined list to its \(K\)-span basis; the \(g_i\) stay independent under field extension because \(E\) is geometrically integral. On a nonempty open in \((X,A)\) the coefficients specialize regularly and neither vector specializes to zero (unless \(F=0\) identically, trivial separately). The specialization to the \(U\)-fibre is constant precisely when the two vectors are proportional, equivalently when *all* two-by-two minors \(a_i b_\ell-a_\ell b_i\) vanish.

For a fixed \(m\) with \((m,[m]R)\) in this open, if the specialization \(F_m:E_U\to\mathbb P^1\) is nonconstant, its degree is positive. Standard heights for morphisms of projective curves give \(h(F_m(U))\ge c_m h_E(U)-C_m\): take a positive small rational multiple of the fixed ample divisor on \(E\) and subtract it from \(F_m^*(\infty)\), which remains ample, with height bounded below. Here \(h_E([mj]R)\gg_m j^2-O_m(1)\). A finite set of points where the raw fraction \(N/D\) fails to represent the extended morphism along the fibre cannot affect an unbounded sequence. Hence the required subquadratic bound forces all minors to vanish at that parameter pair.

Every infinite subsequence of the pairs \((m,[m]R)\) is Zariski dense in \(\mathbb P^1\times E\). Indeed a proper closed locus projects under the finite abscissa map to a proper closed locus in \(\mathbb P^1\times\mathbb P^1\). On the affine chart it therefore gives a fixed nonzero equation \(P(m,x([m]R))=0\). There are only finitely many \(m\) where all coefficients of \(P(m,\cdot)\) vanish or exhibit a pole. The usual root-height bound then gives \(h(x([m]R))\ll1+\log(1+|m|)\), contrary to \(h(x([m]R))=2m^2\widehat h(R)+O_E(1)\). This works over \(K\), and also if \(m\) is embedded by a nonconstant rational function of bounded degree with \(h(X)=O(\log|m|)\). The density removes the discarded parameter loci and forces every minor to vanish identically, proving descent.

**Finite menus.** Suppose finitely many \(F_i\) are permitted, with a choice depending both on \(m\) and on the anchor, and each actual chosen source obeys the required subquadratic bound. On every fixed admissible \(m\), one branch occurs on an unbounded subsequence. Some common branch then does so for infinitely many \(m\), and that branch must descend. More strongly, for all but finitely many \(m\), no branch that is generically non-descending can work on any unbounded sequence; the corresponding nonzero minor cannot vanish at infinitely many such base pairs. This does not claim all finite menu members descend.

## The Vojta-conditional application to opposite slots

In the actual quadratic-field setting, view \(H=[j]R\) as a rational point of the abelian surface \(S=\operatorname{Res}_{K/\mathbb Q}E\), where \(K/\mathbb Q\) is the retained real quadratic field. For a good rational split prime of the old opposite-slot receiver, a unit entered input and two required formalities mean that \(H\) reduces to one of the conjugate centres \((O,R^\sigma)\) and \((R,O)\) in the split picture. The alternative ordering exchanges centres. Good inert primes are impossible for two such opposite-slot tests away from the finite support of \(R\): in a single completion \(H\) and \(H-R\) cannot both be formal when \(R\) is not. These structural assumptions refer to the unchanged paired receiver, not to an arbitrary scheme using only one formal pair per prime.

Blow up the fixed reduced conjugation-stable two-point subscheme of \(S\). Its exceptional divisor \(E_{\rm exc}\) is the canonical class, since \(K_S=0\). At a good split prime the pullback ideal defining the centre has valuation equal to the *minimum* of the two positive reference formal depths, so the local exceptional height is exactly this depth times \(\log p\), up to a fixed integral-model finite set. This is stronger than merely counting the radical. Take an ample height on the blowup bounded above by a fixed multiple of \(1+h_S(H)\) off exceptional support, using a sufficiently positive pullback minus a positive exceptional combination and the lower bounds for effective divisor heights. Empty-boundary rational-point Vojta in dimension two therefore gives
\[
 \sum_{\text{eligible good }p}\min(d_{H,p},d_{H-R,p})\log p
     \le \epsilon\,h_S(H)+O_\epsilon(1)
\]
for every \(\epsilon>0\). Off the fixed good set, local effective-divisor heights have uniformly bounded negative part in the chosen model; the full global bound suffices. The projected proper exceptional set meets the cyclic ray \([j]R\) only finitely under the retained Zariski-density hypothesis, by Mordell–Lang: a finite union of proper cosets has finite intersection with this rank-one dense subgroup. Both centres are avoided exactly on the ray (otherwise one coordinate would force \(j=0\) or \(j=1\), and the other coordinate contradicts nontorsion). Finite exceptional indices can be absorbed as usual. Since \(h_S([j]R)\asymp j^2+1\), the ordinary eligible logarithmic prime mass is \(o(j^2)\) too; finite nonunit-input places cost only \(O_m(1)\) when \(m\) is fixed. This is a generalized gcd estimate of the type introduced by Silverman.

Thus if an early source proposes, along canonical passing packets, a bound
\[
 R_{\rm comp}\ge\delta_m h(F(X,U,V))-O_m(1),\qquad \delta_m>0
\]
for infinitely many fixed represented integers \(m\) with unbounded anchors, and \(R_{\rm comp}\) is the eligible prime radical or is bounded by the same min-depth sum, it must meet the descent criterion. This remains true if \(\delta_m\) varies with \(m\) (for each fixed \(m\) one sends \(|j|\to\infty\)). One cannot replace min-depth by the sum or maximum of the two depths without further hypotheses. The result is a **structural condition on the source** rather than a failure of all point-block compression: source depending on the difference point is still viable; two independent single-slot packets no longer force a codimension-two centre; bounded anchors, changed canonical families, and lower bounds genuinely sublinear in the chosen source height are outside scope. Neither the criterion nor the min-depth obstruction gives a new variable count.

## Odd squareclass support (conditional on degree-two curve Vojta)

Suppose an alternative tries not to use the full height of \(F\), but extracts a scalar representative \(B\) of its squareclass at canonical witnesses with \(h(B)=o_m(j^2)\), or merely assumes its logarithmic odd-prime support
\[
 \rho_2(F)=\sum_{\mathfrak p\text{ prime of }K:\ v_{\mathfrak p}(F)\text{ odd}}\log N\mathfrak p
\]
is subquadratic. The bound on \(h(B)\) implies the support bound, since \(F/B\) square preserves odd supports and \(\rho_2(B)\le 2[K:\mathbb Q]h(B)\). Assume ordinary Vojta with empty boundary, over fixed \(K\), for algebraic points of degree at most two on the fixed curves used for each \(m\).

At each fixed \(m\), if the specialization \(F_m\) has any odd coefficient in its geometric divisor, the smooth projective double cover \(C_m\to E_U\), \(\xi^2=F_m(U)\), is geometrically integral and ramified, so genus \(\ge2\). For any point over the \(K\)-point \(U\) where \(F_m\ne0,\infty\), its field is \(K(\sqrt{F_m(U)})\), of relative degree at most two. For a quadratic field \(L/K\), the absolute normalized discriminant is \(\log|D_L|/[L:\mathbb Q]=\log|D_K|/[K:\mathbb Q]+\log N_{K/\mathbb Q}\mathfrak D_{L/K}/(2[K:\mathbb Q])\). At a nondyadic prime, after removing a square, a unit gives an unramified or split extension, and odd valuation gives a tame quadratic extension of discriminant exponent one. Each fixed dyadic local field has only finitely many squareclasses, so its possible quadratic discriminant exponents are bounded. Hence \(d(L)\le \rho_2(F_m(U))/(2[K:\mathbb Q])+O_K(1)\). For a split specialization \(L=K\), its normalized discriminant is simply constant. Since \(K_{C_m}\) has positive degree, Vojta with ample divisor \(K_{C_m}\) and error \(1/2\) bounds \(h_{K_{C_m}}\) by twice the discriminant plus \(O_m(1)\), outside finitely many projected points. Degree comparison with the pullback of a positive divisor on \(E\) then yields
\[
                   h_E(U)\ll_m 1+\rho_2(F_m(U)).
\]
Uniform constants in \(m\) are not needed. This contradicts subquadratic support on every unbounded canonical sequence for a ramified \(F_m\).

If the geometric generic divisor on \(E_U/K(X,A)\) has an odd component, spread out over the parameter surface, pass to a finite base cover splitting the finitely many geometric generic points in the support, and restrict to the open where that cover is finite étale. Extend the horizontal generic divisor to its section closures; after shrinking, they are pairwise disjoint, the rational functions specialize without an identically zero numerator or denominator, and the equality of Cartier divisors is the sum of those sections with the original multiplicities: any additional vertical support projects to a proper closed subset that was removed. Thus each retained section is a smooth relative degree-one Cartier divisor and specialization preserves its coefficient. On this open the specializations remain ramified. Density of the infinitely many pairs \((m,[m]R)\) contradicts the preceding exclusion. Thus the geometric generic divisor of \(F\) is even. Half the divisor is rational over \(K(X,A)\) and gives a rational two-torsion class \(T\). No full rational two-torsion hypothesis is needed: the finite étale \(K(X,A)\)-scheme \(E[2]_{K(X,A)}\) is the base change of \(E[2]/K\), and \(K\) is algebraically closed in \(K(X,A)\) by geometric integrality of \(\mathbb P^1_X\times E_A\). Therefore the specific point \(T\) is \(K\)-rational, and
\[
       F=b(X,A)\, f_T(U)\,g(X,A,U)^2,\qquad
       f_O=1,\quad f_T=x(U)-x(T)\ (T\ne O).
\]
Indeed subtract \((T)-(O)\) from the half-divisor to obtain a rational principal divisor, using the rational origin, and \(\operatorname{div}(f_T)=2(T)-2(O)\). At every good odd prime outside coefficient and 2-torsion root-difference support, \(v(f_T(U))\) is even for \(K\)-rational points with \(f_T\) nonzero and finite: formal abscissa poles are even; at a finite point close to that root the complementary quadratic factor is a unit by good reduction (no splitting of its roots is needed), and the curve equation forces even valuation; elsewhere it is a unit. Thus on the open where these factors are finite and nonzero, the odd support of \(F\) outside fixed bad primes comes from \(b(X,A)\) and is independent of the anchor. The sign of an odd valuation need not be independent of \(U\); arbitrary square factors can change it. This excludes the squareclass-source escape only under subquadratic odd-mass requirements and the stated bounded-degree Vojta. It does not impose constancy of \(F\) itself or identify any useful globally solvable receiver.

References: [fixed-field secant height bound](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/cd99fa72b0ca4dbcb9d89114a7e16b380fa9d583/papers/elliptic_heights/secant_intercept_height_20261211/README.md); [actual paired receiver, sec. 3](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b2fc7bc14ee11b021c730bd59d11a18100664532/papers/conditional_few_variables/odd_even_receiver43_20261211/README.md#3-local-soundness-of-the-oddeven-paired-receiver); For the underlying blowup method, see Silverman, [Generalized Greatest Common Divisors, Divisibility Sequences, and Vojta's Conjecture for Blowups](https://arxiv.org/abs/math/0407415). For height comparison and canonical normalization see Silverman, [The Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-0-387-09494-6).
