# An elementary obstruction for the paired-square fiber at 112/1521

There is no rational triple \((s,Y,Z)\) with

\[
Y^2=1+\tfrac{112}{1521}(s^2-1),\qquad
Z^2=1+\tfrac{112}{1521}(s^2-4).
\]

Indeed, put \(x=28s,\ y=39Y,\ z=39Z\) and homogenize with \(t\). A rational solution would give a primitive integral quadruple satisfying

\[
x^2=7y^2-9863t^2,\qquad y^2-z^2=336t^2. \tag{1}
\]

The case \(t=0\) gives only the zero quadruple since 7 is nonsquare. Define the four integral linear forms

\[
F_\pm=5y-2z\pm84t,\qquad G_\pm=39y-4x\pm1409t.
\]

On (1), direct multiplication gives

\[
F_+ F_-=(2y-5z)^2,\qquad 7G_+G_-=(39x-28y)^2. \tag{2}
\]

Choose one nonzero \(F\) and one nonzero \(G\) from the respective pairs and set \(N=FG\). At most one member of each pair can vanish because \(t\ne0\).

**Odd valuations.** For every odd \(p\notin\{3,7,1409\}\), the pair \(F_+,F_-\) cannot vanish simultaneously modulo \(p\). Otherwise their difference forces \(t=0\bmod p\), whence \(y=\pm z\) and \(5y-2z=0\bmod p\). As \(p\nmid21\), this implies \(y=z=x=0\bmod p\), violating primitivity. Likewise, simultaneous vanishing of the \(G\) pair forces \(t=0\bmod p\), \(39y=4x\) and \(x^2=7y^2\bmod p\). As \(39^2-16\cdot7=1409\), all four coordinates again vanish modulo \(p\). It follows from (2) that every nonzero member of either pair has even valuation at every such prime. When the opposite member is exactly zero the chosen member is a unit by the same primitivity check.

**The prime 2.** The coordinate \(t\) is odd. If \(t\) is even and \(y\) even, all coordinates are even. If \(t\) is even and \(y\) odd, then \(x^2\equiv3\) or \(7\pmod8\), both impossible. For each pair, the valuations of its two nonzero members agree modulo two by (2). If one member vanishes, use its nonzero mate. When \(y\) is odd, so is \(z\), hence \(F\) is odd. Both \(G\) forms are even and their difference has valuation one, so the smaller of their valuations is one. When \(y\) is even it must be divisible by 4, since \(y\equiv2\pmod4\) would give \(x^2\equiv5\pmod8\). Write \(y=4u,\ z=4v\), using (1) for the second divisibility. Then \(u^2-v^2=21t^2\), giving \(u\) odd and \(v\) even modulo four in the sense that their squares are respectively 1 and 0. Both \(G\) forms are odd. The two integers \(F_\pm/4=5u-2v\pm21t\) are even and their difference has valuation one, so the smaller valuation of the original pair is three. In all cases \(v_2(N)\) is odd.

Consequently the squareclass of \(N\) lies among \(\pm2\cdot3^i7^j1409^k\) for \(i,j,k\in\{0,1\}\). The 37-adic unit part \(37^{-v_{37}(N)}N\) must be a nonsquare modulo 37. Indeed, \(-1,3,7,1409\) are nonzero squares there, as \(6^2=-1, 15^2=3,9^2=7,1409=3\bmod37\). Euler's criterion gives \(2^{18}=-1\bmod37\).

**The prime 37.** Equations (1) instead give \(x=\pm9z\) and \(y^2-z^2=3t^2\bmod37\). The triple \((t,y,z)\) is nonzero modulo 37 by primitivity. The conic parametrization gives

\[
(t,y,z)=\lambda(2ab,\ a^2+3b^2,\ a^2-3b^2),\quad \lambda\ne0,\ (a,b)\ne(0,0)
\]

over \(\mathbb F_{37}\). For \(y+z\ne0\) take \(a=1, b=t/(y+z), \lambda=(y+z)/2\). For \(y+z=0\) take \(a=0,b=1,\lambda=y/3\). Substitution gives

\[
F_\pm=3\lambda(a\pm10b/3)^2,\qquad
G_\pm=\begin{cases}3\lambda(a\pm b)^2& x=9z,\\ \lambda(a\pm3b)^2& x=-9z.\end{cases}
\]

At least one member of each pair is a unit at 37. Select two unit members there. Their product is square modulo 37 by these formulas and the fact that 3 is square. The same holds for the 37-adic unit part of the original \(N\), since switching between two nonzero mates preserves its unit squareclass by (2) and the fact that 7 is square modulo 37. This contradicts the preceding paragraph.

The argument uses only elementary arithmetic. The companion checker verifies both tangent polynomial identities, enumerates all needed residues modulo 64 and 37 as an independent finite check, and confirms the quadratic character values. The obstruction applies to this particular simultaneous-square requirement. It does not assert an obstruction for an unrestricted product-square requirement.
