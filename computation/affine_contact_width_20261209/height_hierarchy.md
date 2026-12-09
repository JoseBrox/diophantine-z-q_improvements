# Density with the free input and with a cofinally selected contact

Use the hypotheses and notation of [the selected-triples theorem](canonical_density.md). This extension uses Vojta's conjecture with boundary zero on smooth projective varieties over number fields. Dimensions at most six suffice for the first assertion below and dimensions at most seven for the second. There is no effectivity assertion here.

1. For **every** selection of one successful canonical lift for each of infinitely many distinct input integers, every proper closed subvariety of $\mathbf P^1\times S^3$ over $\overline{\mathbf Q}$ contains only finitely many of the tuples $(m,A,H,U)$.
2. The retained prime supplier allows the contact $z_m$ to be selected with $h(z_m)/m^2\to\infty$. For **any such selection**, the same conclusion holds for the full tuples $(m,A,z_m,H,U)$ in $\mathbf P^1\times S\times\mathbf P^1\times S^2$.

Here $A=[m]G$, $H=[h_m]G$, $U=[mh_m]G$. The conclusions concern these specific canonical lifts and their geometric coordinates.

## A height comparison for a moving curve

Call a sequence in a projective variety over a number field generic if each proper closed subvariety over $\overline{\mathbf Q}$ contains only finitely many of its terms. Let $B$ be a smooth projective geometrically integral variety with an ample height $h_B\ge 1$, and let $b_i$ be a generic sequence of points in one fixed number field. Let $S$ be an abelian surface and let $\mathbf ZG$ be Zariski dense in $S$. Fix a sequence of integers $n_i$ such that $h_B(b_i)=o(n_i^2)$ and $|n_i|\to\infty$. Then, under the boundary-zero Vojta conjecture in dimensions at most $\dim B+1$, the sequence $(b_i,[n_i]G)$ is generic in $B\times S$.

Suppose a proper closed subvariety contains infinitely many terms. Among the closed subvarieties containing infinitely many of them choose one, $W$, of minimal dimension, and pass to an irreducible component and an infinite subsequence in it. The subsequence is generic in $W$ and $W\to B$ is dominant. All varieties, morphisms and line bundles needed below descend to some fixed number field after a finite extension, and the original points remain in that field. Resolve $W$ over such a field to a smooth projective $V$. Over a dense open in $W$ the resolution is an isomorphism, so all but finitely many of the subsequence lift to rational points of this fixed field. Their lifts avoid every proper closed subset of $V$ apart from finitely many terms: since the resolution is proper birational, the image of any such subset has dimension below $\dim W$. Write $\pi:V\to B$ for projection and $L$ for a fixed ample divisor on $V$. Since $W$ is proper in $B\times S$, its generic fiber has dimension zero or one.

We use the following elementary height fact. For a projective generically finite dominant map $V_0\to B$ of integral varieties, and an ample divisor $L_0$ on $V_0$, the bound $h_{L_0}\le C h_B+O(1)$ holds over a dense open in $V_0$. Indeed the inverse line bundle of $L_0$ has a nonzero section on the zero-dimensional integral generic fiber. By coherent direct image and twisting by a sufficiently large multiple of an ample divisor on $B$, it follows that $C\pi^*L_B-L_0$ has a nonzero global section. The height of its effective divisor is bounded below away from its support. The same extension argument applies to any line bundle with a nonzero section on the generic fiber. One may use an ample multiple of $L_B$ that is very ample throughout.

If $\pi$ is generically finite, this estimate bounds $h_L$ by $O(h_B)$ along the subsequence. By functoriality and ampleness, $h_L$ dominates a fixed positive multiple of an ample height of the $S$-coordinate, up to $O(1)$. The latter equals a positive constant times $n_i^2+O(1)$ for a symmetric polarization, a contradiction.

For generic relative dimension one, the smooth projective generic fiber of $\pi$ may become disconnected over the algebraic closure of the function field of $B$. Its geometric components are disjoint smooth curves. They are conjugate by generic integrality, so they have the same genus. Each maps nonconstantly into $S$: the generic fiber before resolution sits in $S$ and the resolution is birational on a dense open. A rational curve cannot map nonconstantly to an abelian variety. Thus their common genus is either one or at least two.

If it is at least two, the restriction of $K_V$ to the smooth geometric generic fiber is its canonical bundle, up to the one-dimensional factor from the base. It has positive degree on every component. Taking $a$ sufficiently large, $aK_V-L$ has a nonzero section on the geometric generic fiber by Riemann–Roch. Flat base change to the algebraic closure of the function field preserves the dimension of sections, so it has a section over the generic field as well. The preceding extension argument gives an effective divisor in $aK_V+b\pi^*L_B-L$ for a fixed $b$. Off its support,

$$
h_L\le a h_{K_V}+b h_B+O(1).
$$

Apply Vojta on $V$ with empty boundary and $\epsilon<1/(2a)$. Outside a proper closed subset $h_{K_V}\le\epsilon h_L+O(1)$. Only finitely many terms of our subsequence lie in either exceptional set. Hence $h_L=O(h_B)$, giving the same contradiction as in relative dimension zero. [Vojta, §24](https://math.berkeley.edu/~vojta/cime/cime.pdf)

If the common genus is one, the image of each geometric generic component is a translate of an elliptic subgroup $T\subset S$: translate by the image of an origin on that component and apply the rigidity lemma. An abelian subvariety of a constant abelian variety over an algebraically closed field extension descends to the algebraically closed constant field. One proof uses the projector onto the abelian subvariety in $\operatorname{End}^0(S)$ from Poincaré reducibility and the invariance of homomorphisms of abelian varieties under algebraically closed field extension. Enlarge the number field of definition to define $T$ and the quotient map $\phi:S\to S/T$. Since $T$ is defined over $\overline{\mathbf Q}$, it is fixed under the geometric generic Galois group fixing those constants. All conjugate components therefore have the same subgroup $T$, even when their translates differ. The image of $W$ in $B\times(S/T)$ is consequently generically finite over $B$. The height fact gives $h(\phi([n_i]G))=O(h_B(b_i))$ on a dense open of that image. Its exceptional set pulls back to a proper closed subset of $W$. By the density of $\mathbf ZG$, the point $\phi(G)$ is nontorsion, so the left side for a symmetric polarization is a positive constant times $n_i^2+O(1)$. This is the final contradiction. [Milne, §15, including descent of abelian subvarieties](https://www.jmilne.org/math/CourseNotes/AV110.pdf)

The analogous step appending a $\mathbf P^1$-coordinate $z_i$ when $h_B(b_i)=o(h(z_i))$ only uses the generically finite height fact. A proper subvariety of $B\times\mathbf P^1$ dominating $B$ is generically finite over it.

## Application to the signed construction

The input sequence of distinct integers is generic on $\mathbf P^1$. Its logarithmic height is $\log\max(1,|m|)$. In the product use the sum of the ample heights on the factors; the three abelian heights are positive fixed multiples of $m^2$, $h_m^2$, and $m^2 h_m^2$, up to $O(1)$. The selected-triples theorem gives $m^2=o(h_m^2)$. Successive applications of the abelian-surface step, first to $A$, then to $H$, then to $U$, prove assertion 1.

For the second assertion put $x=a-z$, $y=a+z$, and $d_t=\log\operatorname{rad}\operatorname{den}(t)$. Keeping the two positive terms in the eight-by-six contact estimate gives

$$
\mathcal R\ge \frac{93}{500}h(x)+\frac{48}{125}h(y)
       +\frac85\bigl(h(M)-d_M\bigr)-O(1).
$$

Indeed the source's coefficients on $h(x),h(y)$ before the denominator bound are $893/500,248/125$. Bound the two radical penalties by $\tfrac85(d_x+d_y)$ and use $d_x+d_y\le d_M+h(x)+h(y)-h(M)+O(1)$. The last displayed parenthesis is nonnegative, and $h(z)\le h(x)+h(y)+O(1)$ because $2z=y-x$. The blowup estimate in the selected-triples theorem now gives $h(z)=o(h_m^2)$. Independently, for each fixed $m$ the prime supplier in the completeness proof allows $z$ arbitrarily large before the reference index is chosen, so one can for example require $h(z)\ge |m|^3$. For any choice with $m^2=o(h(z))$, insert the projective-line step immediately after $A$ and then append $H,U$. The strict height inequalities prove assertion 2. [Eight-by-six estimate and supplier](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md)

These are geometric obstructions to parametrizing the indicated canonical projections by a source of smaller dimension. They give no general lower bound for the number of variables defining the integers in the rationals. A different construction could use a sparse noncofinal contact, share the pole coordinates in a different way, or use different witnesses altogether.
