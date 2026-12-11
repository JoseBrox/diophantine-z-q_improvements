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
