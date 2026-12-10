# Localized finite-character selector with one ordinary coordinate

## Statement

Let \(\mathcal A\) be a commutative unital algebra free of finite rank
\(D\ge1\) over \(R=\mathbb Q[\mathbf x]\), with a specified basis
\(e_1,\dots,e_D\) and algebra generators \(z_1,\dots,z_s\).
Let \(g\in\mathcal A\) be a guard, not necessarily a scalar.
For each rational specialization \(\mathbf x=\mathbf x_0\), we
wish to recognize whether there is a unital rational character
\(\chi:\mathcal A_{\mathbf x_0}\to\mathbb Q\) with \(\chi(g)\ne0\).

There is one polynomial in \(\mathbf x,Y\) giving this condition
under existential quantification of just \(Y\).
It permits nonreduced fibers, collisions of finite roots,
and vanishing of the guard at other geometric characters.
There is no requirement that the localized algebra be free over
the base, that every finite root be real, or that a whole-character
norm of the guard be nonzero. Multiplication matrices in the original
free algebra suffice.

## Construction

Write \(M_f\) for multiplication by an element \(f\), and
\(\operatorname{Tr}_{\mathcal A}(f)=\operatorname{tr}(M_f)\).
All are polynomial in the ordinary base coordinates.
Form the guarded trace matrix
\[
 B=(\operatorname{Tr}_{\mathcal A}(g e_i e_j))_{1\le i,j\le D}.
\]
For \(1\le l\le L=1+s(\binom D2+D)\), set
\[
 \Lambda_l=g(1+l z_1+\cdots+l^s z_s).
\]
For \(1\le r\le D\), define
\[
 H_{l,r}=(\operatorname{Tr}_{\mathcal A}(\Lambda_l^{i+j+1}))
       _{0\le i,j<r},\qquad \Delta_{l,r}=\det H_{l,r}.
\]
Let \(Q_r\) denote the sum of squares of every \((r+1)\)-minor
of \(B\) (zero when \(r=D\)).
The branch polynomial is
\[
 F_{l,r}=
  \det(\Delta_{l,r} Y M_{\Lambda_l}-I_D)^2+Q_r .
\]
Take the product of these \(LD\) polynomials, clearing fixed rational
denominators to obtain integer coefficients. A zero of the product
at rational inputs is exactly a zero of a branch. No inequality or
rank witness is a new coordinate.

## Proof at every specialization

Base change the specialized finite algebra to \(\overline{\mathbb Q}\).
It is a finite product of Artin local algebras. Let \(\mathcal C\)
be its geometric characters and \(m_\chi\) their positive local lengths.
For all \(f\),
\[
 \operatorname{Tr}(f)=\sum_{\chi\in\mathcal C}m_\chi\chi(f).
\]
The nilpotent parts have trace zero; this identity does not assume
a reduced fiber. Let \(\mathcal C_g\) be the characters with
\(g(\chi)\ne0\), and \(r_0=|\mathcal C_g|\).
The evaluation map from the algebra to the product of the residue
fields of these characters is surjective, by the Chinese remainder
theorem. In the fixed basis its matrix \(E_g\) has full row rank.
Then
\[
 B=E_g^{\mathsf T}\operatorname{diag}(m_\chi g(\chi))E_g .
\]
Since the diagonal is invertible, the rank of this product is
exactly \(r_0\): \(E_g\) is surjective and \(E_g^{\mathsf T}\) is
injective. There is no positivity assumption on its entries.
At a rational specialization \(Q_r=0\) is equivalent to \(r_0\le r\),
by the sum of squares.

Bad characters have \(\Lambda_l=0\). If its distinct nonzero values
on good characters are \(u_1,\dots,u_k\), their multiplicity weights
are the positive integers \(n_a=\sum_{\chi:\Lambda_l(\chi)=u_a}m_\chi\).
Thus the Hankel matrix is
\[
 H_{l,r}=\left(\sum_{a=1}^k n_a u_a^{i+j+1}\right)_{i,j}.
\]
Its rank is at most \(k\le r_0\). When \(k=r\), the square
Vandermonde factorization gives determinant
\[
 \det H_{l,r}=
  \Big(\prod_a n_a u_a\Big)\prod_{a<b}(u_b-u_a)^2\ne0 .
\]
Consequently \(Q_r=0,\Delta_{l,r}\ne0\) together imply
\(r_0=k=r\): all good values are nonzero and pairwise distinct.

At a rational zero of \(F_{l,r}\) both squared terms vanish.
If \(\Delta_{l,r}=0\), the determinant is \((-1)^D\ne0\);
hence the rank/separation conditions hold. The vanishing determinant
now supplies the nonzero rational eigenvalue \(1/(\Delta_{l,r}Y)\)
of \(M_{\Lambda_l}\). This is the value at a unique good character.
Galois preserves the set of geometric characters and their
\(\Lambda_l\)-values, so uniqueness and rationality force this
character to be rational, with guard nonzero.

Conversely, suppose a good rational character exists.
For each good character the polynomial in \(l\) given by
\(\Lambda_l(\chi)\) has nonzero constant term \(g(\chi)\).
For two distinct good characters their difference polynomial is
nonzero: if the constants differ it has nonzero constant term;
if the constants agree and are nonzero then equality of all
generator coefficients would give identical characters.
Each such polynomial has at most \(s\) roots. The menu of length
\(L\) therefore contains an integer \(l\) avoiding all zeros
and pairwise collisions. With \(r=r_0\), the Vandermonde formula
gives \(\Delta_{l,r}\ne0\). Choose the rational
\(Y=1/(\Delta_{l,r}\Lambda_l(\chi))\).
Both terms of the branch vanish. This proves both directions,
including empty guarded fibers (\(r_0=0\)) and ramified finite roots.

## Coarse degree ledger

Suppose the finite presentation has a weighted filtration compatible
with multiplication matrices: for basis weights \(w_i\), the
\((i,j)\)-entry of \(M_f\) has ordinary degree at most
\(\operatorname{wt}(f)+w_j-w_i\).
This holds for the monic weighted towers used here.
Let \(W_b=\max w_i,\ W_g=\max\operatorname{wt}(z_i)\),
\(G_0=\operatorname{wt}(g)\), \(T=G_0+W_g\).
Traces have degree at most the element weight; hence
\(\deg\Delta_{l,r}\le r^2T\).
Determinant terms telescope basis-weight differences.
The degree of a branch is at most
\[
 2D\max\{(D^2+1)T+1,\ G_0+2W_b\}.
\]
The product's degree is bounded by \(LD\) times this.
This is a finite, deliberately coarse estimate; it is not an
optimized literal-definition degree record.

## Application: unambiguous signed rational elliptic labels

On \(E:y^2=x^3-4\), the rational coordinate \(u=y/x\) is injective
on the affine rational point set. In fact
\[
 x^3-u^2x^2-4=0,\qquad y=ux.
\]
For real \(u\) the cubic has precisely one real root: \(x>u^2\),
where the left side is strictly increasing.
Thus a rational root gives exactly one signed rational point,
not just its abscissa up to sign. No rational point has \(x=0\)
or \(y=0\). The cubic is monic, with \(x\) of weight 2 and
\(y=ux\) of weight 3, so we can absorb \(x\) as a finite root.
The other geometric roots may be complex. The localized
selector avoids any need to clear denominators or keep
terminal radicands nonzero at all such complex characters:
rational source characters have the required denominators nonzero;
any necessary additional guard can be inserted as \(g\).

This applies to both the
[intrinsic quotient jet](../../elliptic_divisibility/intrinsic_quotient_jet_20261210/README.md)
and [intrinsic Eisenstein divisibility](../../elliptic_divisibility/eisenstein_intrinsic_20261210/README.md).
In particular the latter's signed modular multiplication relation
can genuinely use three ordinary signed slopes, rather than
merely recognizing the sign-forgotten abscissa projection.
The sixth ordinary coordinate is still the single selector.
No global arithmetic conjecture is used by this compiler.
