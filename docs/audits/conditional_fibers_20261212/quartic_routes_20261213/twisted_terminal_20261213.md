# A seven-witness odd-order test with one cubic monomial

13 December 2026. The test below concerns a linear public variable B and a quadratic polynomial \(H_*\). It has a cubic row, so it does not yield a quartic saving in its present form. It can be used as a guide to further reparametrization. The even test companion uses exactly seven entirely quadratic witnesses.

## 1. Equations and soundness

Use witnesses \(p,x,y,w,z,r,s\). The rows are
\[
 px=B,\qquad 2 y^2=x^2+B,\qquad
 w^2=(x-p)^2+B z^2,\qquad
 rs=H_*,\qquad -2p r=w s.                                      \tag{1}
\]
Here \(Bz^2\) is the only cubic monomial. At every odd prime with odd \(b=v(B)\), a solution gives \(v(H_*)\) odd or infinite. Indeed p,x are nonzero and \(2v(x)<b\) by the second row, so \(v(p)>b/2\). The third row is equivalent to \(w^2-B z^2=(x-p)^2\). Its two left valuations are even and odd respectively when finite, and the right side has even order \(2v(x)\). Therefore \(v(w)=v(x)\). If \(H_*\ne0\), the final ratio gives \(H_*\sim-2pw\), of order congruent to b modulo two. Here and below \(\sim\) is equality of nonzero rational squareclasses.

## 2. Completeness from the aligned classes

Suppose B is positive and nonsquare and the required BB input is the even class \(-B H_*\). Use the stronger individual alignment from the packet with all squarefree primes split in \(\mathbf Q(\sqrt2)\). Thus there are nonzero rationals \(p,q_0\) with
\[
 p^2+B\sim2B,\quad q_0^2+B\sim2B,\qquad
 (p^2-B)(q_0^2-B)\sim -B H_* .
\]
Set \(q=B/q_0\), so \(q^2+B\sim2\) and \((p^2-B)(q^2-B)\sim H_*\). Put
\[
 x=B/p,\qquad w=(x-p)\frac{q^2+B}{q^2-B},\qquad
 z=2(x-p)q/(q^2-B).
\]
Then \(x^2+B\sim2\), giving y, and the third row is an identity. Since \(-p(x-p)=p^2-B\), one has \(-p w\sim2H_*\). Choose nonzero s with \(s^2=-2pH_*/w\), and set \(r=H_*/s\). This gives both final rows. For zero \(H_*\), one may take \(r=s=0\) and \(w=x-p,z=0\) using just the first norm pair, when that pair is supplied.

## 3. A restriction on homogeneous attempts

Consider the three homogeneous quadratic forms over \(\mathbf C(B)\)
\[
 F_1=S^2-B T^2,\qquad F_2=R^2-B U^2,\qquad
 F_3=B(Z^2-(T+U)^2)
\]
with target \((2,2,-1)H_*\). Their common zero over \(\mathbf C(B)\) is the origin. Also this net has no point over \(\mathbf C((B))\) for \(H_*=1\). The first two forms force T,U integral in B by parity. The third would therefore require an odd valuation from \(B Z^2\) to equal zero.

There is no implementation of this net by five linear coordinates and two B-dependent copies of linear coordinates, even allowing a B-dependent invertible change of basis in the five coordinates and row operations over \(\mathbf C(B)\) taking the target to a fixed nonzero constant vector times \(H_*\). More precisely, suppose there were a three-dimensional \(\mathbf C(B)\)-linear subspace on which all the transformed quadratic forms have constant coefficients in some basis, with the target constant. Then the restricted net of ternary quadrics would be base-point-free over \(\mathbf C\), since otherwise the original three forms would have a nontrivial common zero over \(\mathbf C(B)\). A base-point-free net of ternary quadrics maps \(\mathbf P^2\) onto \(\mathbf P^2\): no curve can be contracted because the pullback of a line is ample. The constant target would thus have a preimage over \(\mathbf C\), with ordinary scaling to achieve equality. This contradicts the preceding local obstruction at \(H_*=1\). In a two-copy implementation, the three-dimensional common kernel of the copied linear directions supplies exactly such a subspace, whenever the remaining unscaled quadratic coefficients are constant. The same proof excludes extra inactive coordinates with linear constraints whose elimination keeps this subspace.

This obstruction concerns that homogeneous model. It does not exclude arbitrary nonlinear charts for (1) or for another BB quotient.
