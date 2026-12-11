# Rational sections with more than one pole

**Theorem.** Let \(K\) be a field of characteristic zero, \(n\ge4\), and \(\mu\in K(z)\) have degree at least two as a rational map. If \(F,G\in K(Y)\) satisfy
\[
 \mu(G)=F^n+Y,
\]
then \(G\) has degree one. Equivalently, the only such sections come from
\[
 \mu=A^n+L,\qquad A\in K(z),\quad L\in\mathrm{PGL}_2(K):
 \qquad G=L^{-1}(Y),\quad F=A(G).
\]
The restriction \(\deg\mu\ge2\) is essential: for a Möbius \(\mu\), one can take \(G=\mu^{-1}(F^n+Y)\) with arbitrary \(F\). The restriction \(n\ge4\) is also necessary, as the [cubic example](single_pole_polynomial_sections.md#3-a-phase-multiplicity-identity-rules-out-equality) shows.

The result gives an unconditional obstruction to nonlinear rational substitutions of the stated form. It does not bound the degree of algebraic sections, nor claim a variable-count reduction.

## 1. Off-diagonal cover and ramification inequality

Extend constants to an algebraically closed field. Suppose \(d=\deg G>1\), put \(M=\deg\mu\ge2\), and let \(m_1,\ldots,m_s\) be the pole orders of \(\mu\). The composition has a pole at \(Y=\infty\), because \(F^n+Y\) does. There are two possibilities:
* In the ordinary case \(F\) has a pole at infinity. All poles of \(\mu\circ G\) then have orders exactly \(n\) times the corresponding poles of \(F\), and \(D=\deg F=Md/n\).
* In the exceptional case \(F\) is finite there. The composition has a simple pole, so \(G\) is unramified at infinity over a simple pole \(z_*\) of \(\mu\), and \(D=(Md-1)/n\). Every other point over \(z_*\) has ramification index divisible by \(n\). In particular \(d\equiv1\bmod n\) and \(d\ge n+1\).

Take the disjoint smooth normalizations of the off-diagonal components of \(G(Y_1)=G(Y_2)\); all are curves, and both projections from each component have the same degree \(h\) because their compositions with \(G\) agree. Their degrees \(h\) sum to \(d-1\). On one component let \(F_i=F(Y_i)\), \(H=F_2/F_1\). Then
\[
 (H^n-1)F_1^n=Y_1-Y_2.
\]
Write \(\mathcal L\) for the sum \(2g-2\) over all these smooth components, and \(N_\mu\) for the total number of their points above all poles of \(\mu\).

In the ordinary case \(F_1,F_2\) have identical polar divisors of degree \(hD\), so \(\deg H\le hD\). It is nonconstant: if its constant value has \(n\)-th power one, the component is diagonal; otherwise \(Y_1-Y_2\) would have pole degree \(nhD=Md h>2h\), impossible. At a shared pole of depth \(e\), \(H\) is a unit with \(n\)-th root of unity residue, and its ramification contribution is at least \(ne-1\), less any pole depth of \(Y_1-Y_2\). The total loss from this last term on the component is at most \(2h\). Summing the lower bound on ramification and using Riemann–Hurwitz for \(H\) gives
\[
 (n-2)Md/n\le 2+\frac{N_\mu+\mathcal L}{d-1}.                 \tag{1}
\]

In the exceptional case no off-diagonal component passes through \((\infty,\infty)\), by the unramified local inverse of \(G\) there. At a point with \(Y_1=\infty\), the common \(z=G(Y_i)\) approaches \(z_*\) with order equal to the pole depth of \(Y_1\). It follows that \(F_2\) has a pole of that depth divided by \(n\), and \(F_1\) is finite. The same holds with the indices reversed. Thus on each component the one-sided pole mass is \(h/n\) in each direction, the shared pole mass is \(hD-h/n\), and \(\deg H\le hD+h/n\). Here \(H\) is nonconstant by the different polar divisors. At shared poles both \(Y_i\) are finite, so there is no loss from \(Y_1-Y_2\). If the fiber of \(G\) at \(z_*\) contains \(r\) points besides infinity, the number of unshared places over all the off-diagonal components is \(2r\): for each such point, pairing with the unramified infinity branch gives one normalized point in each order. The total ramification contribution from shared poles is at least \(n(d-1)D-(d-1)-N_\mu+2r\). Riemann–Hurwitz bounds total ramification by \(2(d-1)(D+1/n)+\mathcal L\). Substituting \(D=(Md-1)/n\) gives (1) with an additional term \(-2r/(d-1)\) on the right, which may be dropped.

For a base point \(z\), let \(\beta_z=d-\#G^{-1}(z)\) and let \(\Delta_z\) be the ramification of the total off-diagonal cover there. The local inertia permutation on the \(d\) sheets of \(G\) has index \(\beta_z\), meaning the number of sheets minus the number of cycles. Its action on ordered distinct pairs has index \(\Delta_z\). A transposition on the sheets acts as \(2d-3\) transpositions on the ordered pairs, and the index of a product is at most the sum of indices (the index is the minimal transposition length). Hence \(\Delta_z\le(2d-3)\beta_z\). Since the total off-diagonal cover has degree \(d(d-1)\),
\[
 N_\mu+\mathcal L=(s-2)d(d-1)+\sum_{z\notin\operatorname{Pole}(\mu)}\Delta_z.
\]
Indeed the contributions over poles cancel when adding the point count to the Riemann–Hurwitz sum. Putting \(\beta=\sum_{z\in\operatorname{Pole}(\mu)}\beta_z\) and \(\sum_z\beta_z=2d-2\), inequality (1) becomes
\[
 \frac{(n-2)Md}{n}\le
 (s+2)d-4-\left(2-\frac1{d-1}\right)\beta.                   \tag{2}
\]

## 2. At least two poles are impossible

For a pole of order \(m\), let \(a_m=1-\gcd(n,m)/n\). Except at the distinguished infinity point in the exceptional case, the ramification indices of \(G\) over this pole are multiples of \(n/\gcd(n,m)\). Thus \(\beta\ge d\sum_i a_{m_i}-\eta\), with \(\eta=0\) in the ordinary case and \(\eta=1-1/n\) in the exceptional case. Define
\[
 \gamma_m=1-2a_m-\frac{(n-2)m}{n}
 =-1+\frac{2\gcd(n,m)-(n-2)m}{n}\le-1
\]
for \(n\ge4\). By (2) we must have
\[
 0\le \left(2+\sum_i\gamma_{m_i}\right)d-4+
 \frac{d}{d-1}\sum_i a_{m_i}+\left(2-\frac1{d-1}\right)\eta.   \tag{3}
\]
If \(s\ge2\), the right side is strictly negative. In the ordinary case use \(d\ge2\), \(d/(d-1)\le2\), and \(a_m\le1-1/n\): the bound is \((2-s)2-4+2s(1-1/n)=-2s/n\). In the exceptional case \(d\ge n+1\) and \(d/(d-1)\le1+1/n\), giving the bound
\[
 (2-s)d-4+s(1-1/n^2)+2(1-1/n)\le -2/n-2/n^2.
\]
This eliminates multiple poles.

## 3. One pole and the remaining low degrees

If \(s=1\), move the pole to infinity by a Möbius change of \(z\); then \(\mu\) is polynomial of degree \(m=M\ge2\), and there is no exceptional case. When \(n\mid m\) the [single-pole theorem](single_pole_polynomial_sections.md) already excludes \(d>1\). For \(n\nmid m\) and \(m\ge3\), one has \(\gamma_m\le-2\). For \(n=4\), use \(\gcd(4,m)\le2\) and \(m-\gcd(4,m)\ge2\). For \(n=5\), check \(m=3,4\) directly and use \((n-4)m\ge n\) for \(m\ge5\); the latter bound also works for every \(n\ge6,m\ge3\). Then (3) is strictly negative, since its first term is nonpositive and \(d/(d-1)a_m<2\).

Finally a degree-two polynomial is \(P(z)^2+b\) after extending constants, with \(P\) affine. If such a section existed, on the rational base change \(w^{2n}=Y-b\) the functions \(P(G)/w^n,F/w^2\) would give a map to the smooth projective curve \(U^2-V^n=1\) of positive genus. That map is constant. The function \(F\) cannot be identically zero or constant by \(\deg\mu\ge2\), and a nonzero constant value of \(F/w^2\) contradicts \(F\in K(Y)\). This eliminates the last case and proves \(d=1\). The equivalence and descent over the original constants now follow from \(L=G^{-1}\), \(A=F\circ G^{-1}\).

## 4. A genuinely multipole cubic example over \(\mathbb Q\)

The bound \(n\ge4\) is sharp even if \(\mu\) is required to have more than one pole. Set
\[
 t=-Y/6,\qquad z=t-\frac{2}{9t},\qquad v=t+\frac{2}{9t},\qquad
 P=z^2+\frac23,\qquad Q=z^3+z,\qquad F=\frac{Q+v}{P}.
\]
Then \(v^2=z^2+8/9\) and \(P^3=Q^2+v^2/3\). The involution \(t\mapsto-2/(9t)\) fixes \(z\) and negates \(v\). Moreover \(Y=-3(z+v)\); the odd part in \(v\) of \(F^3\) is \(3v\). Thus \(F^3+Y=\mu(z)\) with
\[
 \mu(z)=\frac{Q^3+3Q(z^2+8/9)}{P^3}-3z.
\]
At either zero of \(P\), \(v^2=2/9\), \(Q^2=-v^2/3\), and \(Q(Q^2+3v^2)\ne0\). Both zeros therefore give triple poles. At infinity the leading behavior is \(z^3\), giving a third triple pole. This is a degree-nine rational \(\mu\) with a genuine nonlinear rational section \(G(Y)=z\) of degree two.

The ramification comparisons use the [tame Riemann–Hurwitz formula](https://stacks.math.columbia.edu/tag/0C1B). No conjectural arithmetic input is used.
