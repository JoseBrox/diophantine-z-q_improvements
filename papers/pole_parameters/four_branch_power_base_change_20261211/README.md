# Power base change and Selmer ratios for the four-branch pole condition

Let
\[
 C_e:\quad Y^2=(1+es^2)((1+e)(1+es^2)+4es)
\]
denote the smooth projective curve defined by this equation when \(e\ne0,1\). There are two independent restrictions on a proposed one-parameter replacement for the [two-parameter pole condition](../four_branch_descent_and_ramification_20261211/README.md).

1. If \(k\) has characteristic zero, \(n\in k^\times\), \(m\ge1\) and \(r\) is transcendental over \(k\), then
   \[
   C_{nr^{2m}}(k(r))\ne\varnothing
       \quad\Longleftrightarrow\quad
   n\in k^{\times 2}\ \text{or}\ -n\in k^{\times 2}.
   \]
2. Over \(\mathbb Q\), fix \(n\) to be a product of eight distinct primes congruent to \(1\bmod8\). There are positive rational parameters \(e\) in the fixed squareclass \([n]\) tending to zero that have depth one at all eight primes, have \(v_2(e)=4\), and for which \(C_e\) is everywhere locally soluble, but the difference of the two isogeny Selmer dimensions is unbounded.

The first assertion concerns generic rational formulas on power covers. The second precludes a uniform small-Selmer argument using these scalar conditions alone. Neither asserts a Hasse failure or determines rational solubility for parameters actually obtained from the nonlinear arithmetic construction.

## 1. Geometric rank on every even-power base change

For any field of characteristic different from two, the quartic is birational to
\[
 w^2=-e a^4+2e(1+e)a^2-e(1-e)^2;
\]
see the [explicit transformations](../four_branch_descent_and_ramification_20261211/README.md#1-the-rational-class). Its point condition is the squareclass \([-e]\) in the image of the descent map on
\[
 E'_e:\quad Z^2=X(X^2+2e(1+e)X+e^2(1-e)^2).
\]
For \(-e\) nonsquare this equivalence is exact on the smooth projective models: the charts \(a=0,\infty\) of the quartic would require \(-e\) square, while \(X=-ea^2,\ Z=eaw\) maps the other points to, and parametrizes the lifts of, points in the required squareclass. The identity and \((0,0)\) both have trivial class.

Write \(e=nr^{2m}\) and use \(X=r^{2m}x,\ Z=r^{3m}z\). The coefficients of \(x^2,x\) are
\[
 a_2=2n(1+nr^{2m}),\qquad a_4=n^2(1-nr^{2m})^2.
\]
The discriminant is \(256n^7r^{2m}(1-nr^{2m})^4\). The invariant \(c_4=16n^2(1+14nr^{2m}+n^2r^{4m})\) is a unit at \(0\) and at the \(2m\) roots of \(1-nr^{2m}\). At infinity use \(r^{-1}\) and scale \(x,z\) by \(r^{-2m},r^{-3m}\); the resulting discriminant has order \(2m\) and \(c_4\) is a unit. Thus the minimal elliptic surface over the geometric projective line has fibers \(I_{2m}\) at \(0,\infty\) and \(2m\) fibers \(I_4\).

The surface has Euler number \(12m\), irregularity zero, and geometric genus \(m-1\), hence \(h^{1,1}=10m\). The section, fiber and nonidentity fiber components generate a lattice of rank
\[
 2+2(2m-1)+2m\cdot3=10m.
\]
The geometric Mordell–Weil rank is therefore zero by Shioda–Tate. The calculation can be made over \(\mathbb C\); any finite collection of sections over an algebraically closed characteristic-zero field descends to a finitely generated field admitting a complex embedding, so the rank bound holds over arbitrary such constants.

Suppose \(n\) is not square in \(k\). The quadratic factor in the scaled equation has discriminant \(16n^3 r^{2m}\); the only nonidentity rational \(2\)-torsion point is \((0,0)\). Doubling to \((0,0)\) forces \(x=\pm n(1-nr^{2m})\). The positive symbolic choice has ordinate square \(4n^3(1-nr^{2m})^2\), which is not square in \(k(r)\); the negative choice has ordinate square \(4n^4 r^{2m}(1-nr^{2m})^2\). The latter point has class \([-n(1-nr^{2m})]\), which is nontrivial because \(1-nr^{2m}\) has simple zeros. The descent homomorphism kills doubles, so there is no point of order eight, and odd-order torsion maps trivially. The full image is exactly
\[
 \{1,[-n(1-nr^{2m})]\}.
\]
It contains \([-n]\) only if \(-n\) is square. The two positive cases have explicit points: if \(n\) is square use \(s=1/\sqrt e,\ Y=2(1+\sqrt e)\); if \(-n\) is square use \(s=\sqrt{-1/e},\ Y=0\). This proves the equivalence, including the branch charts.

### More general rational multipliers

If \(h:\mathbb P^1_r\to\mathbb P^1_t\) is a nonconstant rational map of degree \(d\), base change the \(e=nt^2\) surface by \(t=h(r)\). Write \(N\) for the number of geometric points above the four values \(0,\infty,\pm1/\sqrt n\). All singular fibers of the base change are multiplicative, with index multiplied by the corresponding ramification index. Thus the Euler number is \(12d\), \(h^{1,1}=10d\), and the trivial lattice has rank \(2+12d-N\). The geometric rank is at most \(N-2d-2\), which by Riemann–Hurwitz equals the total ramification *away* from those four values. In particular it is zero whenever all ramification is above those values. In this rank-zero case the same torsion calculation gives the exact point condition:
\[
 C_{nh(r)^2}(k(r))\ne\varnothing
 \quad\Longleftrightarrow\quad
 n\in k^{\times2}\ \text{or}\ -n\in k^{\times2}\
       \text{or}\ 1-nh(r)^2\in k(r)^{\times2}.
\]
Indeed, when \(n\) and \(-n\) are nonsquare, the negative half of \((0,0)\) already supplies the target if the complement is square. Otherwise its class is nontrivial, again ruling out points of order eight and exhausting the descent image. The power case is the special instance where the complement has simple zeros.

## 2. A local formula in the rational scalar range

Write \(e=n(A/D)^2\in(0,1)\) with \(A,D\) positive integers, \((A,D)=(n,D)=1\), \(n\) squarefree with all prime factors \(1\bmod8\), and \(v_2(e)\ge4\). Put \(M=D^2-nA^2>0\). After rational scaling the source and target of the isogeny \(\phi\) with kernel generated by \((0,0)\) are
\[
 E:\ y^2=x(x-nD^2)(x-n^2A^2),\qquad
 E':\ y^2=x(x^2+2n(D^2+nA^2)x+n^2M^2).
\]
Use the squareclass of \(x\) on \(E'\), with the class of \(a_4=n^2M^2\) at \((0,0)\), and let \(L_p\) be its local image. The target is \([-n]\). Denote by \(j\) the number of odd primes \(p\mid AD,\ p\nmid n\) at which \(E\) has split multiplicative reduction. Then
\[
 \dim_{\mathbb F_2}\mathrm{Sel}_\phi(E/\mathbb Q)
 -
 \dim_{\mathbb F_2}\mathrm{Sel}_{\widehat\phi}(E'/\mathbb Q)
 = \omega_{\rm odd}(M)-j.
\]

For each odd \(p\), the local factor in Cassels's product formula is \(|L_p|/2\). At \(p\mid M\), the two nonzero roots of \(E\) coincide modulo \(p\), and \(n\) is square in the residue field. The multiplicative fibers of \(E,E'\) are split of types \(I_{2v_p(M)}\), \(I_{4v_p(M)}\), respectively. The ratio of their Tamagawa numbers is \(2\), so \(|L_p|=4\), the full local squareclass group. At \(p\mid AD,\ p\nmid n\), the two types are \(I_{4v_p(AD)}\), \(I_{2v_p(AD)}\). They are both split or both nonsplit: the tangent test on \(E\) is \((-n/p)=1\) if \(p\mid A\) and \((-1/p)=1\) if \(p\mid D\); the quadratic coefficients at the node of \(E'\) give the same condition. The ratio is \(1/2\) in the split case and \(1\) otherwise. All local classes here are unramified since \(a_4\) is a unit: an \(x\) of odd valuation gives an odd valuation on the right of the equation, by its unique lowest term. Thus the image is trivial in the split case and the full unramified subgroup in the nonsplit case. These nodal models are minimal since \(c_4\) is a unit. For the use of the Tamagawa ratio at odd \(p\), the kernel has order prime to \(p\), so the isogeny between minimal models has unit differential.

At \(p\mid n\), use \(b=n^2M^2\), \(a=2n(D^2+nA^2)\); \(v_p(b)=2,\ v_p(a)=1\). A unit squareclass \(d\) lies in the image only when it is square: in \(N^2=dU^4+aU^2V^2+(b/d)V^4\) take integral primitive \(U,V\). If \(U\) is a unit the first term determines the unit class; otherwise the last term does. If \(d=p d_0\) is ramified, both variables must be units; dividing by \(p\), cancellation modulo \(p\) requires \((U/V)^2\equiv -n_0D^2/d_0\), where \(n=p n_0\). This condition is sufficient: take \((U/V)^2=-a/(2d)\) by the odd-prime square criterion, and the remaining term \( (b-a^2/4)/d=-4n^3 A^2D^2/d\) is square. Consequently \(L_p=\{1,[-n]\}\). At the other odd primes, good reduction gives the unramified subgroup.

At \(2\), normalize by the square scaling to \(y^2=x[(x+1+e)^2-4e]\); \(e\) is a square in \(\mathbb Q_2\), and \(v_2(e)\) is even and at least four. If \(v_2(x)>0\) the bracket is \(1\bmod8\); if \(v_2(x)<0\) it is \(1\bmod8\) after dividing by \(x^2\). This includes depth one in either direction, where the linear and quadratic contributions cancel modulo eight. Thus only the square class occurs there. For odd \(x\equiv1,5\bmod8\), \(x+1+e\) has depth one, so the bracket is square and only \(x\equiv1\) works. For \(x\equiv3\bmod8\), it has depth two; after removing valuation four the bracket is \(5\bmod8\) if \(v_2(e)=4\), and \(1\bmod8\) otherwise. Neither gives a square after multiplication by \(x\). The last class, \(x\equiv7\bmod8\), occurs through the local \(2\)-torsion with \(x=-(1\pm\sqrt e)^2\). Hence \(L_2=\{1,[-1]\}\). Over \(\mathbb R\) both signs occur, since the nonzero roots of \(E'\) are distinct and negative. These local factors prove the formula.

## 3. Large ratios with the eight primes fixed

Fix eight distinct primes \(p_i\equiv1\bmod8\) and \(n=\prod p_i\). Take \(A=4\). Choose any number \(b_0\) of distinct odd primes \(\ell_i\nmid n\) splitting in \(\mathbb Q(\sqrt n)\), for instance primes congruent to \(1\bmod4n\). Choose arbitrarily large prime \(D\) with
\[
 D\equiv1\bmod n,\qquad D\equiv-1\bmod4,\qquad D\equiv 4\sqrt n\bmod\ell_i
\]
using one of the two square roots in each residue field. These are unit conditions modulo pairwise coprime moduli, so Dirichlet's theorem applies. For \(e=16n/D^2\) one has \(v_{p_i}(e)=1,\ v_2(e)=4,\ v_D(e)=-2\); the real parameter tends to zero as \(D\) grows.

The target \([-n]\) passes the local table: at the \(p_i\) it is explicit; at \(M\) the entire group passes; at \(D\) the unramified group passes because \(D\equiv-1\bmod4\); at all other odd primes its valuation is even, and at \(2,\infty\) it is in the image. Thus \(C_e\) is everywhere locally soluble. There is no odd split prime counted by \(j\), while every \(\ell_i\) divides \(M\). The Selmer dimension difference is therefore at least \(b_0\), as claimed. This conclusion requires neither a rank conjecture nor a claim about a rational point on any individual member.

References: [Schütt and Shioda, *Elliptic Surfaces*](https://arxiv.org/abs/0907.0298) (elliptic surfaces and Shioda–Tate); [Klagsbrun and Lemke Oliver, Theorem 6](https://doi.org/10.1186/s40687-014-0015-4) (Cassels's product and local quotient); [Silverman, *The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6) (local reduction and isogeny descent).
