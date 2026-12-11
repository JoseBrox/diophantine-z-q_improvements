# Rational sections of the single-pole polynomial pencil

**Theorem.** Let \(K\) be a characteristic-zero field, \(n\ge3\), and \(\mu\in K[z]\) have degree \(nk\) with \(k\ge1\) and \((n-2)k\ge2\). If \(F,G\in K(Y)\) satisfy
\[
 \mu(G)=F^n+Y,
\]
then \(G\) is affine of degree one, \(F\) is a polynomial of degree \(k\), and
\[
 \mu(z)=A(z)^n+L(z),\qquad \deg A=k,\quad \deg L=1,
 \qquad G=L^{-1}(Y),\quad F=A(G).
\]
Conversely these formulas always give a section. In particular this covers every exponent \(n\ge4\), and also \(n=3\) for \(k\ge2\).

This concerns the polynomial case left by a single pole, with the exponent dividing the degree; it complements the [nondivisible-degree obstruction](README.md). It does not treat rational \(\mu\) with several poles, algebraic rather than rational sections, or a full variable-count reduction.

## 1. Pole orders and the distinguished pole

We may extend constants to an algebraically closed field; the resulting affine classification descends, as \(L=G^{-1}\) and \(A=F\circ G^{-1}\). The function \(G\) must have a pole at \(Y=\infty\), since otherwise a pole of \(F^n\) would have to cancel the simple pole of \(Y\); \(G\) is thus nonconstant. Poles of \(F\) are exactly the poles of \(G\), and at a pole of \(G\) of depth \(e\), \(F\) has depth \(ke\).

At \(z=\infty\) choose a Laurent-series root \(R(z)=\mu(z)^{1/n}\) with a specified leading coefficient, and let \(A_0(z)\) be its polynomial part. Write \(\mu=A_0^n+B\). If \(B\) is nonconstant, \(r=\deg B\le(n-1)k-1\) and the first negative exponent of \(R\) is \(r-(n-1)k\), with nonzero coefficient. At each pole \(P\) of \(G\) let its phase be \(\zeta_P=\lim F/A_0(G)\in\boldsymbol\mu_n\). The identity relating the \(n\)-th powers, and the fact that the other \(n-1\) factors have poles of depth \(ke\), give
\[
 \operatorname{ord}_P(F-\zeta_P A_0(G))
 \ \ge\ (n-1)ke-\max(re,\mathbf 1_{P=\infty}),
\]
taking \(r=0\) also for constant or zero \(B\).

If \(H=F/A_0(G)\) is constant, it equals a phase and \(B(G)=Y\). Degrees then give the claimed affine form. Suppose \(H\) is nonconstant. Its degree is at most \(k d\), where \(d=\deg G\), since the common polar divisors of \(F,A_0(G)\) cancel in the ratio and the zeros of \(A_0(G)\) have degree \(kd\). If \(r\ge1\), Riemann–Hurwitz applied to \(H\), summing only the ramification at the \(\nu\) poles of \(G\), gives
\[
 ((n-2)k-r)d\le \nu-2.
\]
If \(r=0\), the same computation with one possible unit of loss at \(P=\infty\) gives \((n-2)kd\le\nu-1\), impossible. Since \(\nu\le d\), the first inequality implies \(r\ge(n-2)k\ge2\).

Now take the field trace from \(K(Y)\) to \(K(z)\), with \(z=G(Y)\). Each conjugate of \(F\) over the Laurent field at \(z=\infty\) has the convergent formal expansion in the place topology
\[
 F_i=\zeta_i R\bigl(1-Y_i/\mu\bigr)^{1/n}.
\]
The phase is repeated \(e\) times at a place of depth \(e\). Traces of positive powers of \(F\) are polynomials in \(z\), since \(F\) is integral over \(K[z]\): all its poles lie above \(z=\infty\). Let \(e_\infty\) be the depth of \(G\) at \(Y=\infty\); all other \(Y_i\) are bounded at \(z=\infty\). If \(e_\infty=1\), its single conjugate has \(Y_i\sim c z\) with \(c\ne0\). Set \(S_j=\sum_i\zeta_i^j\), counting conjugates. The first negative coefficient of \(\operatorname{Tr}F\), at \(z^{r-(n-1)k}\), would be the corresponding coefficient of \(S_1R\); the \(Y_i\) corrections have strictly smaller exponent since \(r\ge2\). Thus \(S_1=0\). But at exponent \(1-(n-1)k<0\), the unique unbounded \(Y_i\) now gives a nonzero coefficient, also impossible. Consequently \(e_\infty\ge2\).

## 2. Traces force every phase mass equal

For \(1\le j<n\), expand the same identity:
\[
 \operatorname{Tr}(F^j)
 = S_j R^j+O(z^{-(n-j)k}).
\]
Indeed the linear correction contains \(R^{j-n}\sum_i\zeta_i^jY_i\). The weighted sum is invariant under local inertia, since the phase is constant on each local orbit. Thus it has integral Laurent exponents, and its growth is at most \(z^{1/e_\infty}\), so it is bounded. Terms of order \(\ell\ge2\) in \(Y_i/\mu\) have growth at most \(z^{(j-\ell n)k+\ell/e_\infty}\), of strictly smaller order than the stated error.

If \(j\) is a proper positive divisor of \(n\) and \(S_j\ne0\), polynomiality of the trace gives \(R^j=P_j+O(z^{-(n-j)k})\) for a polynomial \(P_j\). Raising to \(n/j\) gives \(\mu=P_j^{n/j}+b\) for a constant \(b\): the difference is a polynomial bounded at infinity. Now put \(w^n=Y-b\). The rational functions \(P_j(G)/w^j,F/w\) define a map from the projective \(w\)-line to the smooth projective curve with affine equation
\[
 U^{n/j}-V^n=1.
\]
Its genus is \((n/j-1)(n-2)/2\), positive in the range of the theorem, by Riemann–Hurwitz for projection to \(V\). The map is constant, which would give \(F=cw\) for a constant \(c\). But \(F\) is nonzero and belongs to \(K(Y)\), while \(w\) does not. This contradiction proves \(S_j=0\) for every proper divisor. Since the phase multiplicities are integers, cyclotomic conjugacy gives \(S_l=0\) for every \(1\le l<n\): take \(j=\gcd(l,n)\), then choose a unit modulo \(n\) that is \(l/j\) modulo \(n/j\). Discrete Fourier inversion makes all \(n\) phase masses equal.

## 3. A phase multiplicity identity rules out equality

Use the Hirzebruch surface compactifying the total space of \(\mathcal O(k)\) on the projective \(z\)-line; write \(E\) for the section at fiber infinity and \(f\) for a fiber. The image \(C\) of \(Y\mapsto(G,F)\) is birational to the \(Y\)-line because \(Y=\mu(G)-F^n\), and avoids \(E\) by the pole orders above. Thus \(C\) has class \(d E+kd f\), and by adjunction
\[
 2p_a(C)=kd^2-(k+2)d+2.
\]
The pencil with member \(\mu(z)-w^n=Y\) has class \(nE+nk f\), with \(w\) the fiber coordinate. It has no base points over finite \(z\) or on \(E\). In the finite chart over \(z=\infty\), put \(t=1/z,\ u=wt^k,\ v=t^{nk}\mu(1/t)-u^n\). The \(n\) phase points are the simple roots at \(t=0\); since \(\partial v/\partial u\ne0\) there, the local base ideal is \((v,t^{nk})\). There are \(nk\) successive ordinary point blowups on each chain, each of pencil multiplicity one, seen by dividing \(v\) by \(t\) at each step. The resolved \(C\) is a section and hence smooth: its normalization maps isomorphically to the base, and the resulting section of the separated morphism is a closed immersion.

Let \(m_i\) be the sum of depths of poles of \(G\) in the \(i\)-th phase and \(m_*\) the mass of the phase containing \(Y=\infty\). Its initial curve multiplicity at phase \(i\) is \(m_i\): on each branch \(t\) has order \(e\) and \(v=t^{nk}Y\) has order at least \(nke-1\ge e\). Subsequent multiplicities are nonincreasing. The fiber intersection with \(C\) after resolution is one, so the sum of these multiplicities is \(nkd-1\), just one below the sum obtained by keeping each at its initial value for all \(nk\) blowups. Hence all equal their initial values except the final one at the distinguished phase, which is \(m_*-1\). That it is the distinguished phase follows also because the branches with finite \(Y\) pass through all the centers on their chain, by \(v=t^{nk}Y\).

A point blowup with curve multiplicity \(m\) lowers arithmetic genus by \(m(m-1)/2\). Using the smooth section and the multiplicities just computed gives the exact identity
\[
 k\left(n\sum_i m_i^2-d^2\right)
   =[k(n-1)-2]d+2m_*.
\]
Equal masses make the left side zero; the right side is strictly positive in the stated range. This contradicts nonconstant \(H\), completing the proof.

The cubic case \(n=3,k=1\) really differs. Over a field containing a primitive cube root \(\zeta\), put \(z=t+t^{-1}\), \(F=\zeta t+\zeta^{-1}t^{-1}\), and \(\mu(z)=z^3+(3\zeta^{-1}-3)z\). Direct expansion gives \(\mu(z)-F^3=3(\zeta^{-1}-\zeta)t\); changing the base coordinate by this nonzero constant gives a nonaffine rational \(G\) of degree two.

For the ruled-surface intersection and canonical formulas used in adjunction, see [Hartshorne, *Algebraic Geometry*, Chapter V, §2](https://doi.org/10.1007/978-1-4757-3849-0), or the explicit formulas in [Ballico, *On curves on Hirzebruch surfaces*](https://doi.org/10.1007/s12188-023-00267-9).
