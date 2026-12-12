# Genus-zero pole families fail even with rational soundness

Let \(f:Y\to\mathbf A^1_{\mathbf Q}\) be of finite type, with coordinate \(e\) on the base. This includes a finite menu of equations and inequations with rational coefficients. Say \(e\) is **prepared** if
\[
 0<e<1,\qquad v_2(e)\ge4,\qquad e\in7\mathbf Q_2^{\times2},
 \qquad \operatorname{den}(e)\text{ is a square in lowest terms}.
\]
Suppose \(Y_e(\mathbf Q)\ne\varnothing\) for every prepared \(e\). Suppose also that \(Y_e(\mathbf Q)=\varnothing\) whenever \(v_p(e)<0\) is odd for some prime \(p\) outside a fixed finite set. The second requirement concerns rational points only: it does not exclude solutions over \(\mathbf Q_p\).

**Theorem.** If the generic fibre has dimension at most one, it must have a smooth, geometrically integral locally closed curve over \(\mathbf Q(e)\) whose smooth projective model has positive genus. In particular a finite menu of conics, affine opens in conics, and generically finite covers does not give a uniformly prepared-complete rational pole test.

More quantitatively, if there is no such curve, there is a fixed finite multiquadratic field \(L/\mathbf Q\) such that, for every sufficiently large prime \(p\) splitting completely in \(L\), completeness in the single squareclass \(7p\mathbf Q^{\times2}\) already forces
\[
 Y_{112/p}(\mathbf Q)\ne\varnothing.
\]
Only prepared values in that class with \(v_2(e)=4\) and \(v_7(e)=v_p(e)=1\) are needed.

## Proof

**Generic pieces.** Write \(F=\mathbf Q(e)\). Pass to the reduced scheme, and stratify the generic fibre into finitely many smooth integral locally closed pieces, keeping singular loci as lower-dimensional pieces. This is possible in characteristic zero. Spread the stratification over a nonempty open in the \(e\)-line, shrinking the open finitely often. A piece has relative field of constants \(M\), the algebraic closure of \(F\) in its function field. This is finite over \(F\). For \(M\ne F\) the piece maps to the normalization of the base in \(M\): on the generic piece this follows because it is normal and elements of \(M\) are integral over \(F\), and the map extends after shrinking the base. Call the resulting finite covers the constant-field covers.

For \(M=F\), a zero-dimensional piece gives a rational section over an open and hence a rational point at \(112/p\) for every sufficiently large \(p\). Otherwise the pieces with \(M=F\) are geometrically integral curves. If none has positive genus, their smooth projective models are conics \(C_i\) over \(F\). After shrinking the base again, each piece is a fibrewise nonempty open of its smooth proper conic family. In particular a rational point on a projective conic fibre gives a rational point in the corresponding piece: the conic then has infinitely many rational points and the omitted set is finite.

**A single prime at which every conic passes.** Put \(t=1/e\). Diagonalize every \(C_i\) over \(F\). Each nonzero diagonal coefficient has Laurent expansion at \(t=0\) of the form \(t^m(a+O(t))\), \(a\in\mathbf Q^\times\). Let \(L\) contain \(\mathbf Q(\zeta_8)\) and the square roots of all these leading coefficients. For all sufficiently large primes \(p\) splitting completely in \(L\), evaluate at \(e_*=112/p\), so \(t=p/112\). The negative ratio of any two specialized coefficients with exponents of the same parity is a square in \(\mathbf Q_p\): their leading coefficients and \(-1\) are squares, the power of \(t\) is even, and each higher-order unit factor is congruent to \(1\bmod p\). Among three exponents there are two of like parity. Setting the remaining coordinate to zero gives a \(\mathbf Q_p\)-point on every \(C_i(e_*)\).

**Preserve all other obstructions while repairing the denominator.** Fix such a \(p>112\), avoiding the finite exceptional base values. Put \(d=7p\) and \(r_*=4/p\), so \(e_*=d r_*^2\). Suppose \(Y_{e_*}(\mathbf Q)=\varnothing\). Each \(C_i(e_*)\) then lacks a rational point, so Hasse–Minkowski supplies a place \(v_i\ne p\) at which it has no point. The no-point condition is open near \(e_*\) in \(\mathbf Q_{v_i}\), by properness (or compactness of the local projective plane). Impose the corresponding open conditions on \(r\) near \(r_*\) at those finitely many places. Also take \(r\) near \(r_*\) at the real, dyadic and \(7\)-adic places, but require \(r\in\mathbf Z_p^\times\) at \(p\). These conditions form a nonempty product of local opens. For any rational \(r\) in it, \(e=d r^2\) is prepared: the real and dyadic conditions hold by proximity, \(d\equiv7\bmod8\), the depths at \(7,p\) are \(+1\), and at all other odd primes the depths are even. Each conic still fails at its chosen place.

The constant-field covers cannot fill this same product of local opens. The quadratic extensions \(F(\sqrt{e/(7p)})\) for distinct \(p\) are distinct, since their defining squareclasses differ by nonsquare rational constants. Each fixed finite \(M/F\) contains only finitely many quadratic subfields. Discard these finitely many \(p\). For any remaining \(p\), \(M\otimes_F F(\sqrt{e/d})\) is a field of degree \([M:F]>1\) over \(\mathbf Q(r)=F(\sqrt{e/d})\). Thus the rational images of the base-changed constant-field covers are thin in the \(r\)-line. Hilbert irreducibility with weak approximation gives rational \(r\) in the prescribed opens outside all those images and outside the finitely many removed base values. No piece of \(Y_{d r^2}\) has a rational point. This contradicts completeness in the asserted prepared class. The argument also covers an empty list of conics: then there are no conditions from the places \(v_i\).

Chebotarev gives infinitely many completely split \(p\). For them \(v_p(112/p)=-1\), contradicting rational soundness outside any fixed finite set. This proves the theorem.

## Scope and references

The distinction from the [local obstruction](README.md) is that a false input here has a **rational** witness. The proof uses squareclass-preserving approximation to reduce the hypothetical rational obstructions of all conics to a simultaneous obstruction on a prepared input. It applies to standalone tests complete on the indicated squareclasses, not to an arithmetically constrained set of actual detector values. It does not exclude genus-one covers or give a variable lower bound for definitions of \(\mathbf Z\) in \(\mathbf Q\).

* M. Bhargava and A. Burungale, [*A Diophantine definition of \(\mathbf Z\) in \(\mathbf Q\)*, v2, Lemma 2.2](https://arxiv.org/abs/2611.16130v2), for the original preparation setting.
* J.-P. Serre, [*Topics in Galois Theory*, Theorem 3.5.3](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=45), for avoiding thin sets with weak approximation.
* J.-P. Serre, [*A Course in Arithmetic*, Chapter IV](https://doi.org/10.1007/978-1-4684-9884-4), for Hasse–Minkowski.
