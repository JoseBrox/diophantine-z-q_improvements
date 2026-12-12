# Rank-one congruent twists from a nonsingular contact minor

For distinct odd primes \(p,q\), put \([q/p]=0\) or \(1\) according as \(q\) is a square or nonsquare modulo \(p\). For a finite prime set \(J\), write \(A_J\) for the matrix with these off-diagonal entries (row \(p\), column \(q\)) and with row sums zero, over \(\mathbf F_2\). Use \(A_J^{(r,r)}\) to denote deletion of row and column \(r\).

Let \(j\) be positive squarefree with prime support \(J\) consisting of one prime \(r\equiv7\bmod8\) and any number of primes \(1\bmod8\). Assume
\[
  \det A_J^{(r,r)}=1.
\]
Let \(k\equiv1\bmod8\) be positive squarefree and coprime to \(j\), with prime support \(K\). Assume \(k\) is a square modulo each prime of \(J\), and \(j\) is a square modulo each prime of \(K\). The empty set \(K\), corresponding to \(k=1\), is allowed. Write \(E_D:y^2=x^3-D^2x\).

**Theorem.**
1. \(E_j\) has analytic and algebraic rank one. There is a nontorsion rational point with \(x=jt^2>j\), \(x-j\) square, and \(x+j\in j\mathbf Q^{\times2}\). Equivalently, one can take \(t>1\) rational with \(j(t^2-1)\) and \(t^2+1\) both squares.
2. There are infinitely many new primes \(p_0\equiv3\bmod8\) such that **both** \(E_{jp_0}\) and \(E_{jkp_0}\) have analytic and algebraic rank one, finite Tate–Shafarevich group of odd order, and a nontorsion rational point of \(x\)-squareclass \(j\). There is no further restriction on the residues of the prime factors of \(k\). No other auxiliary primes are needed.

The conclusions are unconditional given the prime hypotheses. They refine the choice of auxiliary twists in [Bhargava–Burungale, Theorem 2.3](https://arxiv.org/html/2611.16130v2#S2), not the number of rational witnesses in their denominator test.

## Descent and genus input

For a squarefree positive odd \(D\), write \(A=A_{\{p:p\mid D\}}\), and \(D_y,D_z\) for the diagonal matrices with entries \(y_p=[-1/p]\) and \(z_p=[2/p]\). In the normalized \(2\)-descent of Bhargava–Burungale (Lemma 2.4), the Kummer coordinates \(x,x-D\) are represented by positive divisors \(d(a),d(b)\) of \(D\), with
\[
 A a=D_y b,\qquad A b=D_y b+D_z a.
\tag{1}
\]
Their lemma is stated in the \(D\equiv5\bmod8\) setting. The rational-point injection used here also holds for \(D\equiv7\bmod8\): the torsion coordinate pairs are \((-1,-D),(D,2)\), so normalize the first coordinate sign and second coordinate's dyadic parity. A nontorsion representative then has \(x>D\); at \(2\) the first coordinate has even parity because either \(x\) is integral of positive depth and \(x\pm D\) are units, or \(x\) is a pole and all three depths coincide. At odd \(p\nmid D\) the usual three-factor argument gives even parities. At an odd \(p\mid D\), locally translate by \(a_p(D,0)+b_p(0,0)\), leaving both parities even. The translated \(x\)-coordinate cannot have positive depth, since even positive depth would give odd depth of \(x-D\). Thus \(1\pm D/x\) are local squares and the two translated unit squareclasses are trivial. If the translated point is the identity the same conclusion holds. Their characters are exactly the two rows of (1). The Kummer map has kernel \(2E_D(\mathbf Q)\).

Write \(\gamma(m)=\#(2\mathrm{Cl}(\mathbf Q(\sqrt{-m})))\bmod2\). The Rédei formulas in Bhargava–Burungale (2.5) give
\[
\gamma(m)=
\begin{cases}
\det A^{(v,v)}, & m\equiv3,7\bmod8,\\
\det (A^{(v)}\mid z), & m\equiv1\bmod8,
\end{cases}
\]
for any \(v\mid m\), with \(A^{(v)}\) deleting column \(v\). In particular \(\gamma(j)=1\) and every nonempty product of \(1\bmod8\) primes has \(\gamma=0\). For \(D\equiv5\bmod8\) we use their equation (2.4): odd parity of the sum of \(\prod_i\gamma(d_i)\) over factorizations \(D=d_0d_1\cdots d_s\) with all factors \(>1\), \(d_0\equiv7,\ d_1\equiv3,\ d_i\equiv1\bmod8\) for \(i\ge2\) (unordered among the latter), implies positive algebraic rank and analytic rank one, by the Tian–Yuan–Zhang genus-point criterion.

## The twist \(E_j\) itself

The symmetric matrix \(A_J\) has kernel the constant vectors, and \(z=0\), \(y_r=1\) with all other \(y_p=0\). Sum the first equations in (1) to obtain \(b_r=0\). Then \(A_Jb=0\) gives \(b=0\), and \(A_Ja=0\) gives \(a=0\) or the constant \(1\). Since \(\gamma(j)=1\), the class group of \(\mathbf Q(\sqrt{-j})\) has no element of exact order four. Apply [Tian–Yuan–Zhang, Corollary 1.6](https://web.math.princeton.edu/~shouwu/publications/cn.pdf#page=4), case \(j\equiv7\bmod8\), \(A_1\) (also \(B_0\)). The proof via their Theorem 1.4 gives nonzero central derivative: the genus sum is the odd \(\gamma(j)\), since any additional \(1\bmod8\) factor has zero contribution. Thus there is positive rank and the only possible nonzero normalized rational class is \((a,b)=(\mathbf1,0)\). This yields the first assertion using the three-factor equation for \(E_j\).

## The auxiliary prime and a genus-sum coefficient

Choose \(p_0\equiv3\bmod8\) with \([p_0/r]=1\) and \([p_0/q]=0\) for \(q\in J'=J\setminus\{r\}\); thus \([r/p_0]=0\). The bits \(s_p=[p_0/p]\) for \(p\in K\) can be prescribed independently. These conditions give an infinite prime progression by the Chinese remainder theorem and Dirichlet's theorem. We determine a successful choice of the bits using the genus sum (2.4) for \(D=jkp_0\).

Regard that sum as a Boolean polynomial in the \(s_p\), reducing powers by \(s_p^2=s_p\). Its coefficient of \(\prod_{p\in K}s_p\) can only come from partitions with every prime of \(K\) in the \(p_0\)-factor: no factor missing either endpoint of an edge sees the corresponding bit. In such a partition the \(p_0\)-factor is \(3\bmod8\) if it excludes \(r\), and \(5\bmod8\) if it includes \(r\). The latter is not allowed. The \(7\bmod8\) factor must contain \(r\). Any additional factor uses only \(1\bmod8\) primes from \(J'\), and has zero \(\gamma\).

Delete \(p_0\) in the Rédei minor for the \(3\bmod8\) factor. Each \(s_p\) occurs only in the diagonal at \(p\). Taking the indicated coefficient therefore deletes all the \(K\)-rows and columns. If a nonempty subset \(I\) of \(J'\) remains in that factor, the matrix left on \(I\) has row sums zero: it is the induced Laplacian, since for \(q\in I\) the aggregate links to \(K\) contribute \([k/q]=0\), and its link to \(p_0\) is zero. Its determinant vanishes. Thus only the partition into \(j,p_0k\) contributes to the coefficient, with value \(\gamma(j)=1\) times the empty determinant. A Boolean polynomial with this nonzero coefficient takes value one at some assignment. For \(D=jp_0\) (the empty \(K\) case) the same argument gives the genus sum one for every such \(p_0\).

This proves the two analytic rank assertions. To identify the rational class, it is essential to relate *this same genus sum* to the normalized descent, not merely to choose \(p_0\) for rank and Selmer dimension separately.

## The same choice fixes the Kummer class

For either \(D\), let \(P\) denote its prime support outside \(J\), namely \(K\cup\{p_0\}\) or just \(\{p_0\}\). Let \(\mathcal W\) be the solution space of (1). Quadratic reciprocity gives
\[
 A+A^{\mathsf T}=D_y+yy^{\mathsf T},\qquad \mathbf1^{\mathsf T}A=y^{\mathsf T},
\tag{3}
\]
because the total sum of \(y\) on the support of \(D\) is zero. We also have
\[
 \mathbf1_P^{\mathsf T}A=0,\qquad
 \mathbf1_P^{\mathsf T}y=1,\qquad z|_J=0.
\tag{4}
\]
In fact the internal block on \(P\), made row-sum-zero, has column sums zero by reciprocity: the count of \(3\bmod4\) vertices there is odd. Each \(P\)-row has zero aggregate outward character to \(J\), by the mutual square condition and \([r/p_0]=0\). The other cross sums, over \(P\)-rows at a fixed \(J\)-column, are also zero: over \(K\) use \([k/q]=0\) and reciprocity with the even \(y\)-sum on \(K\), and the \(p_0\)-row has zero \(J\)-links. This proves the first equality of (4), including the cross contributions to the diagonal.

By [Smith, Theorem 2.2, Table 2, row 5(b)](https://arxiv.org/pdf/1603.08479v2#page=7), the genus sum is the determinant over \(\mathbf F_2\) of
\[
 \mathcal S=
 \begin{pmatrix}
 A+A^{\mathsf T} & A^{\mathsf T} & 0\\
 A & D_z & y\\
 0 & y^{\mathsf T} & 0
 \end{pmatrix}.
\tag{5}
\]
His recursive residue-one term expands into the same unordered factorization sum, by choosing the factor containing a fixed prime of the unassigned part at each step. The determinant convention for \(A\) is the same as in (1).

We identify its kernel with \(\mathcal W\cap\{y^{\mathsf T}a=0\}\). For a kernel vector \((u,w,c)\), put \(a=w\), \(b=u+w\). Then
\[
 A^{\mathsf T}b=A u=D_z a+yc,\qquad y^{\mathsf T}a=0 .
\]
Summing globally gives \(z^{\mathsf T}a=0\): \(A\) has row sums zero, and \(\sum y=0\). Summing \(Au=D_za+yc\) over \(P\) and using (4) gives \(c=0\). Then (3) and \(\mathbf1^{\mathsf T}Au=0\) give \(y^{\mathsf T}b=0\). Using (3) again gives \(A b=D_y b+D_z a\), followed by \(A a=D_y b\). Conversely, any solution of (1) with \(y^{\mathsf T}a=0\) has \(y^{\mathsf T}b=0\) by summing the first equation and using (3). The corresponding kernel vector is \((a+b,a,0)\), as is checked by substitution.

The pair \((a,b)=(\mathbf1_J,\mathbf1_J)\) always solves (1): in \(A\mathbf1_J\) the only nonzero entry is at \(r\), by the prescribed root link and mutual square conditions. It has \(y^{\mathsf T}a=1\). Consequently the normalized descent space has dimension one exactly when (5) is nonsingular. The successful genus-sum assignment proved above realizes this, so the positive-rank point must give the unique nontrivial normalized class, of \(x\)-squareclass \(j\). Gross–Zagier and Kolyvagin now give algebraic rank one and finite Tate–Shafarevich group, whose \(2\)-torsion is zero by (1) and the \(2\)-Selmer bound of Bhargava–Burungale, Lemma 2.4.

## Deterministic choice and checks

There is also a direct way to choose the bits without enumerating partitions. Toggling \(s_p\) adds \((e_p+e_0)(e_p+e_0)^{\mathsf T}\) to \(A\), where \(0\) denotes \(p_0\). In (5) this changes only its two transposed off-diagonal blocks. Use the difference coordinates \(u_p+u_0,\ w_p+w_0\) for \(p\in K\), retaining both root coordinates. In the resulting congruence matrix, each bit toggles just one pair of symmetric off-diagonal entries joining its two difference coordinates. In characteristic two only involutions contribute to the determinant of a symmetric matrix, because other permutations cancel with their inverses. Thus on the Boolean cube, taking the coefficient of a bit deletes its two coordinates; the switched entry contributes its square, whose linear coefficient as a Boolean function is one.

Deleting all those pairs compresses (5) to the matrix for \(jp_0\): the coordinates in each copy of \(K\) are identified with their root coordinates, and their diagonal and border sums use \(\sum_K z=\sum_K y=0\). The compressed \(A\) is the corresponding \(A\) for \(jp_0\) by the aggregate square conditions. Its determinant is one. Fix the bits one by one so that the determinant coefficient of the product of those still unfixed stays one. This coefficient is a principal minor as just described, and its values at the two options sum to the preceding coefficient. This gives a deterministic choice using binary linear algebra before applying the prime progression.

The accompanying [check.mjs](check.mjs) verifies the genus sum, bordered determinant and kernel-dimension identity under 1,220 assignments in 180 abstract reciprocity-consistent graphs, including 120 graphs with \(3\bmod4\) complement primes. It also checks the empty-complement comparison and a successful assignment for each graph. The script runs with `node check.mjs`. It does not compute elliptic ranks.

## Application and limit

For the [six-affine contact packets](../frozen_one_pole_BB_descents_20261212/affine_packet_descent.md) satisfying the stated prime preparation, \(r=7\) and the graph on \(J\) is a star or \(K_7\); either has nonsingular reduced minor. With \(j\) the positive squarefree part of the prepared scalar \(e\), \(k=\operatorname{sqf}(1-e)\) meets the mutual square conditions by Bhargava–Burungale, Lemma 2.2. Thus their two twists can be chosen by adding the same single prime for every such packet, even when \(k\) has prime factors \(3\bmod4\). Rank one for \(E_j\) also supplies a nonzero \(x\)-class witness depending only on \(j\). In the old denominator equation it can produce a square first factor, not the remaining class \(k\). Neither result removes an ordinary pole variable. For related symbol-selection arguments in a different squareclass regime, see M. Jaswal, [*A proof that Z is Diophantine in Q through congruent-number twists*, §6](https://doi.org/10.5281/zenodo.24135589).
