# Quadratic equations for finite-set integrality over \(\mathbb Q\)

Let \(S\) be a nonempty finite set of rational primes. There is an effectively constructible polynomial \(P_S\in\mathbb Z[X,Y,Z,W]\) of exact total degree two such that
\[
 X\in\bigcap_{p\in S}\mathbb Z_{(p)}
 \quad\Longleftrightarrow\quad
 \exists\,Y,Z,W\in\mathbb Q:\ P_S(X,Y,Z,W)=0.
\]
Three witnesses are necessary among single polynomials of total degree at most two. The statement concerns an arbitrary **fixed finite** set; it gives no predicate for integrality at every prime at once. [Robinson, Lemmas 3–4](https://doi.org/10.2307/2266510), uses three-witness quadratic forms for particular pairs of local rings. The construction below handles a prescribed finite set in one quadratic equation, and the degree-two lower bound is independent of the construction.

## 1. Construction

Let \(R=S\) if \(|S|\) is even, and otherwise add one odd prime \(\ell\notin S\) to form \(R\). Put \(\kappa=\prod_{p\in R}p\). Choose a positive auxiliary prime \(b\notin R\) that is a quadratic nonresidue at each odd \(p\in R\), and \(b\equiv5\bmod8\) if \(2\in R\), \(b\equiv1\bmod8\) otherwise. This is possible by the Chinese remainder theorem and Dirichlet's theorem. For the quaternion algebra \(D=(\kappa,b)\), the odd Hilbert-symbol formula gives ramification at each odd \(p\in R\); the 2-adic formula gives ramification at 2 exactly when \(2\in R\). Both entries are positive, so \(D\) splits at infinity. At odd places outside \(R\cup\{b\}\) the unit-unit symbol is trivial, and at \(b\) the product formula forces splitting, since \(|R|\) is even.

Choose a positive integer \(L\) congruent to 1 modulo each odd \(p\in S\), congruent to 1 modulo 8 if \(2\in S\), and a quadratic nonresidue at the dummy \(\ell\), when present. Put
\[
 m=\prod_{\substack{p\in R\\p\ {\rm odd}}}p,\quad
 c=\begin{cases}2&2\in S,\\1&2\notin S,\end{cases}
 \quad H(X)=L X^2+c/m.
\]
Then the required integral polynomial, up to division by its coefficient content, is
\[
 P_S=m\bigl(\kappa Y^2+bZ^2-\kappa bW^2-LX^2\bigr)-c.        \tag{1}
\]

Here is the local squareclass calculation. At odd \(p\in S\), integral \(X\) makes \(H(X)\) have valuation \(-1\). Nonintegral \(X\) makes the square \(L X^2\) dominate, with correction ratio in \(p\mathbb Z_p\); thus \(H(X)\) is a square in the latter case. At \(2\in S\), for integral even \(X\) its valuation is 1, and for integral odd \(X\) its unit is 3 or 7 modulo 8. For nonintegral \(X\), the correction \(c/(mL X^2)\) has valuation at least 3 and \(L\) is a square, so \(H(X)\) is a square. At a dummy \(\ell\), integral \(X\) again gives valuation \(-1\), whereas for nonintegral \(X\) the leading term \(L X^2\) has nonsquare unit class and the correction has positive valuation. Thus the dummy place imposes no integrality constraint.

For a nonzero scalar \(a\), the pure quaternion square form \(\kappa Y^2+bZ^2-\kappa bW^2\) represents \(a\) locally at a ramified place exactly when \(a\) is nonsquare. Indeed a local division algebra admits every quadratic field extension as a maximal subfield, and no nonzero trace-zero element can have a nonzero square as its square in a division algebra. At a split place any \(a\) is realized by a trace-zero matrix with square \(aI\). These are the standard local embedding facts underlying the [quaternion tests of Poonen, Lemmas 2.1–2.2](https://math.mit.edu/~poonen/papers/ae.pdf). Apply Hasse–Minkowski to the homogeneous form \(\kappa Y^2+bZ^2-\kappa bW^2-H(X)T^2\). As \(R\) is nonempty, \(D\) is a rational division algebra; hence a nonzero isotropic vector cannot have \(T=0\). Also \(H(X)>0\) over the reals, so there is no zero case to exclude. The local calculation therefore proves (1).

**Homogeneous form.** Replacing \(c\) in (1) by \(cT^2\) gives a degree-two test, with the same three witnesses, for \(v_p(X)\ge v_p(T)\) for every \(p\in S\). For \(T\ne0\) divide by \(T^2\). If \(T=0\ne X\), then \(LX^2\) is a nonzero square at every active prime, so there is no solution. At \(X=T=0\) the zero witnesses give a solution, as required by \(v_p(0)=+\infty\).

**Examples.** For \(S=\{2,3\}\), take \((\kappa,b,L,m,c)=(6,5,1,3,2)\); (1) becomes \(18Y^2+15Z^2-90W^2-3X^2-2=0\). A compact separate example for \(S=\{2\}\) is \(Y^2+Z^2+W^2=7X^2+2\): the positive right side is a nonsquare in class \(7\) after removing an even power of 2 exactly when \(v_2(X)<0\). The algebra \((-1,-1)\) ramifies only at 2 and infinity, and the same pure-square argument, with \(a=-(7X^2+2)\), applies.

Run `node check.mjs` for exact local arithmetic checks of a mixed odd/even example and an example with a dummy prime. The local-to-global implication and degree lower bound are proved above and below, not inferred from these checks.

## 2. Lower bound in total degree two

Suppose a polynomial of total degree at most two in \(X\) and at most two witnesses defines this set. Every integer is in its projection, and infinitely many rationals are not. We may pad the polynomial by unused witnesses to have two. Its quadratic block in the witnesses has constant coefficients.

If this block has rank two, an affine change of the witnesses with coefficients in \(\mathbb Q[X]\), followed by multiplication by a fixed scalar, puts the equation into the form
\[
 y^2-\delta z^2=g(X),\qquad g\in\mathbb Q[X],\quad \deg g\le2 .
\]
If \(\delta\) is square the split form represents every value. Otherwise put \(K=\mathbb Q(\sqrt{\delta})\). At every unramified inert prime of \(K\), a nonzero local norm has even valuation. If \(g\) has a simple rational root, choose an odd inert prime away from its coefficients, with simple reduction of the root. Some integer \(X\) then has \(v_p(g(X))=1\): choose a first-order, but not second-order, lift modulo \(p^2\). This contradicts accepting every integer. If \(g\) is irreducible quadratic with splitting field different from \(K\), the same argument uses a prime split in its splitting field and inert in \(K\), given by Chebotarev (here only two distinct quadratic characters are involved). The remaining nonzero possibilities are a constant times a polynomial square, or a scalar multiple of the monic norm polynomial of a root in \(K\). At an integer off the finite zero set, solubility forces the constant multiplier to be a norm. Every rational off the zero set is then accepted, a contradiction. Identically zero \(g\) also accepts all inputs.

If the quadratic block has rank one, the remaining witness either occurs linearly with a coefficient not identically zero, in which case every rational outside a finite set can be solved for, or is unused after diagonalization. Completing the square in the latter case reduces to \(y^2=g(X)\). An irreducible factor of odd multiplicity supplies a simple root modulo some good odd prime (use split primes for an irreducible quadratic); the same lift contradicts accepting every integer. Thus \(g\) is zero or a constant times a square polynomial, and the constant must be a square by testing an integer away from the zero set. Rank zero is linear in the witnesses and either gives a cofinite projection or is a polynomial in \(X\) alone. Neither possibility defines the stated set. More generally, if such a projection contains a rational arithmetic progression of nonzero step, an affine change reduces to the case that it contains all integers. The argument shows that the projection is then all of \(\mathbb Q\), or omits at most the single zero of a nonzero affine witness coefficient. This proves the claimed lower bound at degree two.

## 3. Simultaneous fixed-place integrality with three shared witnesses

For \(n\ge1\) and the same finite nonempty \(S\), the condition
\[
   \mathbf X\in \left(\bigcap_{p\in S}\mathbb Z_{(p)}\right)^n
\]
admits a single equation with three total rational witnesses, independent of \(n\). Its degree in the witnesses is two; a degree bound in all variables is \(2n\) if \(2\notin S\) and \(4n\) otherwise. (For \(n=1\) use the quadratic (1).)

Use the same ramification set \(R\) and \(D=(\kappa,b)\) as before. Set \(j=2\) when all the primes in \(R\) are odd and \(j=4\) otherwise, and use
\[
   H(\mathbf X)=\frac{1}{\kappa}+\sum_{i=1}^{n} L_iX_i^{jn}.
\]
Choose positive integers \(L_i\) by CRT with \(v_p(L_i)=j(i-1)\) at every \(p\in R\). At active odd primes choose square normalized units, at 2 choose normalized units 1 modulo 8, and at the odd dummy choose nonsquare normalized units. Impose
\[
     \kappa Y^2+bZ^2-\kappa b W^2=H(\mathbf X)
\]
and clear \(\kappa\).

At an active prime, if all inputs are integral, the constant term has unique least valuation \(-1\), making \(H\) nonsquare. Otherwise some term has valuation at most \(-j\), and the least such valuation is unique: distinct indices have different residues modulo \(jn\). The gap between any two term valuations is at least \(j\), and the gap to the constant is at least \(j-1\). Thus at odd active primes the leading unit is square and determines the squareclass, and at 2 the gap is at least 3 and the leading unit is 1 modulo 8. The result is a square precisely when the desired integrality fails. At the dummy prime the same calculation always gives a nonsquare. At the real place \(H>0\), and global representability follows exactly as for (1).

## 4. Sharpness for arbitrary degree in the input

The three-witness lower bound extends to polynomials of arbitrary input degree that are quadratic or linear in the witnesses, and even finite disjunctions of such equations. The conclusion below uses the [Faddeev exact sequence, Theorem 5.1](https://arxiv.org/abs/2309.05931), in addition to the local arithmetic of Section 2.

**Proposition.** If the rational projection of a finite union of such equations with at most two rational witnesses contains a rational arithmetic progression of nonzero step, the projection is cofinite in \(\mathbb Q\).

**Proof.** Transform the progression to the integers. Over \(\mathbb Q(X)\), apply the rank reduction of Section 2, permitting rational functions of \(X\) in the change of variables. All exceptional inputs for this change and its denominators are finite. A generically linear branch with a free nonzero linear coefficient accepts cofinitely many rational inputs; an equation \(y^2=g(X)\) either has a rational section or admits an obstruction at some congruence class modulo an odd prime squared. For the latter assertion, if \(g\) has an irreducible factor of odd order, choose a good prime where this factor has a simple rational root and then lift at exact order one. If it has no such factor, its squareclass is constant and a nonsquare constant rejects all but finitely many inputs. Constant and zero equations cause no difficulty.

For a nondegenerate generic conic write \(y^2-\delta(X)z^2=g(X)\), with \(g\ne0\). The associated quaternion class is \((\delta,g)\in\operatorname{Br}(\mathbb Q(X))[2]\). Suppose it has nonzero residue at a finite closed point defined by an irreducible \(\pi(X)\). Write \(\delta=\pi^m a,\ g=\pi^n b\) with \(a,b\) units there; its residue is the nonsquare class of \((-1)^{mn}a^n/b^m\) in the root field. By Chebotarev, choose a good odd prime at which \(\pi\) has a simple degree-one root and this residue is nonsquare. In a normal closure the prescribed Frobenius fixes the chosen root field and changes the sign of a square root of the residue. An integer lifting that root modulo the prime but not modulo its square gives a division quaternion on specialization: the odd-prime Hilbert-symbol formula at \(v_p(\pi(X))=1\) gives exactly the nonsquare residue class. Thus this branch fails on the entire lifted residue class, apart from finite exceptional inputs.

If all finite residues vanish, Faddeev exactness makes the class constant (the residue at infinity vanishes by the sum of corestrictions). A nontrivial constant class excludes all good rational specializations. A trivial class yields a rational point on the generic conic, and then one in its affine chart, since a split smooth conic over the infinite field \(\mathbb Q(X)\) has infinitely many points. Specialize that section to get a cofinite subset. Cases \(\delta\) square or \(g=0\) have a generic affine point directly.

If no branch is cofinite, choose distinct good obstruction primes for all branches that need them and combine the residue classes by the Chinese remainder theorem. The resulting integer progression avoids every branch apart from finitely many inputs; this contradicts the hypothesis. \(\square\)

Applying the proposition with all but one input fixed to zero shows the simultaneous test in Section 3 is optimal within this class of equations. This is a restriction on conics in the witnesses, not a lower bound for arbitrary Diophantine equations.

## 5. A total-degree obstruction for two or more inputs

For nonempty \(S\) and \(n\ge2\), no single polynomial of **total degree two or less**, with any finite number of rational witnesses, represents simultaneous \(S\)-integrality on \(\mathbb Q^n\). This differs from Section 4, which allows high degree in the input but restricts the number of witnesses.

**Proof.** Diagonalize the constant quadratic block in the witnesses and complete squares. If a null direction has a nonzero affine witness coefficient, the projection contains the complement of an affine hyperplane, which is not the desired set. Otherwise the problem is representation of a polynomial \(g(\mathbf X)\) of degree at most two by a fixed nondegenerate quadratic form \(q\). If its rank is at most two, set all but one input to zero and use Section 2. If \(g\) vanishes identically all inputs pass. Otherwise choose a passing integer tuple \(\mathbf a\) with \(g(\mathbf a)\ne0\); such a tuple exists because the integer grid is Zariski dense.

If \(q\) has rank at least four, it represents every nonzero value over each \(\mathbb Q_p\). An isotropic nondegenerate form contains a hyperbolic plane; in the anisotropic rank-four case, add \(\langle -g\rangle\) and use \(u(\mathbb Q_p)=4\), so an isotropic vector has nonzero last coordinate. At the real place representation of the nonzero \(g(\mathbf a)\) is open. Weak approximation realizes that open condition and nonintegrality at some \(p\in S\), which by Hasse–Minkowski contradicts the purported test.

It remains to consider rank three. Fix \(p\in S\). At the other finitely many places of possible obstruction, including infinity, choose an open neighborhood of \(\mathbf a\) where \(g\) is represented and nonzero. Representation of a nonzero value is open because its squareclass is locally constant. At a finite prime of good odd reduction the ternary form is isotropic and universal, so no other places need be constrained. If \(q\) were isotropic at \(p\), weak approximation would again contradict the test. Otherwise \(q\), after scalar multiplication, is a pure-quaternion square form of a division algebra and omits exactly one nonzero squareclass \(c_p\) over \(\mathbb Q_p\). To see the scalar equivalence, a diagonal form with coefficients \(a,b,c\) multiplied by \(-c/(ab)\) has coefficients \(-c/b,-c/a,-c^2/(ab)\). These are \(\alpha,\beta,-\alpha\beta\) as in Section 1. Weak approximation and Hasse–Minkowski now imply that at every \(\mathbf X\notin\mathbb Z_p^n\) with \(g(\mathbf X)\ne0\), its value lies in the omitted squareclass: any other class would yield a nearby false rational acceptance.

Let \(Q\) be the quadratic part of \(g\). For any direction \(\mathbf v\) with \(Q(\mathbf v)\ne0\), substitute \(\mathbf X=p^{-k}\mathbf v\) for large \(k\). Then \(g(\mathbf X)\) has the squareclass of \(Q(\mathbf v)\), so every nonzero value of \(Q\) belongs to \(c_p\). This forces rank at most one. A rank-two diagonal restriction would have both nonzero coefficients in \(c_p\) and be equivalent up to a scalar to \(u^2+v^2\), which takes more than one nonzero squareclass. At odd \(p\) this follows either from splitting or from surjectivity of the norm on units of the unramified quadratic extension; at 2 it already takes values 1 and 2. Since \(n\ge2\), \(Q\) has a nonzero radical direction \(\mathbf e\). If the linear part of \(g\) is nonzero on any such direction, \(g(p^{-k}\mathbf e)\) has alternating valuation parity for large \(k\), contradicting the single omitted class. Otherwise translate \(\mathbf a\) by \(p^{-k}\mathbf e\) to produce a nonintegral tuple with the same represented nonzero value. This is the final contradiction. \(\square\)

## 6. A quartic test for up to four inputs

For \(2\le n\le4\), the simultaneous condition has a total-degree-four equation with three witnesses, including when \(2\in S\). The improvement is to combine the inputs into one local valuation test *before* applying (1).

At each \(p\in S\), choose an integral binary quadratic form \(A_p\) that is a unit on primitive integral pairs. For odd \(p\) take \(x^2-u_p y^2\) with \(u_p\) a nonsquare unit; for 2 take \(x^2+xy+y^2\). On four variables let
\[
  N_p(\mathbf X)=A_p(X_1,X_2)+p A_p(X_3,X_4)
\]
and set excess coordinates to zero if \(n<4\). On every primitive \(p\)-integral vector \(N_p\) has valuation 0 or 1: the two nonzero summands have opposite valuation parities and one pair is primitive. Patch the coefficients by CRT modulo \(p^2\) for the finitely many \(p\in S\), obtaining an integral quadratic form \(N\) with the same primitive valuations. For a nonintegral vector, write \(\mathbf X=p^{-k}\mathbf x\) with \(\mathbf x\) primitive integral and \(k>0\); then \(v_p(N(\mathbf X))=-2k+v_p(N(\mathbf x))<0\). The integral direction follows directly from integral coefficients. Substituting \(X=N(\mathbf X)\) into (1) gives the asserted quartic with the same three witnesses.

Within separated equations \(q(\mathbf Y)=g(\mathbf X)\) with a fixed quadratic witness form, the degree four is optimal for \(n\ge2\) whenever this construction applies. The lower-degree argument of Section 5 still treats ranks at least four, and ranks at most two reduce to Section 4. In rank three, if \(g\) has degree three, take a direction where its leading term does not vanish. Scaling the direction by \(p^{-k}\) gives alternating valuation parity for large \(k\), contradicting the single omitted squareclass as before. This does not exclude arbitrary cubic equations with input-dependent witness coefficients.

## 7. A degree bound for any number of inputs

The local norm construction extends to arbitrary \(n\), with total degree at most \(2\lceil\sqrt n\rceil\) and again three shared witnesses, including \(2\in S\). The quartic above is the case of local division algebras of degree two.

Put \(d=\lceil\sqrt n\rceil\). For each \(p\in S\), take the cyclic division algebra of degree \(d\) over \(\mathbb Q_p\) built from the unramified extension of degree \(d\) and a generator \(\Pi\) with \(\Pi^d=p\). Its maximal order \(\mathcal O_D\) is free of rank \(d^2\) over \(\mathbb Z_p\). With the division-algebra valuation normalized by \(v_D(p)=1\), one has \(v_p(\operatorname{Nrd} x)=d\,v_D(x)\); see [Eisenträger, the local central division algebra structure](https://math.stanford.edu/~conrad/vigregroup/vigre04/hondatate.pdf#page=28). In a fixed integral basis its reduced norm is a homogeneous polynomial \(N_p\) of degree \(d\) with integral coefficients. For instance, the matrix of left multiplication over the splitting unramified extension has integral entries in the cyclic basis and its determinant gives the reduced norm; invariance then puts the coefficients in \(\mathbb Z_p\).

A primitive integral vector gives an element of \(\mathcal O_D\setminus p\mathcal O_D\). Since \(p\mathcal O_D\) consists of the elements with \(v_D\ge1\), the valuation of its reduced norm lies in \(\{0,\dots,d-1\}\). Restrict excess basis coordinates to zero and patch the coefficients of the \(N_p\) modulo \(p^d\), obtaining an integral homogeneous polynomial \(N\) with the same primitive valuations. If some input is \(p\)-nonintegral, scale the vector by \(p^k\) to make it primitive, with \(k>0\). Then \(v_p(N(\mathbf X))=-kd+v_p(N(p^k\mathbf X))<0\). The other implication follows from integral coefficients. Substitute \(X=N(\mathbf X)\) into (1). The coefficient prescription is effective: an unramified basis, Frobenius, and the determinant can all be computed to finite precision \(p^d\) before the CRT step.

This improves the degree bound of Section 3 while keeping its witness count and the sharpness statement of Section 4. The replay includes the degree-three cyclic norm at \(p=2\) on all nonzero binary vectors in a nine-coordinate maximal-order basis.
