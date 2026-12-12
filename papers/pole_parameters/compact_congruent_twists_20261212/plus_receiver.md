# The \(1+e\) square-denominator receiver

Let \(j\equiv7\pmod 8\) be positive squarefree with prime factors \(1\) or \(7\bmod 8\). Assume its directed Legendre Laplacian has a nonzero reduced cofactor, as in the [one-prime construction](README.md). Let \(k\equiv1\pmod 8\) be positive squarefree, coprime to \(j\). Suppose
\[
 [k/q]=0\quad(q\mid j),\qquad [j/p]=[-1/p]\quad(p\mid k).
\]
Here \([u/p]\) is the additive quadratic character. There are infinitely many new primes \(p_0\equiv3\bmod 8\) such that both \(E_{jp_0}\) and \(E_{jkp_0}\) have analytic and algebraic rank one and finite odd-order Tate–Shafarevich group. Each has a nontorsion rational point whose \(x\)-coordinate has squareclass \(j\). This is the reversed-character analogue of the compatible-tail construction; it does not require the odd primes of \(k\) to be squares modulo \(j\) individually.

**Corollary.** For any nonzero rational \(e\), rational solubility of
\[
 (1+e)(s^4-e^2)(t^4-e^2)=w^2
\tag{6}
\]
implies that \(e\) has square denominator. Conversely, if \(e>0\) has square denominator, \(v_2(e)\ge3\), and its squarefree part is a \(j\) as in the theorem, then (6) is soluble. In contrast to the minus-sign criterion, the converse needs no upper bound \(e<1\). This still uses two ordinary pole coordinates.

## Reversing the orientation

Use the notation of the [one-prime construction](README.md), including the normalized descent equations
\[
 Aa=D_yb,\qquad Ab=D_yb+D_za
\]
and the bordered Smith matrix \(\mathcal S\) of its equation (5). Write \(J=\{q:q\mid j\}\), \(K=\{p:p\mid k\}\), \(P=K\cup\{p_0\}\). For the twist without \(k\), take \(P=\{p_0\}\). Set
\[
 [p_0/q]=0,\qquad [q/p_0]=y_q \qquad(q\in J).
\]
The remaining bits \([p_0/p]\) for \(p\in K\) may be chosen independently, and all prescribed bits are realized by infinitely many primes by the Chinese remainder theorem and Dirichlet's theorem.

The outgoing aggregate from each \(J\)-row to \(P\) is zero; that from each \(P\)-row to \(J\) is \(y_p\). Consequently \((a,b)=(\mathbf1_J,\mathbf1_P)\) solves the descent equations. Indeed, \(A a=D_y b\), and \(A b=A a\) since \(b=\mathbf1+a\), while \(D_z a=0\). Also \(y^{\mathsf T}a=1\).

The summed rows of \(A\) over \(P\) now give \(y^{\mathsf T}\), rather than zero. At each \(J\)-column \(q\), reciprocity and the even sum of \(y_p\) over \(K\) give \(\sum_{p\in K}[q/p]=[k/q]=0\), and the root contributes \(y_q\). At the \(P\)-columns the internal Laplacian of \(P\) has column sums zero by reciprocity and the odd \(y\)-sum on \(P\). The addition to the diagonal from edges leaving \(P\) is \(y|_P\), proving the claim there as well.

For a kernel vector \((u,w,c)\) of \(\mathcal S\), put \(a=w\), \(b=u+w\). Then
\[
 A^{\mathsf T}b=A u=D_z a+yc,\qquad y^{\mathsf T}a=0 .
\]
Since \(A\mathbf1=0\), the left side \(A^{\mathsf T}b\) has sum zero, so \(z^{\mathsf T}a=0\) (the total \(y\)-sum is zero). The sum of \(Au\) over all rows is \(y^{\mathsf T}u=0\), because the full column sum is \(y^{\mathsf T}\). Summing over \(P\) instead gives \(y^{\mathsf T}u=z^{\mathsf T}a+c\), since \(z|_J=0\) and \(\sum_P y=1\). Thus \(c=0\) and \(y^{\mathsf T}b=0\). Using \(A+A^{\mathsf T}=D_y+yy^{\mathsf T}\) yields the two descent equations. Conversely, any solution of the descent equations with \(y^{\mathsf T}a=0\) has \(y^{\mathsf T}b=0\), by summing \(Aa=D_yb\), and gives a kernel vector \((a+b,a,0)\). Hence \(\mathcal S\) is nonsingular exactly when the normalized solution space is the line already exhibited.

For \(jp_0\) alone, the \(J\)-equations first give \((A_J+D_y)b_J=0\), so \(b_J=0\) by the invertibility shown in the one-prime construction. Then \(a_J\) is constant. The root equations give \(a_0=0\) and \(b_0\) equal to the constant on \(a_J\). Thus \(\det\mathcal S(jp_0)=1\). In \(\det\mathcal S(jkp_0)\), the coefficient of the product of all remaining root-edge bits is this same determinant: toggling one root-edge bit toggles a symmetric entry pair in the two difference coordinates, and taking that coefficient deletes the pair. Identifying the deleted coordinates with the root compresses the cross entries using \([k/q]=0\), \(\sum_Ky=0\), and \(\sum_Kz=0\). This is the Boolean determinant argument of the one-prime construction and does not use its direction of the root edges. Some bit assignment therefore gives determinant one. The Smith formula and Tian–Yuan–Zhang genus-point criterion, as in the cited proof, give analytic rank one on both curves. The normalized rational and Selmer injections of [Bhargava–Burungale, Lemma 2.4](https://arxiv.org/html/2611.16130v2#S2) then identify the nonzero class with \(x\)-squareclass \(j\) and give odd-order Tate–Shafarevich groups.

## Receiver and a limitation of a shared extra prime

For soundness of (6), if \(v_p(e)<0\) is odd, \(1+e\) has that same valuation and the two terms in each quartic have distinct valuations, both even (zero terms cause no problem). The product has odd valuation.

For the converse put \(k=\operatorname{sqf}(1+e)\). It is positive odd and \(k\equiv1\bmod8\). At \(q\mid j\), \(v_q(e)>0\) by square denominator, so \(1+e\) is a square unit and \([k/q]=0\). At \(p\mid k\), \(e\) must be a unit congruent to \(-1\), since negative valuations of \(e\) are even and positive valuations make \(1+e\) a unit. Thus \([j/p]=[-1/p]\). In particular the supports are disjoint. If \(k=1\), take \(s=t=0\). Otherwise, for each supplied \(D\) take \(x=e r^2\), \(y\ne0\) on \(E_D\). Then \(x>D\), and \(s_D=y/(r(x-D))\) satisfies \(s_D^4-e^2=4e^2Dx/(x-D)^2\in eD\mathbf Q^{\times2}\), as in the minus-sign receiver. The two quartic factors are positive and their product has squareclass \(k\), the class of \(1+e\).

The two signs cannot always be supplied by a common \(p_0\) **with one-dimensional normalized descent certificate on both tails**. For example take
\[
 e=7(28/135)^2,\quad k_-=47\cdot271,\quad k_+=23\cdot1031.
\]
Both primes of each tail are \(7\bmod8\); \(135^2\mp7\cdot28^2=k_\mp\), and \(e\) meets the prepared conditions for both signs. Put \(r=[p_0/7]\) and take \(a=\mathbf1_{\{7\}}\). In either sign, all primes including the root have \(y=1\) and the descent first equation therefore determines \(b=Aa\). On the minus tail, when \(r=0\), this \(b\) is the root indicator; its second equation at the tail vertices forces \([p_0/p]=0\) for both. Then \(A\mathbf1_K=0\): the aggregate outgoing links from each tail vertex to the other block vanish, and the two reversed links at each outside vertex have even sum. On the plus tail, when \(r=1\), \(b\) is the complement of the root indicator; the second equation similarly forces \([p_0/p]=1\) at both tail vertices. Again \(A\mathbf1_K=0\), now because each tail vertex has two outgoing nonzero links across the cut and each outside vertex has zero outgoing links to the tail. In either case \((\mathbf1_K,0)\) is a second independent solution since \(z|_K=0\). If the target class exists on both twists, at least one normalized solution space therefore has dimension greater than one, and its Smith determinant is zero (the extra class has \(y^{\mathsf T}a=0\)). This does not preclude rational-point realizations by a different argument.

## Reproduction

Run `node papers/pole_parameters/compact_congruent_twists_20261212/check.mjs --both-signs`. The finite checks compare the factorization sum, Smith determinant, normalized solution-space dimension and designated class over abstract reciprocity-consistent graphs, for both orientations. They also verify the shared-prime obstruction on the displayed exact fixture; they are not rank computations.
