# An odd-order Artin color for the quadratic rank-one carrier

Let \(K=\mathbb Q(\sqrt2)\), \(E:y^2=x^3-(3-\sqrt2)^2x\), and \(R=(1+\sqrt2,2\sqrt2)\). There is a nonempty Artin color in a finite Galois field unramified outside \(2,7\) that forces the following at each good rational prime in that color:
* The prime splits in \(K\), and its Gaussian generator \(\pi\) can be oriented so that \(\pi\equiv9\bmod16\) and \(\pi\equiv1+3i\bmod7\).
* The two residue elliptic curve cardinalities are the unordered pair \(d_\pm=\mathrm N(1\pm\pi)\), with \(v_2(d_+)=2,\ v_2(d_-)=6\).
* The reduction of \(R\) has **odd order in both embeddings**.

This supplies a concrete finite color for the [affine-linear packet theorem](README.md). Together with its odd-order separation, it lets a common reference index obey opposite \(h\) and \(h-1\) order congruences while retaining a fixed dyadic progression. It does not by itself establish the soundness of any defining polynomial.

## Exact choice of the color

Let \(\mathcal L\) be the compositum of \(K\), the Gaussian ray field at modulus \(16\cdot7\), and the splitting fields of the coordinates of the two finite schemes \([64]^{-1}R\) and \([64]^{-1}R^\sigma\) on the conjugate elliptic curves. Conjugation permutes these schemes, so \(\mathcal L\) is Galois over \(\mathbb Q\). Both curves have good reduction away from \(2,7\), and multiplication by \(64\) is finite étale on their good integral models there. Consequently \(\mathcal L/\mathbb Q\) is unramified away from \(2,7\).

Use the Frobenius conjugacy class at \(p=9649\) in \(\mathcal L/\mathbb Q\). This prime is split in \(K\), and \(9649=57^2+80^2\), with \(57+80i\) satisfying the stated Gaussian rays. At the two reductions the exact data are
\[
\begin{array}{c|c|c|c}
\sqrt2 & R & \#E(\mathbb F_p) & \operatorname{ord}(R)\\ \hline
7394 & (7395,5139)& 9536=2^6\cdot149 &149\\
2255 & (2256,4510)& 9764=2^2\cdot2441 &2441 .
\end{array}
\]
The [exact replay](check_odd_order.mjs) verifies primality, the Gaussian residue data, the two cardinalities by Legendre summation, and the odd orders by elliptic group multiplication.

In particular this Frobenius fixes a geometric point in each division fibre: multiplication by \(64\) is invertible on a group of odd order, and \(R\) belongs to that subgroup in both reductions. The condition of fixing a point in *each* fibre is invariant under conjugacy, including when conjugation swaps the fibres. For any odd good prime in the color, both reduced points \(R\) are therefore \(64\)-divisible over their respective residue fields. The Gaussian formula for the unordered pair of cardinalities follows from CM and the two opposite twists (see [Sun, §7.1](https://arxiv.org/html/2610.20691v5#S7.SS1)); the Gaussian ray gives the displayed dyadic valuations directly. Since the \(2\)-primary part of either residue group is killed by \(64\), a \(64\)-divisible element has odd order. This establishes the assertion about the actual point, not just the group order.

## Congruence compatibility and reference indices

Let \(D_0=2^L7^J\) be any conductor multiple for the maximal abelian subextension of the color field; the exponents here denote integers, with \(L\ge5,J\ge1\). There is no need to identify the minimal conductor. Prescribing a prime value \(p\equiv9649\bmod D_0\) gives the required abelian compatibility by definition of the chosen Frobenius. Extra Gaussian rays at other fixed odd primes are independent relative to the old ray field, since inertia at the new primes generates the new factors and the color field is unramified there. Their abelian constraints are exactly the indicated norm congruences. At \(3,5\), for example, the ray of \(i\) has norm \(1\), and both shifted norms equal \(2\).

For each selected prime the odd parts of \(d_+(p),d_-(p)\) annihilate \(R\) in the corresponding two slots. When the shifts have been separated as in the packet theorem (and there are no collisions at the fixed primes), these odd moduli are coprime across the opposed slots over the whole selected packet. Thus one may impose \(h\equiv0\) modulo the first list, and \(h\equiv1\) modulo the opposite list, together with a chosen dyadic residue of \(h\). This makes \(H=[h]R\) formal in the first slots and \(H-R\) formal in the opposite slots. This reasoning uses actual odd point orders, not an incorrect CRT between the full even cardinalities.

## An extracted-forms compatibility calculation

Here is the arithmetic at the fixed places for six distinct shifts of the form \(F-a_i,b_i\), with \(a_i,b_i\) fixed rational roots. Write \(y=N/(H D)\), where \(H\) is a fixed clearing constant and \(N,D\) are the two free integer parameters. The prime forms are \((N-HD\theta_i)/k_i\), where \(\theta_i\) is the corresponding shift; integrality of these forms is enforced by fixing residue classes for \(N,D\) in advance.

Choose large distinct auxiliary primes \(q,r\) of good reduction for the roots and their within-triple differences, with \(q\equiv5\bmod8\), \(qr\equiv1\bmod2^L\), and \(q,r\equiv1\bmod3\cdot5\cdot7^J\). Choose \(d_0\equiv2\bmod4\) positive, \(v_q(F)=-d_0\), \(v_q(H)=d_0\), and use \(k_i=1\) on the three \(F-a_i\) shifts and \(k_i=q^{d_0}\) on the three \(b_i\) shifts, except for one distinguished \(b_*\) with \(k_i=q^{d_0+1}r\). At \(q\), take \(D\) a unit and \(v_q(y-b_*)=1\). The three moving-shift numerators are already units; the \(b_i\) differences give exactly the prescribed \(q\) factors because the \(b_i\) are distinct modulo \(q\). At \(r\), take \(HD\) a unit, let \(v_r(y-b_*)=1\), and ensure \(F-b_*\not\equiv a_i\bmod r\). This gives exactly the desired \(r\) factor. At either large auxiliary prime, each nonzero resulting norm residue admits a Gaussian ray with both shifted norms units (at most four elements forbidden on a nonzero norm fibre).

For the dyadic congruences take both root triples divisible by \(2^L\), \(H,D\) units at \(2\), and \(v_2(F)=3\) fixed modulo \(2^L\). The lifting-the-exponent calculation gives \(v_2(q^{d_0}-1)=3\), so the prescriptions
\[
 HD\,F\equiv9649(q^{d_0}-1),\qquad N\equiv9649q^{d_0}\pmod{2^L}
\]
are possible. Every normalized prime form is then \(9649\bmod 2^L\), including the one with the extra \(qr\) factor. At \(7^J\) make \(F\) and the roots vanish and take \(N\equiv9649\); at \(3,5\) use the same zero shifts and \(N\equiv1\). Remaining fixed bad primes can be treated by \(D\) sufficiently divisible and \(N\) a unit, after clearing denominators in \(H\); at large primes each nonzero norm again has an allowable Gaussian ray. At all other primes \(D=0,N\ne0\) gives admissibility. Distinct shifts yield nonproportional linear parts, and ordinary positivity holds in an open real cone to the right of the largest shift.

This calculation presupposes the stated local conditions on \(F\). A source containing \(m^2\operatorname{Tr}(\lambda x([m]R))\) for integral \(m\ne0\) can impose fixed-place congruences by multiplying that part of the source by a fixed coefficient: \(m^2x([m]R)\) has valuation bounded below uniformly in \(m\) at each fixed completion. In a sufficiently deep formal disk the formal logarithm is isometric and its value is \(m\log R\) (extend the logarithm by a fixed finite-index multiple), so the quadratic pole is canceled by \(m^2\); off that disk the coordinate is bounded on the compact complement. This does not hold for the unweighted abscissa.
