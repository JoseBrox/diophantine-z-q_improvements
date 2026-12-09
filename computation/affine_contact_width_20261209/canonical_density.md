# Density of selected canonical triples

Assume the signed eight-by-six construction, including its dimension-two Vojta hypothesis, and fix a sufficiently large admissible anchor. Let $K=\mathbf Q(\sqrt2)$, let $E/K$ and $R$ be its rank-one carrier and primitive step, and put $S=\operatorname{Res}_{K/\mathbf Q}E$. Write $G\in S(\mathbf Q)$ for the point corresponding to $R$. For each of infinitely many distinct nonzero input integers $m$, choose any one successful canonical witness

$$
A=[m]G,\qquad H=[h_m]G,\qquad U=[mh_m]G .
$$

**Theorem.** For every such selection, $|h_m|/|m|\to\infty$ as $|m|\to\infty$. Moreover each proper closed subvariety of $S_{\overline{\mathbf Q}}^3$ contains only finitely many of the selected triples $(A,H,U)$. In particular the selected triples are Zariski dense even when only one lift is retained per input.

The proof uses two properties of the signed contact construction. Write $\mathcal R$ for the sum of $\log p$ over the consumed good rational primes, without multiplicity. For some fixed constants $\alpha,c>0$ the signed anchor gives $\mathcal R\ge\alpha h(M)-O(1)$ and $m^2\le c(1+h(M))$. At each such prime the successful slot of the paired comparison puts $H$ and the conjugate of $H-R$ in the respective formal kernels. These are geometric statements that the corresponding reductions are the identity. [Signed anchor and contact bound](signed_anchor.md) · [Paired slope comparison](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/conditional_few_variables/six_test_sum_20261125/paired_slope_degree.md)

**The common reductions.** Over $K$ we identify $S_K=E\times E^\sigma$ and $G=(R,R^\sigma)$. Let $Z$ be the reduced finite $\mathbf Q$-subscheme whose geometric points are $(O,R^\sigma)$ and $(R,O)$. They are Galois conjugate. Enlarge the fixed bad set to ensure good reduction for the curves and the distinct centers, and that $R$ does not reduce to $O$. Removing these finitely many primes from a radical costs at most the constant sum of their logarithms.

At an inert good prime the two formal-kernel conditions would put both $H$ and $H-R$ in the same kernel, since conjugation preserves that kernel. This would give $R=O$ in reduction. Thus the remaining consumed primes split. At a split $p$, writing $K\otimes\mathbf Q_p=\mathbf Q_p\times\mathbf Q_p$, one slot puts the first component of $H$ at $O$ and the second component at $R^\sigma$ in reduction. The opposite slot reverses the roles. Consequently the $\mathbf Z_p$-section of $S$ attached to $H$ meets $Z$ in the special fiber.

Blow up $Z$ to obtain $\pi:Y\to S$ with reduced exceptional divisor $D$. None of the canonical $H$ equals either center in characteristic zero: one component equal to $O$ forces $h_m=0$, and both components then equal $O$, whereas $R\ne O$. Let $\widetilde H$ denote its unique lift. The ideal of $Z$ pulls back to $\mathcal O_Y(-D)$. A good rational prime counted above therefore contributes at least $\log p$ to the height of $D$ at $\widetilde H$. Equivalently, on passing to $K$, the two completions over a split $p$ each have local weight $1/2$ and record the two conjugate descriptions of the same contact. Together they contribute at least $\log p$. The local heights of an effective divisor on a projective variety are bounded below at the fixed remaining places and are nonnegative in a proper model at good places. Hence

$$
\mathcal R\le h_D(\widetilde H)+O(1).
$$

**The blowup estimate.** The canonical class of $S$ is trivial, so $K_Y=D$ as a divisor class. Fix a symmetric ample divisor $L$ on $S$, and take a fixed $k$ so that $k\pi^*L-D$ is ample on $Y$. Apply the assumed Vojta inequality on $Y$ with boundary zero. For each $\epsilon>0$, outside a proper closed subset,

$$
(1+\epsilon)h_D(\widetilde H)\le \epsilon k h_L(H)+O_\epsilon(1).
$$

The conjugate points $R,R^\sigma$, transported to the common geometric CM elliptic curve, are independent over its endomorphism ring modulo torsion. Hence $\mathbf ZG$ and each of its finite-index subgroups are Zariski dense in $S$. Mordell–Lang gives only finitely many multiples of $G$ on any proper closed subset of $S$: an infinite coset in this cyclic group contains a whole arithmetic progression, whose Zariski closure is $S$. The image under $\pi$ of the exceptional locus of Vojta's inequality is proper, since $Y$ is a surface and a proper closed subset has dimension at most one. Every fixed $\epsilon$ therefore removes only finitely many candidate indices. Since $h_L([h]G)=h^2\widehat h_L(G)+O(1)$ with $\widehat h_L(G)>0$, the preceding bound gives $\mathcal R=o(h^2)$ as $|h|\to\infty$, uniformly in the chosen contact data. The argument is the abelian-surface blowup form of the generalized gcd estimate. [Independence of the two elliptic points](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/trace_heights/weighted_trace_20261114_v27.tex) · [Silverman on generalized gcds and Vojta](https://arxiv.org/abs/math/0407415)

For bounded $h$, the values $h_D(\widetilde H)$ form a finite set and consequently $\mathcal R$ stays bounded. Meanwhile the contact estimate gives $\mathcal R\ge (\alpha/c)m^2-O(1)$. Thus $|h_m|\to\infty$, and combining the same estimates gives $m^2/h_m^2\to0$.

**The triples.** Apply Mordell–Lang to a proper closed subvariety of $S^3$ and the finitely generated subgroup $(\mathbf ZG)^3\simeq\mathbf Z^3$. Its intersection with this subgroup is a finite union of cosets of subgroups. Every subgroup in these cosets has rank at most two: a rank-three subgroup has finite index and every one of its translates is Zariski dense in $S^3$. Each remaining coset satisfies a nontrivial integer linear equation on the three indices. For the selected triples this reads

$$
a m+b h_m+c m h_m=d
$$

with fixed integers and $(a,b,c)\ne(0,0,0)$. If $c\ne0$, one has $h_m=(d-am)/(b+cm)$ outside at most one index, so $h_m$ stays bounded. If $c=0$ and $b\ne0$, the ratio $|h_m|/|m|$ stays bounded. If $b=c=0$, the equation allows at most one $m$. Each contradicts an infinite subsequence under the growth estimate. This proves the theorem. [Mordell–Lang statement, Theorem 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DC9C0D285D0586CE61BA18B5C7F15064/S0010437X07003260a.pdf)

In particular no fixed source variety of dimension below six can cover even one selected canonical triple per integer by a rational map into $S^3$. This is an obstruction for the three canonical point roles in this construction. It leaves open constructions that use the input, contact and pole coordinates jointly, or different point roles.
