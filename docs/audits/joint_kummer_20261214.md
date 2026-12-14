# Two-product comparison obstruction and fixed-class Kummer rank jumps (2026-12-14)

Status: two proved local/geometric results and a constructive **squareclass-level** realization theorem. Neither establishes a smaller defining polynomial. All valuations are additive, with valuation of zero equal to infinity.

## 1. Affine closure including the comparison outputs

This strengthens Section 2 of the 13 December [joint-receiver continuation](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/22933a3447ca9ddd8a0dd1145baf57e51a069472/docs/audits/joint_receiver34_continuation_20261213.md). In particular it addresses the proposed loophole of including the comparison outputs in the affine closure. It does not revisit the already-refuted four-mark conic.

At an odd prime p suppose L_d,L_o,L_d+L_o,L_d-L_o are units, and impose
\[
 AP=L_d^2,\quad BT=L_o^2,\qquad
 AG+BY=R^2,\quad TG+PY=V^2,
\]
with score \(H=(L_d-L_o)^2-2RV+GY\). Assume that the terminal test forces \(v(H)\) to be even or infinity whenever \(e=v(AB)\) is odd. Write \(s=v(A), b=v(B), r=v(R), w=v(V)\), so \(e=s+b\), and \(\Delta=L_d^2-L_o^2\) is a unit.

**Lemma.** Under these assumptions at an odd-order place,
\[
 r>e/4,\qquad w>-e/4,\qquad
 v(G)>(b-s)/2,\qquad v(Y)>(s-b)/2.
\]
Indeed inversion gives
\[
 G=(PR^2-BV^2)/\Delta,\qquad Y=(AV^2-TR^2)/\Delta.
\]
The two competing valuations in each numerator differ by an odd integer when finite and have the same ordering threshold \(2(r-w)<e\). If at least one of R,V is nonzero, \(v(GY)=\min(4r-e,4w+e)\), a finite odd integer. With \(\alpha=r-e/4,\ \beta=w+e/4\), if their minimum is negative then \(4\min(\alpha,\beta)<\min(0,\alpha+\beta)\). Thus GY is the unique leading term of H, contradicting terminal parity (including H=0). Neither finite alpha nor beta is zero. This proves the first pair of bounds. If both outputs vanish, the invertible matrix gives G=Y=0 and the inequalities hold too. The inverse formulas give the last pair of bounds by substituting the first pair.

**Theorem.** A closure
\[
 T=c_AA+c_PP+c_BB+c_RR+c_VV+c_GG+c_YY+c_0
\]
cannot hold at such an odd-order place if \(c_A,c_P,c_B\) are units and the remaining coefficients and offset are integral. The offset may depend on already-known public data provided it stays integral. Put \(M=\max(|s|,|b|)>0\). Since \(s+b\) is odd, \(|s|\ne|b|\); exactly one of A,P,B,T has valuation \(-M\). All four outputs have strictly greater valuation by the lemma and \(|s\pm b|\le2M\). On rearranging the closure there is therefore a unique leading term with unit coefficient, an impossibility. For a fixed rational affine formula with nonzero contact coefficients, exclude its finite bad-prime support. When a contact coefficient vanishes, an odd-order place requires the omitted variable to be the unique extreme one: A for \(s<-|b|\), P for \(s>|b|\), B for \(b<-|s|\); T for \(b>|s|\) is never permitted.

This excludes the direct output-affine completion of the two-product gate with all contact coefficients nonzero on the ordinary unit locus. It does **not** exclude nonlinear closure, missing coefficients, or the loci of nonunit L_d,L_o,L_d±L_o, or establish a general variable lower bound. Those alternatives require a new global lift and contact-height argument; the count remains 35.

## 2. Fixing the squareclass still does not give a generic Kummer section

The [earlier generic obstruction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d3defb64c07686a59709626007fb8091b2fab1cd/papers/pole_parameters/generic_kummer_image_20261210/README.md) considers
\[
 Y^2=1+b(s^2-1),\qquad Z^2=1+b(s^2-4)
\]
and its Jacobian model
\[
 E_b:\ y^2=x(x^2+b(10b-4)x+9b^4),\qquad x/b\in\mathbb Q^{*2}.
\]
The prescribed nonzero Kummer class is stronger than positive rank. The earlier theorem over the b-line is not automatically preserved by the degree-two base change fixing a squareclass.

Fix a positive rational j and write \(b=jc^2\); rescale \(x=c^2X,\ y=c^3Y\). The resulting model over Q(c) is
\[
 Y^2=X(X^2+j(10jc^2-4)X+9j^4c^4).
\]
**Theorem.** Its geometric Mordell-Weil group has rank 1 and torsion exactly Z/2; over Q(c) its group is exactly {O,(0,0)}. Hence fixing any positive squareclass does not give a generic rational witness for the two-square receiver.

Proof. For \(a=j(10jc^2-4), d=9j^4c^4\), the invariants are \(c_4=16(a^2-3d)\) and
\[
 \Delta=16d^2(a^2-4d)=20736 j^{10}c^8(jc^2-1)(4jc^2-1).
\]
At c=0 the model is minimal with c4 a unit and type I8. At the four distinct nonzero discriminant roots the fibers are I1. At infinity rescale X and Y by c² and c³ respectively; the resulting discriminant is a unit. The minimal discriminant has degree 12, so this is a rational elliptic surface with Picard number 10 over the algebraic closure. Shioda-Tate gives rank 10-2-7=1. The height formula for a section Q distinct from O is \(2+2(Q.O)-i(8-i)/8\), where i is its component at I8. A nonidentity torsion point must have i=4 and Q.O=0. Thus the torsion subgroup injects into the I8 component group and has order at most two; (0,0) realizes two. These uses of the standard rational elliptic surface, Shioda-Tate, and section height results are as in Schütt–Shioda, *Elliptic surfaces*, arXiv:0907.0298.

There is a point over Q(sqrt(-j))(c),
\[
 X(P)=-j^2c^2,\qquad Y(P)=2j^2c^2\sqrt{-j}.
\]
The duplication formula gives \(X(2P)=-4j^3c^4\). In the good model at infinity the latter x-coordinate has a pole of order 2, so the nonidentity point 2P lies in the characteristic-zero formal kernel, which is torsion-free (formal logarithm). Hence P has infinite order. Since j>0, conjugation of sqrt(-j) sends P to -P. On the one-dimensional geometric Mordell-Weil group tensored with Q it acts by -1, so the invariant rank is zero. The geometric torsion calculation now proves the arithmetic assertion.

## 3. Every admissible fixed class has explicit globally soluble prepared representatives

**Theorem.** Let j be positive squarefree, prime to 6, with \(j\equiv7\pmod8\). There are infinitely many distinct \(b\in j\mathbb Q^{*2}\cap(0,1/4)\) with square reduced denominator, arbitrarily deep positive valuations at any specified finite set of primes, and an actual rational point of the prescribed Kummer class on E_b. At any p|j we may instead prescribe v_p(b)=1. In particular these representatives can meet the finite-place preparation of the two-square receiver. For j with a prime divisor >=7, prescribing order one there also gives genuine positive-rank specializations.

Construction. For rational t put
\[
 c=\frac{2t}{1+3jt^2},\qquad b=jc^2,\qquad
 s=1,\quad Y=1,\quad Z=\frac{1-3jt^2}{1+3jt^2}.
\]
Then \(Z^2=1-3b\) and both two-square equations hold. For small nonzero real t, \(0<b<1/4\). Put \(k=1+Z\ne0\); the point
\[
 x=bk^2,\qquad y=2bx
\]
satisfies E_b, has \(x/b=k^2\ne0\), and y is nonzero. The denominator of b in lowest terms is a square: at p|j (necessarily odd and not 3), the two terms in \(1+3jt^2\) have valuations 0 and \(1+2v_p(t)\) which cannot tie, and \(v_p(c)=v_p(t)-\min(0,1+2v_p(t))\ge0\). At all other primes the valuation of b is even. By rational weak approximation take t arbitrarily small at the real place and as deep as desired at each fixed prime, or a unit at a prescribed p|j. At 2 take v_2(t)>=1, giving v_2(b)>=4. The squareclass and dyadic residue conditions follow from j and c². Infinitely many distinct t, with finitely many t above each b, give infinitely many b.

For the positive-rank claim use a p>=7 dividing j with v_p(b)=1. On the original E_b the discriminant has order 10 and c4 order 2, giving minimal additive type I4* (p>=5). Prime-to-p torsion injects into the component group since the identity component is additive, hence has order at most 4. Mazur's torsion theorem together with rational 2-torsion excludes rational p-torsion for p>=7. A point of order 4 doubling to (0,0) would have x=±3b² by the duplication formula, and its ordinate square would be \(x^2(b(10b-4)+2x)\), which is negative for either sign on \(0<b<1/4\). If there is full rational 2-torsion the torsion bound also rules out order four. Thus all torsion has exponent two and the displayed point with y nonzero is nontorsion.

The map t -> c is of degree 2; the fixed-class generic obstruction proves that a rational base change of degree 1 cannot give a generic witness, so this base change has minimal degree among rational base changes of the c-line admitting a section. In particular one can construct prepared, prescribed-class rank jumps rather than infer them from local solubility. But this is a thin family of representatives of that class; the actual detector scale is not freely selectable. Replacing b by an arbitrary square multiple is not a valid substitution in the receiver. **The missing step is the simultaneous realization of the displayed b by the actual detector data.** The nine- and ten-variable candidates therefore remain unproved. A new search should enforce the conic \(1-3b=Z^2\) while selecting the carrier/contact data, or find a different family that can be lifted globally; do not identify a class-level result with realization of the exact scalar.

## Exact checks

Run python -B scripts/check_joint_kummer_20261214.py (Python 3.13.5, SymPy 1.14.0). The script checks matrix profiles and exact rational/symbolic identities, not the Shioda-Tate theorem or actual detector realizability. Receipt records 9,600 profiles, 2,848 even-or-zero score cases, including 960 zero-output cases, six symbolic identities and 12 prepared fixed-class fixtures. The proofs above are independent of finite search completeness.
