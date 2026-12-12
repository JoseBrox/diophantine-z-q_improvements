# A six-field secant chart with linear difference outputs

Use the generator in the [12 December audit](../../../docs/audits/compact_quartics_20261212/saturation.md) and the [translated secant theorem, §2](../../quartic_existence/quartic_abc68_20261117_v65.tex). Let \(K=\mathbf Q(\sqrt2),d_0=3-\sqrt2,D=d_0^2\). Write \(S(P)=y(P)/x(P)\) and \(f(P)=1/x(P)\) on \(E:y^2=x^3-Dx\) away from \(O,T_0=(0,0)\). For a nonzero literal input \(X\), use the existing scalar \(X_2=X^2\). The six field coordinates are \(s,t,h,w,a,z\). Put \(p=h+s+t\) and impose four field quadrics
\[
 a=hp,\qquad D(h+p)w=(s-t)h-t^2,\qquad z=w(s-t-Dw),\qquad a z=X_2^2.
\]
All of \(a,z,h,p,w\) are nonzero. Put \(F=hw, G=pw, d=aw\). Then \(pF=hG=d\), \(D(F+G)=(s-t)h-t^2\), and
\[
 d(s-t)-DFG=aw(s-t-Dw)=X_2^2.
\]
Thus these are exactly the old secant equations restricted to \(a\ne0\). Conversely on that restriction set \(w=F/h=G/p\) and choose \(z=w(s-t-Dw)\). This works at all tangencies and finite zero ordinates allowed by the restricted chart. The old secant proof recovers \(s=XS(U),t=XS(V),F=X^2f(U), G=X^2f(V)\), with \(U,V\ne O,T_0\) and \(A=U-V\ne O,T_0\). Its line-factorization identity gives the three **linear** outputs
\[
 a=X^2x(A),\qquad z=X^2 f(A),\qquad r=-h-t-Dw=X S(A).
\]
In fact the scaled ordinate is \(-(h+t)a-Dd=ra\). In particular \(r^2=a-Dz\), also directly by the four quadrics. Every canonical difference \([n]R\) for \(n\ne0\) is nontorsion and meets this restriction. The [zero lift](balanced.md) uses a separate specialization of the same four rows. The [checker](check_secant.py) verifies the polynomial identities and finite examples.
