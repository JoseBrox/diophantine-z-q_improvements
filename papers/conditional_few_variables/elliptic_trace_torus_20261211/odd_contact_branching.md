# Odd contact branching on a rational product graph

Let \(a,b\) be positive rational numbers, \(U\) indeterminate, and \(z,y\in\mathbb Q(U)^\times\) satisfy \(zy=U^2\). Assume neither \(z^2-a^2\) nor \(y^2-b^2\) vanishes identically. Set \(Q=-(z^2-a^2)(y^2-b^2)\). An odd branch is a point of the geometric parameter line at which the order of \(Q\) is odd, including poles.

**Theorem.** If \(ab\) is nonsquare, \(Q\) has an odd branch. More generally, over \(\overline{\mathbb Q}\) the only noncontact graphs with no odd branches have \(z/U=\pm\sqrt{a/b}\) or \(z/U=\pm i\sqrt{a/b}\). Furthermore a noncontact graph cannot have exactly two odd branches both contained in the set \(U/\sqrt{ab}\in\{0,\infty,1,-1,i,-i\}\), even over \(\overline{\mathbb Q}\).

Choose \(t=U/\sqrt{ab}\) and \(x=z/a\); then \(y/b=t^2/x\). Up to constant and square factors the contact squareclass is
\[
 (x^2-1)(x^2-t^4).
\]
Work over algebraically closed constants of characteristic zero. In the case of no odd branches this product is a square \(W^2\), and \((u,v)=(x^2,xW)\) is a point of
\[
 E_t:\quad v^2=u(u-1)(u-t^4).
\]
Its relatively minimal elliptic surface has \(I_8\) at \(0,\infty\), and four \(I_2\) at \(t^4=1\). This follows from the discriminant \(16t^8(1-t^4)^2\) and scaling \(u=t^4u',v=t^6v'\) at infinity. It is an elliptic K3 surface, and the trivial lattice already has rank \(2+7+7+4=20\). Thus the geometric Mordell–Weil rank is zero. Every component group is 2-primary, so an odd-order torsion point meets only identity components and has positive height unless it is zero.

The split halving criterion says that a point is twice a rational point only if all three differences from the roots, interpreted by their Kummer values at a root, are squares. Among the three nonzero 2-torsion points only \((0,0)\) is divisible by two; its halves have \(u=\pm t^2\). Neither is divisible again, since \(u-1\) is nonsquare. Thus all nonzero finite noncontact square-abscissa points have \(x=\pm t,\pm it\). Conversely each of these gives square contact class geometrically. The two imaginary ratios are not rational and the two real ones are rational only if \(ab\) is a square.

Now suppose the two odd branches are among the six singular-fibre parameters. Take a nonsquare representative \(D\) of the contact squareclass. Instead of \(E_t\), the same construction gives a point of the quadratic twist with roots \(0,D,Dt^4\), with \(u=Dx^2\). The two twisted singular fibres change from \(I_m\) to \(I_m^*\), each adding six to the Euler number and five to the trivial-lattice rank. The surface therefore has \(\chi(\mathcal O)=3\), \(h^{1,1}=30\) and trivial rank 30. Again the rank is zero and odd torsion is impossible. No nonzero 2-torsion is divisible by two: for the three roots the differences include, respectively, \(-D,D,Dt^4\), all nonsquare. The only possible finite abscissae are \(0,D,Dt^4\), which force \(x=0\) or an identically zero contact factor. This is a contradiction.

For elliptic surface invariants, the height formula and Shioda–Tate see [Schütt–Shioda, *Elliptic Surfaces*](https://arxiv.org/abs/0907.0298).

**Consequence for contact detection.** In the nonsquare case, if \(Q\) has no odd branch at \(U=\infty\), it has an odd branch away from both \(U=\infty\) and any one specified finite point \(U=u_0\): odd branches occur in an even number. In the parametrization \(U=u_0+1/\mu\) this gives a finite nonzero branch value of \(\mu\). This conclusion concerns contact branches; odd orders of the source expression or of \(\mu\) itself need not be odd orders of \(Q\).
