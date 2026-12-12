# A moving chart asymmetric in the kernel point, and the gate problem

12 December 2026. Working notes. No smaller complete polynomial claimed.

## Carrier

Use the isogenous carrier of the sibling source proof. Write \(D=-4d_0^2\), \(E:y^2=x^3-Dx\), \(T_0=(0,0)\). Replace the six field variables of the moving secant by
\[
                     \ell,h,\xi,r,v,b.
\]
The four field rows are
\[
  rb=X^2,\qquad v(v-r)=D b^2,\qquad
  hr=(\ell+r)\xi,\qquad
  h(\ell-r-h)-rv=(v-r)\xi.
\]
This permits the register previously holding \(X^2\) to hold instead the affine contact value \(F=B_0+w+\Lambda\operatorname{Tr}(r^2/(4d_0))\). All residuals are quadratic. In formulas below write \(a=rv, z=r(v-r)/D\), so \(a z=X^4,\ r^2=a-Dz\), and \(s=\ell-h\).

For nonzero \(X\), \(r,b,v,v-r\) are all nonzero. When \(h\ne0\), let \(p=a/h, w_s=(v-r)\xi/(Dh)\). Then
\[
 D w_s=\ell-r-h-p,\qquad
 w_s(\ell+r)=z.
\]
Thus these are exactly the classical moving rows with \(p=h+s+t\) and \(t=p-\ell\). A nonzero input in the old rows has \(r\ne0\) by the isogenous group computation and the fact that its abscissa is nonzero. Consequently it lifts by \(v=a/r,b=X^2/r,\xi=hr/(\ell+r)\).

If \(h=0\), the last two rows impose \(\ell=-r,\xi=-rv/(v-r)\). Take \(A=(a/X^2,ra/X^3)\) and \(U=A+T_0,V=T_0\). The line through \(-A,T_0\) has slope \(-r/X\), so this is the missing classical branch with vertical denominator at the kernel point. The labels of \(A=U-V\) still work. In this branch \(\ell\) is integral at all retained places since the signed depth of \(A\) lies between \(-n\) and \(n\).

On the usual formal branches the new linear expression
\[
                                  T=h+\xi
\]
has no constant offset. If \(v(\ell)=-d<0\), the old signed-depth cases apply and either \(U\) is formal at depth \(n+d\) or \(V\) is. In the first case \(h\) has valuation at least \(d\) and \(\xi=hr/(\ell+r)\) at least \(2d\), hence \(v(T)\ge d\). In the second, \(p,w_s\) have valuation at least \(d\), hence \(h=\ell-r+O(p^d)\) and \(\xi=r+O(p^d)\), so \(T=\ell+O(p^d)\). Here \(p\) in the error notation means the local prime. These statements need only \(a,z,r\) integral. They avoid the constant error in the original secant orientation detector.

## A six-coordinate gate that works at actual reference poles

Put \(\theta=1+\rho,\rho^2=2\),
\[
 C_0+\rho C_1=\ell-W,\quad J=\operatorname{Tr}((1+\theta)T-\theta\ell),
 \quad D_*=\operatorname{Tr}(\theta^2 x_0-x_1),\quad
 S=\operatorname{Tr}(\lambda W).
\]
Choose \(\lambda\in K^\times\) so the leading coefficient pairs \((j_1,j_2)\) from \(j_i=-\theta_i,1\) are never proportional to \((\lambda_1,\lambda_2)\). The exclusions are finite unions of proper linear subspaces. Also avoid \(\lambda_o+\lambda_j\theta_o=0\) for both orders. Use
\[
 uP=J^2,\quad V=P+uD_*+C_0^2,\quad
 uY=V^2,\quad uZ=C_1^2+u+J S,\quad G=Y+Z^2,\quad
 T_p G=u.
\]
At \(v(u)=1, v(T_p)\le0\) get \(v(G)\ge1\), hence \(v(V)\ge1,v(Z)\ge1\) by odd/even separation. Suppose the greatest reference depth \(d\) is positive. Since \(v(D_*)\ge-2d\), the odd/even separation of \(P\) and \(C_0^2\) gives \(v(J),v(C_0)\ge1-d\). Next \(v(S)\ge-d\) gives \(v(C_1)\ge1-d\). If \(v(J)=1-d\), then \(v(S)>-d\) by parity in the \(Z\) row. Thus both slots have depth \(d\), and leading cancellation in both \(J,S\) contradicts the choice of \(\lambda\) at retained primes. Thus \(v(J)\ge2-d\), so the \(V\) row gives \(v(D_*)> -2d\) by parity. Both slots have depth \(d\), and the usual trace-flag table applies, giving opposite references and moving labels. The comparisons yield at least \(X\equiv m\pmod p\), enough by the source agent's precision-one result.

For the canonical integer witnesses \(n\ne0\), use the old CRT leading relation \(W_j\simeq\theta_o W_o\). It gives \(J=W_j-\theta_o W_o+O(p^d)\) with unit derivative in a normalized local coordinate on the reference progression, as follows also by formal logarithms. Tuning \(J S=-u\bmod p^2\) requires \(v(J)=d+1\), hence \(v(W_j-\theta_o W_o)\ge d\). This gives \(v(D_*)\ge0\), so \(v(V)\ge1\) as wanted. A formal Hensel proof and all global preparation remain to be written if this gate becomes viable.

**Unresolved blockers.** When both references are regular, the gate implies \(J,C_0,C_1\equiv0\bmod p\) and \((J/u) S\equiv-1\bmod p\), with no contradiction. At \(u=0\) it similarly leaves \(J=C_1=0\). The terminal normalization initially lacks sufficient growth at prepared primes, and a zero-input branch needs construction. Hence this is not yet a smaller definition.
