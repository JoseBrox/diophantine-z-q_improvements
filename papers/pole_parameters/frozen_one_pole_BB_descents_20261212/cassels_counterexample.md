# Both choices fail even with squarefree class seven

The prepared scalar \(e=448/1681=7(8/41)^2\) has \(v_2(e)=6\), \(1-e=9\cdot137/1681\) and \(1+e=2129/1681\). The [two frozen tests](README.md) are everywhere locally soluble, but neither has a rational solution. This example differs from the [elementary certificate](double_counterexample.md): the target class can lift to the full 2-Selmer group, and a Cassels pairing excludes every lift.

The twists in the descent condition are \(E_N:y^2=x^3-N^2x\) with \(N=7p\), for \(p=137,2129\). The required \(x\)-squareclass is \(7\). Use Selmer triples \((d_1,d_2,d_3)\) in coordinate order \((x-N,x+N,x)\). The conics in the corresponding covering are
\[
 H_1:-Nt^2+d_2u_2^2-d_3u_3^2=0,\qquad
 H_2:-Nt^2+d_3u_3^2-d_1u_1^2=0,\qquad
 H_3:2Nt^2+d_1u_1^2-d_2u_2^2=0.
\]
Use the Monsky matrix and the Cassels pairing in [Zhang, Sections 2.1–2.2](https://zhangshenxing.github.io/publications/Zhang2025.pdf).

A triple modulo rational 2-torsion has representatives whose entries are positive odd divisors of \(N\). The torsion translations multiply the third squareclass by one of \(1,N,-N,-1\), so a normalized triple arising from \(x\)-class \(7\) has third entry \(7\) or \(p\). For either prime, \(p\equiv1\bmod8\) and \((7/p)=1\). Thus the Monsky matrix in prime order \((7,p)\) has just one nonzero entry, the first diagonal entry in the \(d_1\) block: \(A_N=D_{N,2}=0\) and \(D_{N,-2}=\operatorname{diag}(1,0)\). Hence the candidates in the pure Selmer group are
\[
 \Lambda_j=(1,j,j),\quad \Lambda_j\Lambda',\qquad j=7,p,\quad
 \Lambda'=(p,p,1).
\]
We test all four by pairing with \(\Lambda'\). The pairing is alternating, so multiplication by \(\Lambda'\) does not change the result. The image of rational points is in the radical of the Cassels pairing.

For \(\Lambda_7\), divide \(H_1,H_2\) by \(7\). Tangents from rational conic points are
\[
 L_1=u_2-u_3,\qquad L_2=-pt+Uu_3-Vu_1,
 \qquad U^2-7V^2=p .
\]
Here \((U,V)=(12,1)\) for \(p=137\) and \((48,5)\) for \(p=2129\). Use the local covering point \(t=0,\ u_3=1,\ u_2=-1,\ u_1=\sqrt7\) at \(p\), with the sign giving \(u_1\equiv-U/V\bmod p\). Then \(L_1L_2\equiv-4U\bmod p\).

For \(\Lambda_p\), divide the first two conics by \(p\). The first tangent is again \(L_1\), and the second is \(L_2=-7Tt+Uu_3-Vu_1\) from \((t,u_3,u_1)=(T,U,pV)\) with \(U^2-pV^2=7T^2\). Use \((T,U,V)=(1,12,1)\) or \((5,48,1)\), respectively. Take \(t=1,\ u_1=0,\ u_3=\sqrt7,\ u_2=\sqrt{14}\) at \(p\). The residues \((u_3,u_2)=(-12,39)\) or \((842,273)\) give \(L_1L_2\equiv108\) or \(1508\), respectively. These roots lift by Hensel. The [exact check](check.mjs) verifies primality and that \(U\) and these latter residues are nonsquares at the relevant prime. Since \(-1\) is a square at \(p\), both choices of \(\Lambda_j\) give local Hilbert symbol \((L_1L_2,p)_p=-1\).

At the real place and at \(2,7\), \(p\) is a local square. At any other finite place \(\ell\ne p\), each of the first two conics is unimodular and the rational tangent base point can be taken primitive with the indicated integral coefficients. The conic projection of a primitive local covering point is primitive: if all its three coordinates vanish modulo \(\ell\), one of the other covering equations forces the fourth to vanish. Consequently a tangent value is either a unit or has even order. For the latter assertion, if the reduction lies on the tangent it is the tangency point; unimodular hyperbolic coordinates at that conic point give the form \(2xy+a z^2\), with the complementary coordinate a unit. The tangent coordinate then has even valuation. Choose local points off the exact tangent zeros. Since the Hilbert symbol with the unit \(p\) is trivial at even order, all these places contribute \(+1\). The third tangent is irrelevant because the third coordinate of \(\Lambda'\) is 1.

The global pairing is therefore nontrivial for all four candidates, on both curves. No rational point on either \(E_N\) gives the needed class. This is a counterexample on the prepared scalar domain, not a claim that this scalar occurs in the six-prime packet.
