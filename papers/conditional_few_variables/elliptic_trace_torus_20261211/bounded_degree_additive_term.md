# Rational power pencils with a bounded-degree additive term

Let \(K\) have characteristic zero and \(n\ge4\). Suppose
\[
 \mu(G)=F^n+B,\qquad F,G,B\in K(Y),\quad \mu\in K(z),
\]
with \(d=\deg G>1\), \(M=\deg\mu>0\), and \(m=\deg B>0\). Then at least one of the following holds:
\[
 \begin{split}
 &B\in K(G);\\
 &Md\le3m;\\
 &\left(\frac{(n-3)M}{n}-2\right)d\le
                       \left(3-\frac1n\right)m-6.
 \end{split}                                                    \tag{1}
\]
In particular, for a degree-two \(B\), if \(n\ge5,\ M\ge n\), or if \(n=4,\ M\ge8\), then every nonlinear \(G\) has degree two and generates the same function field as \(B\). For \(B(Y)=Y^2\), the nonlinear sections in this range have exactly the following forms with \(L\) Möbius and \(A\) rational:
\[
 \begin{array}{ll}
 G=L(Y^2),\ F=A(Y^2), &\mu(L(z))=A(z)^n+z,\\
 G=L(Y^2),\ F=Y A(Y^2), &\mu(L(z))=z^{n/2}A(z)^n+z
                   \quad\text{(only if \(n\) is even).}
 \end{array}
\]
This complements the [classification for a linear additive term](rational_pencil_sections.md). It is an obstruction on rational identities, not a claim about a Diophantine variable count.

## Proof of the bound

If \(B\notin K(G)\), after extending constants to an algebraic closure there is a component of the off-diagonal fiber product \(G(Y_1)=G(Y_2)\) on which \(B(Y_1)\ne B(Y_2)\). Indeed, equality on every component is equality on every pair in the generic separable fiber, which means \(B\) descends to the base function field. This descent also holds over \(K\) if it holds after extension of constants, by scalar extension of a basis for \(K(Y)/K(G)\) containing \(1\).

Write \(C\) for the smooth normalization of the chosen component. Both projections have degree \(h\) since their compositions with \(G\) agree, and \(1\le h\le d-1\) since the diagonal accounts for one sheet of either projection. The image has bidegree \((h,h)\); adjunction on \(\mathbb P^1\times\mathbb P^1\) gives arithmetic genus \((h-1)^2\), bounding the genus of \(C\) above. Write \(F_i=F(Y_i), B_i=B(Y_i), D=\deg F\), and \(H=F_2/F_1\) on \(C\). Here \(F\) is nonconstant, since otherwise \(B\) belongs to \(K(G)\). We have
\[
 (H^n-1)F_1^n=B_1-B_2,\qquad
 \deg(B_1-B_2)_\infty\le2hm,\qquad Md\le nD+m .
\]
If \(H\) is constant, its \(n\)-th power is not one because \(B_1\ne B_2\). The identity then gives \(nhD\le2hm\), hence \(Md\le3m\).

Suppose \(H\) is nonconstant. Let \(e_i(P)\) be the pole depths of \(F_i\) and \(b(P)\) the pole depth of \(B_1-B_2\), where a nonpole has depth zero. At an unequal pair of pole depths, \(b(P)=n\max(e_1(P),e_2(P))\). Since each \(F_i\) has polar degree \(hD\), their total positive excesses \(\sum(e_2-e_1)_+\) and \(\sum(e_1-e_2)_+\) agree. Their sum is bounded by \(2hm/n\), so either is at most \(hm/n\). Poles of \(H\) arise from zeros of \(F_1\) or such excesses (possibly both at a place), which gives
\[
 \deg H\le hD+hm/n.
\]
At a place of equal positive pole depth \(e\), \(H\) is a unit. If \(ne>b(P)\), it specializes to an \(n\)-th root of unity with ramification contribution at least \(ne-b(P)-1\); if \(ne\le b(P)\), that same number is nonpositive and can still be used as a lower bound. Thus these places contribute at least \((n-1)e-b(P)\) apiece. The sum of the missing \((n-1)e_1(P)\) at unequal places is bounded by the \(b(P)\) budget there. This yields a total lower bound \((n-1)hD-2hm\) for ramification of \(H\). The [Riemann–Hurwitz formula](https://stacks.math.columbia.edu/tag/0C1B) and \(g(C)\le(h-1)^2\) now give
\[
 (n-3)D\le (2+2/n)m+2h-4\le(2+2/n)m+2d-6 .
\]
Using \(nD\ge Md-m\) proves (1).

## Quadratic consequence

When \(m=2\) the last right-hand side in (1) is \(-2/n\). In the stated range the coefficient of \(d\) on its left is nonnegative, and \(Md>6\) also holds. Therefore \(B\in K(G)\). Multiplicativity of map degrees gives \(d=2\) and \(G=L(B)\) for a Möbius \(L\) over \(K\). The quadratic field extension \(K(Y)/K(B)\) has involution \(\sigma\), and \(F^n\) is invariant under it. If \(F\ne0\), the quotient \(\sigma(F)/F\) is a root of unity in \(K(Y)\), hence constant in \(K\). Since \(\sigma^2=1\) it is \(1\) or \(-1\); the latter requires \(n\) even. Given any nonzero anti-invariant \(V\), the invariant case has \(F=A(B)\), and the anti-invariant case has \(F=V A(B)\). Taking \(V=Y\) for \(B=Y^2\) gives the displayed classification, including the converse by substitution.

More generally, over algebraically closed constants, whenever descent in (1) holds for \(B=Y^m\), one has \(d\mid m\), \(G=L(Y^d)\), and \(F=Y^j A(Y^d)\), with \(0\le j<d\) and \(d\mid nj\) (the zero function is covered by \(A=0\)). Indeed the intermediate fields of the cyclic extension \(K(Y)/K(Y^m)\) are exactly \(K(Y^d)\) for \(d\mid m\), and a generator \(Y\mapsto\zeta_dY\) acts on \(F\) by a constant \(n\)-th root of unity. The character spaces of this action are \(Y^jK(Y^d)\).
