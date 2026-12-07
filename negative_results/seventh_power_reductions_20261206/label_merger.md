# A polynomial input label cannot serve as the moving scalar index

Consider the [seventh-power scalar circuit](../../computation/seventh_power_scalar_20261206/README.md), with
\[
 K=\mathbb Q(\sqrt2),\quad y(x)=2401+5145\,2^{20}x^2,\quad
 r(y)=y(y-1)(32y+343),\quad R=7\cdot193^{2N+1}r/(r-e),
 \qquad e=45441143/13824 .
\]
The successful scalar slot above an odd positive valuation of \(R\) has a formal reference \(H\) and positive valuation of \(2z(Q)/z(H)\), where \(Q\) is the scalar point. The fixed coefficient exponent \(N\) may be chosen arbitrarily before the input. The carrier \(E/K\) has rational two-torsion and good reduction outside a fixed finite set.

**Proposition.** Suppose a proposed merger gives a finite menu of scalar points on integer inputs. Choose a positive even integer \(D\) divisible by the orders of all allowed torsion translations. After multiplication by this \(D\), assume each candidate satisfies
\[
 [D]Q_i(x)=[F_i(x)]P_i+P_i',\qquad F_i\in\mathbb Q[X],\quad F_i(\mathbb Z)\subseteq\mathbb Z,
\]
where \(P_i\) is a fixed nontorsion point and \(P_i'\) a fixed point on the carrier. This includes half-index polynomials after clearing the fixed index factor and arbitrary choices from a finite torsion menu before multiplication by \(D\). Suppose the right sides are simultaneously nonidentity at some integer \(x_*\). This holds for any finite menu of nonconstant label polynomials, since a nontorsion generator admits at most one integer coefficient giving the identity after a fixed translation. Then there is an infinite arithmetic progression of integer inputs rejected by every candidate. In particular, multiplying the input label by any fixed polynomial multiple of arbitrary fixed powers of \(r(y(x))\) does not justify using it as the scalar growth label.

**Proof.** The factor \(D\) kills the allowed torsion translations and the order-two exceptional residue of the scalar gate. The nonzero growth-index guard excludes a purely torsion scalar label.

Choose a sufficiently large prime \(p\equiv1\pmod {840}\). Such primes avoid any prescribed finite set: for \(t\) a sufficiently large multiple of 840 and of the prescribed primes, any prime divisor of \(\Phi_{840}(t)>1\) is outside this set since \(\Phi_{840}(0)=1\), and the multiplicative order of \(t\bmod p\) is 840 since \(p\nmid840\). Exclude the primes of bad reduction, the scalar exceptions, 193, and the fixed coefficient denominators. Also exclude every rational prime below a place where any of the fixed nonidentity points \([D]Q_i(x_*)\) reduces to the identity. Each fixed affine point has only finitely many such primes.

The prime \(p\) splits in \(K\), and \((-105/p)=1\) by quadratic reciprocity. The equation \(y(x)=0\bmod p\) therefore has a simple nonzero root: the squareclass of \(-2401/(5145\,2^{20})\) is \(-105\). Exactly one lift of that root modulo \(p^2\) still annihilates \(y\). Choose a different lift \(b\). For \(x\equiv b\bmod p^2\), we have \(v_p(y(x))=v_p(r(y(x)))=v_p(R)=1\), since the other two contact factors, \(e\), and \(7\cdot193^{2N+1}\) are units at \(p\).

At each place \(w\mid p\), the order \(m_w=\#\widetilde E_w(\mathbb F_p)\) is even, by nontrivial two-torsion, and is strictly below \(2p\) by Hasse's bound for large \(p\). Hence \(p\nmid m_w\). Let \(m\) be the least common multiple of the slot orders and let \(d\) clear all the coefficients of the \(F_i\). The Chinese remainder theorem gives an infinite progression
\[
 x\equiv b\pmod {p^2},\qquad x\equiv x_*\pmod {dm}.
\]
For every \(i\), the identity for differences of integer polynomials applied to \(dF_i\) gives \(F_i(x)\equiv F_i(x_*)\pmod m\). Therefore all \([D]Q_i(x)\) reduce to the corresponding \([D]Q_i(x_*)\) at both slots, and none reduces to the identity.

On the other hand, at the successful slot the reference is formal, so \(v_w(z(H))>0\). The scalar ratio forces \(v_w(z(Q_i))>0\). On the good short model \(Y^2=X^3-d_0^2X\), a nonformal such point has integral affine coordinates and its abscissa has positive valuation, since \(z=-X/Y\). Its residue must then be \((0,0)\). Thus at this slot \(Q_i\) is formal or reduces to the zero-abscissa two-torsion point. Either alternative makes \([D]Q_i(x)\) formal, a contradiction. The old point guards cover the undefined affine ratios. This proves the proposition.

The obstruction is the reduction order, which is prime to the scalar prime in this progression. Divisibility of the proposed input label by high powers of the scalar prime cannot supply it. Adding a multiple of the already-formal reference leaves the residue unchanged in the successful slot. Constructions using a further freely chosen index, a different moving-prime gate, or a different witness preparation lie outside this proposition.
