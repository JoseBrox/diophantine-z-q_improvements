# Deep Hasse failures in each positive squarefree dyadic class seven

Fix a positive squarefree \(d\equiv7\pmod8\), a finite set of rational primes, and arbitrary prescribed positive lower bounds on their valuations. There are infinitely many \(b\in d\mathbf Q^{\times2}\) of square reduced denominator lying strictly between zero and any prescribed positive real bound, satisfying all those local bounds, for which the simultaneous equations
\[
 Y^2=1+b(s^2-1),\qquad Z^2=1+b(s^2-4)
\]
have points in every completion of \(\mathbf Q\) and no rational point. This theorem concerns all scalars meeting those preparations. Whether the eleven-variable detector's selectable scalars for a given input contain a soluble fiber is a separate question.

The [common deep-preparation proof](all_depths.md) gives the underlying norm identity and the class-seven tangent calculation. The argument below verifies their dependence on the prescribed squarefree representative, including the auxiliary-prime compatibility.

## A compatible auxiliary prime without a seed computation

Set \(n=d,\ e=n^2-d=d(d-1)\). The squareclasses of \(d,e\) are independent: \(d-1\equiv6\pmod8\) is nonsquare, and the primes of \(d\) have odd exponent in \(e\). Enlarge the prescribed set \(S\) by the primes up to 37 and the divisors of \(2de\). Write
\[
 K=\mathbf Q(i,\sqrt2,\sqrt3,\sqrt p:p\in S),
 \quad \rho=\sqrt d,\quad \eta=\sqrt e,\quad \sigma=\sqrt3,
 \quad k=\rho(2+\sigma)/(n-\eta).
\]
All displayed square roots in \(K\) may be fixed once, for example the positive real choices. The two-valued signs of \(\rho,\eta\) can be independently changed by automorphisms fixing \(i\). This follows from the independent rational squareclasses \(-1,d,e\) and surjectivity of restriction from the full multiquadratic group.

In \(K^\times/K^{\times2}\), the classes of \(\rho\) and \(n-\eta\) are nontrivial and independent. If \(\rho\) were square, \(K\) would contain the nonnormal real quartic \(\mathbf Q(\sqrt[4]d)\). Its irreducibility follows by Eisenstein at any odd prime of the squarefree \(d\), and normality fails because \(i\sqrt[4]d\) is nonreal. All subfields of the abelian extension \(K/\mathbf Q\) are normal. Let \(g\) flip \(\eta\) fixing \(i,\rho\), and let \(h\) flip \(\rho\) fixing \(i,\eta\). If \(t^2=n-\eta\), then \(g(t)=\pm\rho/t\) and \(h(t)=\pm t\), which contradicts \(gh=hg\). If \(t^2=(n-\eta)/\rho\), then \(g(t)=\pm1/t\) and \(h(t)=\pm it\), again contradicting commutativity. Finally \(2+\sigma=((\sqrt6+\sqrt2)/2)^2\). It follows that \(k\) is nonsquare and that its squareclass differs from \(\rho\).

Since \(i\in K\), the extension \(K(\sqrt[4]k)/K\) is cyclic quartic, with unique quadratic subextension \(K(\sqrt k)\). It is linearly disjoint from \(K(\sqrt\rho)\) over \(K\). For example, adjoining \(\sqrt[4]k\) has degree four by the Kummer degree formula and nonsquareness of \(k\); all its conjugates differ by a fourth root of unity. The automorphism that fixes the quartic extension and negates \(\sqrt\rho\) on their compositum extends to the normal closure over \(\mathbf Q\). By the [Chebotarev density theorem, Sutherland, Theorem 28.9](https://math.mit.edu/classes/18.785/2018fa/LectureNotes28.pdf), choose an unramified rational prime \(\ell>37\) and a prime of this normal closure with that Frobenius, avoiding \(S\) and the factors of \(n^2-4d\); any fixed finite exclusions are permitted. Then \(\ell\equiv1\pmod8\), all primes of \(S\) are squares modulo \(\ell\), the reductions of \(\rho,\sigma,\eta\) lie in \(\mathbf F_\ell\), \(\rho\) is a nonsquare there, and \(k\) is a fourth power. Choose a square \(\lambda\in\mathbf F_\ell^\times\) with \(\lambda^2=k\). The quadratic identity
\[
 (n-\eta)\lambda^4-4\rho\lambda^2+n+\eta=0
\]
follows by multiplication, using \((n-\eta)(n+\eta)=d\) and \((2+\sigma)(2-\sigma)=1\).

## Constructing the integer norm factors

Every prime of \(S\) splits in \(L=\mathbf Q(\sqrt\ell)\) by reciprocity, including 2 since \(\ell\equiv1\pmod8\). Pick just one of the primes above each and take a sufficiently large even power of the product ideal to make it narrowly principal. Let its totally positive generator be \(\theta\); its norm \(D_0^2\) is a positive integer square with support precisely \(S\). Multiplying by a totally positive norm-one unit arranges \(\theta_1/\theta_2>1\) at the ordered real embeddings. Write
\[
 2\theta^j=m_j+b_j\sqrt\ell,\qquad L_j=2D_0^j,
 \qquad m_j^2-\ell b_j^2=L_j^2 .
\]
Here \(m_j,b_j\) are integers because \(\ell\equiv1\pmod4\), and \(b_1\ne0\). For every \(p\in S\), \(m_j=\operatorname{Tr}(\theta^j)\) is a \(p\)-adic unit since the conjugate summands are zero and nonzero modulo \(p\), respectively.

The second norm construction can be performed with integers. Choose \(g\in\mathbf F_\ell^\times\) with \(g^2=\lambda\). Neither \(g=1\) nor \(g=-1\) is possible: either forces \(k=1\), whence the quadratic displayed above gives \(n^2=4d\bmod\ell\). Choose a positive integer \(B_0\) by the Chinese remainder theorem with
\[
 B_0\eta=(1+g)/(1-g)\pmod\ell,\qquad
 B_0=0\pmod p\quad(p\mid b_1,\ p\ne\ell).
\]
The first residue differs from \(1,-1\) because \(g\ne0\) and \(\ell\) is odd. Choose arbitrarily large positive integers \(t_0\) divisible by the primes of \(b_1\) other than \(\ell\) and coprime to \(1-e B_0^2\). The requirements are compatible since every required divisor divides \(B_0\). Put
\[
 \pi=(\ell t_0^2-eB_0^2-1)+2B_0\sqrt e,\quad
 q=N(\pi)=(\ell t_0^2-e B_0^2+1)^2-4\ell t_0^2.
\]
Here \(e=n^2-d\) is fixed; taking \(t_0\) sufficiently large makes \(q\) and both real conjugates of \(\pi\) positive. At the chosen place above \(\ell\), the conjugate values of \(\pi\) are \(-(B_0\eta-1)^2\) and \(-(B_0\eta+1)^2\). Neither is zero, and their ratio equals \(g^2=\lambda\). For an odd prime \(p\mid q\), the displayed second norm expression shows that \(\ell\) is a square modulo \(p\): if \(p\mid t_0\), then \(p\mid1-eB_0^2\), excluded; otherwise divide the square congruence by \(4t_0^2\). Consequently all primes of \(q\) are squares modulo \(\ell\), including 2, by reciprocity and \(\ell\equiv1\pmod8\). Further, at every prime divisor \(p\ne\ell\) of \(b_1\) we have \(\pi\equiv-1\) simultaneously at both residue components, by the congruences on \(B_0,t_0\). The coefficient ring \(\mathbf Z[\sqrt e]\) gives integrality directly, even if \(e\) has square factors.

Set
\[
 z=\pi/\bar\pi=u+v\sqrt e,\quad h=u-nv,\quad
 C=-2e v h,\quad H_0=q^2(h^2-dv^2).
\]
We have \(u^2-ev^2=1\) and \(qu,qv\in\mathbf Z\). Moreover \(v\ne0\), since otherwise \(\lambda^2=1\) forces \(n=2\rho\bmod\ell\), and \(h\ne0\) since otherwise \(dv^2=1\). Thus \(C\ne0\), and \(H_0\ne0\) by nonsquareness of \(d\). Outside the primes of \(S\) and of \(q\ell\) the integer \(H_0\) is coprime to \(b_1\): reducing at any divisor of \(b_1\) there gives \(u=1,v=0\) modulo that prime. For all primes dividing \(H_0\) outside these exclusions, restrict \(j\equiv1\) modulo the exponent of the finite unit group \((\mathcal O_L/p\mathcal O_L)^\times\). This makes \(b_j\equiv b_1\not\equiv0\pmod p\); there are infinitely many such \(j\).

Define
\[
 J=q^2L_j^2,\qquad N=q^2(nL_j^2+C m_j^2),\qquad A=N^2-dJ^2.
\]
These are integers, and the identity
\[
 N+J\sqrt d=(n+\sqrt d)q^2\bigl[m_j^2(h+v\sqrt d)^2-\ell b_j^2\bigr]
\]
is obtained by expanding and using \(u^2-ev^2=1\). At \(\ell\), \(m_j^2=L_j^2\ne0\), \(u=(\lambda+\lambda^{-1})/2\), and \(v=(\lambda-\lambda^{-1})/(2\eta)\). Hence
\[
 N/J\equiv n+C=n(u^2+ev^2)-2euv
 =\big[(n-\eta)\lambda^2+(n+\eta)\lambda^{-2}\big]/2
 =2\rho\pmod\ell .
\]
In particular \(A\equiv3dJ^2\not\equiv0\pmod\ell\). Every prime divisor of \(2\cdot3\cdot dJA\) is a square modulo \(\ell\). Only primes of \(A\) outside \(S\) and the prime divisors of \(q\ell\) remain to prove this. For such \(p\), \(p\nmid J\) and \(r=-N/J\) satisfies \(r^2=d\pmod p\). Also \(n+r\ne0\) since \(p\nmid e\). The norm identity then gives \([m_j(h+vr)]^2=\ell b_j^2\pmod p\). If \(\ell\) were a nonsquare modulo \(p\), this would force \(b_j=0\pmod p\) and \(m_j(h+vr)=0\pmod p\). But \(m_j^2=L_j^2\ne0\pmod p\), so \(p\mid H_0\), contradicting the chosen congruence of \(j\). Reciprocity gives the assertion.

## Tangent obstruction and local preparation

Take \(b=dJ^2/N^2\). A rational point clears to a primitive integral quadruple satisfying
\[
 x^2=d y^2-dAt^2,\qquad z^2=y^2-3dJ^2t^2.
\]
Here \(t\ne0\) as \(d\) is nonsquare. Put \(a=(d+3)/2,\ c=(d-3)/2\), and form
\[
 F_\pm=ay-cz\pm3dJt,\qquad G_\pm=Ny-Jx\pm At.
\]
Their respective products are \((cy-az)^2\) and \((Nx-dJy)^2/d\). For a prime outside \(2\cdot3\cdot dJA\), both mates of either pair cannot vanish modulo \(p\). In the first pair, common vanishing implies \(t=0,z=\pm y\pmod p\), so \((a\mp c)y=0\), hence \(y=0\) using \(a-c=3,a+c=d\). In the second, common vanishing gives \(t=0,Ny=Jx,x^2=dy^2\) modulo \(p\) and then \(Ay^2=0\). Both conclusions contradict primitivity. So any product of one nonzero mate of each pair has all prime valuations even outside that support, including cases with a mate identically zero; then its nonzero companion is a unit at every such prime. The sign and all support primes are squares modulo \(\ell\).

At \(\ell\) there is a nonzero reduced conic tuple \((y,z,Jt)\) and \(x=\pm\rho z\), since \(N=2J\rho\) and \(A=3dJ^2\) modulo that prime. Parameterize the conic by
\[
 y=\tau(U^2+3dV^2),\quad z=\tau(U^2-3dV^2),\quad Jt=2\tau UV,
\]
including both points with \(UV=0\). Then \(F_\pm=3\tau(U\pm dV)^2\). On the positive \(x\)-branch, \(G_\pm=(N\tau/2)(U\pm6dJV/N)^2\); on the negative one \(G_\pm=(3N\tau/2)(U\pm2dJV/N)^2\). In each pair a mate is nonzero modulo \(\ell\). The product of two such mates has the squareclass of \(N/2=J\rho\), which is a nonsquare. By the global support calculation it should be a square modulo \(\ell\), a contradiction.

Finally \(m_j^2/L_j^2\) tends to infinity at the real place. Since \(C\ne0\), this gives \(|N/J|\to\infty\), hence \(b\to0^+\). At each \(p\in S\), \(v_p(J)\to\infty\) and \(m_j\) is a unit, so \(v_p(N)\) stabilizes at \(v_p(q^2 C)\). Thus \(v_p(b)\to\infty\). All primes of \(d\) belong to \(S\), guaranteeing square reduced denominator eventually. Real solubility and solubility at the small primes use \(s=0\). For \(p>37\) with positive valuation take \(s=0\) again. At negative even valuation use the scaled smooth genus-one reduction with the two quadratic polynomials proportional to \(s^2-1,s^2-4\). At unit valuation, the double cover is likewise smooth unless \(b\equiv1,1/4\pmod p\); in the exceptional residues \(b\) is a local square, and sufficiently negative \(v_p(s)\) works. In either smooth case Hasse gives more than 20 points, exceeding the total above the branch values and infinity, and Hensel supplies an affine lift.

The [exact examples](check_all_classes.py) check the residue choices, norm identities and both tangent factorizations for ten squarefree classes. The argument above supplies the auxiliary prime for arbitrary classes and finite sets of places.

### Extension to every nonsquare positive squareclass

In fact the dyadic congruence on the squarefree representative can be dropped. For any positive squarefree \(d>1\), take \(n=2d\) and \(e=d(4d-1)\). The integer \(4d-1\) is coprime to \(d\) and is three modulo four, so the classes of \(d,e\) are again independent. Eisenstein for \(X^4-d\) may use any prime divisor of \(d\), including two when \(d=2\). The excluded integer \(n^2-4d=4d(d-1)\) is nonzero. In the tangent argument multiply both \(F\) forms by two to make their coefficients integral also for even \(d\). This adds no prime outside the prescribed support and multiplies their residues by a square at \(\ell\). All the other identities and the local-solubility proof use the same \(n,e,d\) relations as above. Thus arbitrarily deep everywhere-locally-soluble failures occur in every positive nonsquare rational squareclass. The detector application uses the classes in the main theorem.
