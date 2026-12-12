# Local-to-global failures for the norm receiver

For the [one-parameter norm receiver](README.md), take either
\[
 c_1=16/17,\qquad c_2=3136/4097=56^2/(17\cdot241).
\]
For each scalar and each fixed integer \(M\ge1\), one can choose \(W\in\mathbf Q(\sqrt2)^\times\), with \(V=(W-1)^M/W^{M-1}\ne0\), so that the clamp has a point at every completion. At each prime of odd negative depth, \(V\) can be required to have one positive-depth slot and one polar slot, as in the intended comparison. Nevertheless neither clamp has a rational point for **any** \(W\): its norm and last square alone have no simultaneous rational solution.

In the second example \(0<c_2<1\), \(v_2(c_2)=6\), \(v_7(c_2)=2\), and \(c_2\) is a square at both places. The odd negative pole primes \(17,241\) are both \(17\bmod32\) and \(3\bmod7\). These are selected-style congruences, not the full prime-supplier conditions. In particular these examples are not values obtained with a carrier-forced \(W\) in the actual six-affine construction. They rule out inferring global realization merely from the local clamp conditions, not the prospective ten-variable construction itself. The final section strengthens this to six certified ray/order primes using a second descent.

## The necessary genus-one curve and its local points

Put \(K=\mathbf Q(\sqrt2)\). The two necessary equations, for \(\gamma=a+b\sqrt2\), are \(N\gamma=c\) and \(N(1+1/\gamma)=t^2\). The latter gives \(2a=ct^2-c-1\); substituting into the former gives
\[
 C_c:\qquad 8b^2=c^2t^4-2c(c+1)t^2+(c-1)^2 .
\tag{1}
\]
Conversely this substitution recovers \(\gamma\) since \(c\ne0\). The quartic is smooth after projective normalization, with four distinct geometric branch points for \(c\ne0,1\).

At a split odd prime, in the norm-torus coordinate \(x=\gamma_1\) the last square function is
\[
 f_0(x)=\frac{(x+1)(x+c)}{cx}.
\]
It has a simple zero at \(x=-1\), hence attains arbitrarily small nonzero squares over the local field. For either chosen \(c\), every inert odd prime has \(c\) a unit with \(c\not\equiv1\pmod p\): the pole primes split, and \(c-1\) has numerator \(-1\) or \(-31^2\), with 31 split. The reduction of the double cover for \(f_0\) then has genus one, with distinct branch points \(0,\infty,-1,-c\). Frobenius swaps \(0,\infty\) and \(-1,-c\), so none of these points is rational in the inert reduction. The Hasse bound gives a smooth residue-field point away from all four, which lifts by Hensel. At 2, both scalars are squares and \(\gamma=\sqrt c\) rational locally works. At the real place positive split slots for \(\gamma\) work.

These local choices initially solve the full clamp at \(V=0\). At the finitely many places of size at most 10000 other than the odd pole primes, keep its solutions by taking \(W\) sufficiently close to one (with the base points chosen away from zero tests and denominators). At each pole prime use weak approximation on the two slots to make one slot of \(W\) close to one and the other polar. This gives the desired valuations of \(V\), and the prepared local choice \(\gamma_{\rm fail}=p^2,\ \gamma_{\rm pass}=c/p^2\) works as in Section 4 of the [local theorem](README.md). Weak approximation on \(K\) imposes all these conditions with one \(W\ne0,1\). At larger finite primes \(c\) is a unit, so the unit analysis of that theorem works for this \(V\), regardless of new poles. At the real place positive split \(\gamma\) of product \(c\) can avoid the denominators. Thus the counterexamples are not restricted to the degenerate score \(V=0\).

## No rational point on either quartic

The Jacobian of \(b^2=A t^4+B t^2+D\) has model \(y^2=x(x^2-2Bx+B^2-4AD)\), by the binary-quartic invariant formula (see [Fisher, *The invariants of a genus one curve*](https://arxiv.org/abs/math/0610318)). For (1), this gives \(x(x+c/2)(x+c^2/2)\); square scaling by \(4/c^2\) gives \(x(x+2)(x+2/c)\). The two Jacobians can thus be written
\[
 E_1:\ y^2=x(x-2)(x-34),\qquad
 E_2:\ y^2=x(x+6272)(x+8194).
\]
The following computations show that both have just four rational points.

For \(E_1\), the short equation has coefficients \(-364,-2640\) and is the quadratic twist by \(2\) of the short model \(-91,-330\) of [17.a2](https://www.lmfdb.org/EllipticCurve/Q/17/a/2). The integral model \([1,-1,1,-6,-4]\) of that curve has discriminant \(17^2\) and good reduction at 2. At 2 its twist is by the character of conductor exponent three; the twist has conductor exponent six and local sign \(+1\). At 17 the node of \(E_1\) has tangent coefficient \(-2\), a square, so the reduction is split multiplicative. All other finite primes are good. Thus its conductor is 1088 and global root number \(+1\).

For \(E_2\), the untwisted model \(x(x+3136)(x+4097)\) becomes \(Y^2+XY=X^3+1808X^2+803012X\) under \(x=4X,\ y=8Y+4X\). This has odd \(c_4\), discriminant depth four, and split tangents modulo 2. The ramified quadratic twist of this split multiplicative representation has conductor exponent six and root number \(+1\). Concretely, the two ramified characters of the twisted special representation contribute twice the conductor exponent of the character and the product of their root numbers is \(\chi_2(-1)=1\) (also \(-1=N(1+\sqrt2)\)). The same ramified-character calculation applies to the two unramified characters in the good-reduction case above. See [Rohrlich, *Variation of the root number in families of elliptic curves*, Proposition 3(ii)](https://www.numdam.org/article/CM_1993__87_2_119_0.pdf) and [*Galois theory, elliptic curves, and root numbers*](https://www.numdam.org/item/CM_1996__100_3_311_0/). The odd bad primes of \(E_2\) are \(7,17,241,31\). Tangents are split at the first three (unit coefficients \(8194\bmod7\) or \(6272\)), and nonsplit at 31 (coefficient of squareclass \(-2\)). They are multiplicative, with conductor exponent one. Hence its conductor is \(56{,}899{,}136\) and the global sign is \(+1\).

For each conductor \(N\) let \(q=\exp(-2\pi/\sqrt N)\). Modularity and the sign \(+1\) give \(L(E,1)=2\sum_{n\ge1}a_nq^n/n\) by splitting the Mellin integral at \(1/\sqrt N\). Prime coefficients are computed from the reduction counts and the specified bad-prime signs; multiplicativity and the prime-power Hecke recurrence give the rest. The bound \(|a_n|\le d(n)\sqrt n\le2n\) gives tail at most \(4q^{B+1}/(1-q)\) after \(B\) terms. The accompanying checker uses integer arithmetic:

* For \(1088\), elementary exponential bounds give \(4/5<q<5/6\). Among terms through 20, the only negative coefficient is \(a_9=-3\). Hence \(L(E_1,1)\ge 2(4/5)-(2/3)(5/6)^9-24(5/6)^{21}>0\).
* For \(56{,}899{,}136\), \(7543<\sqrt N<7544\) and \(3.14159<\pi<3.14160\) give \(0.999167<q<0.999168\) by \(1-x\le e^{-x}\le1-x+x^2/2\) for the positive \(x=2\pi/\sqrt N\). The checker rounds outward on 12000 terms at scale \(10^{25}\), includes the geometric tail, and gives \(9.2569134205092022145794473\le L(E_2,1)\le9.719779975429864142593937\).

Modularity and [Kolyvagin's rank-zero theorem](https://doi.org/10.1070/IM1989v032n03ABEH000779) give algebraic rank zero. For both curves \(\#E(\mathbf F_3)=\#E(\mathbf F_5)=4\), so the prime-to-reduction-characteristic injections bound the full torsion by four; full rational two-torsion attains it.

Finally, any rational point on (1) is finite with \(t,b\ne0\): at \(t=0\) or infinity rationality would require \(2\) square, and \(b=0\) requires \(c\) square. The two sign changes give four points. The reciprocal symmetry \((t,b)\mapsto((c-1)/(ct),(c-1)b/(ct^2))\) produces four more, since overlap would require \(t^2=(1-c)/c\), at which the right side is \(-4c(1-c)<0\). A genus-one curve with a rational point is isomorphic over \(\mathbf Q\) to its Jacobian, contradicting the four-point count. Therefore (1), and hence the clamp for each of these scalars, has no rational point.


## A six-prime example certified by a second descent

The same local-to-global failure occurs with six odd poles at previously [certified Gaussian ray and separated point-order primes](../frozen_one_pole_BB_descents_20261212/affine_packet_descent.md). Put
\[
\begin{split}
 \{q_i\}&=\{144497,1600721,1876241,4839761,7793873,11888369\},\\
 n&=\prod_i q_i=194608861506132882412816326313769820769,\quad a=84,\quad c=a^2/n,\\
 p&=n-a^2=194608861506132882412816326313769813713 .
\end{split}
\]
The six valuations of \(c\) at the \(q_i\) are \(-1\); it is square at 2 and 7 with depths 4 and 2, respectively. All six primes split in \(K\). The extra prime \(p\equiv1\bmod8\) also splits in \(K\), and \(c-1=-p/n\), so the inert and split local arguments above apply without change. Weak approximation on \(W\) now prescribes the passing/polar slots at all six \(q_i\). These primes, despite their individually verified colors, are not a single affine packet of the actual construction; the cited computation notes that they do not form the required common-center progressions.

To rule out a rational point without a large conductor computation, write \(E:y^2=x(x+2a^2)(x+2n)\). The Kummer class \(\Lambda=(1,2,2)\), in the order \(x,x+2a^2,x+2n\), is exactly the two-covering (1). Indeed on the homogeneous covering use
\[
 u_1^2+2a^2t_0^2=2u_2^2,\qquad
 u_1^2+2nt_0^2=2u_3^2,\qquad x=u_1^2/t_0^2 .
\]
On \(t_0=1\) set \(\rho=u_3+u_2\ne0\); then \(u_3-u_2=p/\rho\) and
\[
 2(\rho u_1)^2=\rho^4-2(n+a^2)\rho^2+p^2.
\]
Substituting \(\rho=at\), \(\rho u_1=2nb\) gives (1), and the displayed changes are birational. In particular \(\Lambda\) is locally soluble.

The class \(\Lambda'=(1,p,p)\) is also locally soluble. At \(2\) it is trivial since \(p\equiv1\bmod8\). At every \(q\mid n\), \(p\equiv-a^2\pmod q\) is square, and at \(3,7\) the integer \(n\), hence \(p\), is square locally. At the real place \(p>0\). At \(p\) itself use \(x=-2a^2+p/4\). Its first coordinate is a square unit since \(-2\) is square modulo \(p\); the latter two coordinates are \(p/4,9p/4\). At any other finite place the curve has good reduction and the triple consists of units. There all unramified Kummer triples occur: the Kummer map factors through good reduction and \(E(\mathbf F_q)/2E(\mathbf F_q)\) has order four since the full two-torsion is rational. The local unramified subgroup likewise has order four.

The [Cassels pairing for full rational two-torsion](https://doi.org/10.1515/crll.1998.001) pairs these classes by the product of \((L_2L_3,p)_v\), where \(L_2,L_3\) are tangent forms from the conics with indices 2 and 3 of the covering of \(\Lambda\). Here use the integer norm identity
\[
 n=A^2-2B^2,\qquad A=131261697194717030129,\quad B=92290368644110019544 .
\]
On the two displayed homogenized conics, tangent sections \((t_0,u_1,u_3)=(1,2B,A)\) and \((t_0,u_1,u_2)=(1,0,a)\) give
\[
 L_2=A u_3-B u_1-nt_0,\qquad L_3=u_2-at_0 .
\]
Where \(p\) is a square the Hilbert factor is trivial. At good odd primes other than \(p\) it is also trivial: normalize projective covering coordinates to be integral primitive. The projected conic coordinates are still primitive by the other diagonal equation, and each unimodular tangent meets its smooth conic in twice the section, so its evaluation has even valuation away from exact zero (choose the local point off the tangent). Hensel and smoothness allow the latter avoidance. Thus only the factor at \(p\) remains.

At \(p\), take \(t_0=0,u_2=u_3=1,u_1=\sqrt2\). The tangent product is \(A-B\sqrt2\), a unit. Its quadratic character at \(p\) is the same as that of \(A+a\): if \(d=A-B\sqrt2\), then \(d(1+a/d)^2=2(A+a)\) modulo \(p\), by \(n\equiv a^2\). Here \(A+a\) is nonzero and \(2\) is square modulo \(p\). Exact modular exponentiation gives \((A+a)^{(p-1)/2}\equiv-1\pmod p\). Hence the pairing is nontrivial. The image of rational points is in the kernel of the Cassels pairing, so this excludes a rational point on (1). The attached checker verifies the needed primality by a Pocklington chain (and trial division at its bottom), the norm identity, and the modular sign.

For the exact coefficient, tail, reduction, primality and symbol checks, run `node papers/pole_parameters/gamma_clamp_local_20261212/check_hasse.mjs`.
