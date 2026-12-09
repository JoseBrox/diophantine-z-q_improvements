# Fixed quadratic norms do not complete the conic pole shortcut

This package investigates one specific route from eleven to ten total
rational variables in the literal-definition construction. It proves an
obstruction to that route, not a lower bound for Diophantine definitions
and not a new defining-variable record. It uses no abc or Alpöge hypothesis.

The eleven-variable source has the input, six rational components of
three quadratic-field slopes, one contact parameter, two free pole
parameters, and one finite-algebra selector. A conic norm equation would
need only one free pole parameter before finite-algebra encoding. Its
local obstruction is enough at suitably restricted consumed primes, but
the following theorem shows that finite preparation cannot supply its
missing global completeness.

## 1. The semilocal conic implication

Fix a nonsquare rational number \(\delta\), a prime
\(p\nmid 2\delta\), and suppose \(\delta\) is a nonsquare modulo
\(p\). If

\[
 y^2-\delta z^2=1-e,\qquad e,y,z\in\mathbf Q,
\]

then \(v_p(e)\) cannot be negative and odd. Indeed, for any nonzero
pair \((y,z)\), the valuation of its norm is
\(2\min(v_p(y),v_p(z))\): after removing the minimum power of
\(p\), cancellation would make \(\delta\) a residue square.
A negative valuation of \(e\) gives
\(v_p(1-e)=v_p(e)\). The zero pair gives \(e=1\) and is harmless.

Thus a conic is a sound pole test at primes inert in its fixed quadratic
field. This does not contradict the existing
[genus-zero obstruction](../../pole_parameters/uniform_pole_geometric_obstructions_20261124/README.md),
which concerns soundness at every prime outside a fixed finite set.
It also does not justify discarding the other consumed primes in the
contact height bound. A conic replacement would need both a sufficient
inert-prime radical estimate on arbitrary witnesses and rational norm
completeness at the actual integer detector values.

## 2. Failure of every fixed finite norm menu

Call a rational number \(e\) prepared when

\[
 0<e<1,\qquad \operatorname{den}(e)\text{ is a square},\qquad
 v_2(e)\ge4,\qquad e\in7\mathbf Q_2^{\times2}.
\]

**Theorem.** Let \(\delta_1,\ldots,\delta_r\) be any finite list of
nonsquare rational numbers, and let \(\mu_j,\lambda_j\) be arbitrary
fixed nonzero rational numbers. Let \(S\) be any finite set of rational
primes and let nonnegative integers \(n_p\), for \(p\in S\), be
prescribed. For every \(\epsilon>0\), there are infinitely many
prepared rational numbers \(e\) satisfying

\[
 0<e<\epsilon,
 \qquad v_p(e)\ge n_p\quad(p\in S),
\]

for which **none** of the equations

\[
 y_j^2-\delta_j z_j^2=\mu_j(1-\lambda_j e)
\]

has a rational solution. Each failure is witnessed at a different good
prime outside \(S\). Multiplying the right side by an arbitrary
nonzero rational square does not change the conclusion.

**Proof.** Replace every \(\delta_j\) by its signed squarefree integer
representative. Choose a positive prime \(d\equiv7\pmod8\) such
that the squareclass of \(d\) differs from every
\(\delta_j/\lambda_j\).
There are infinitely many such primes by Dirichlet's theorem. For each
\(j\), if \(\lambda_j d\) is nonsquare, the two distinct quadratic
fields \(\mathbf Q(\sqrt{\lambda_j d})\) and
\(\mathbf Q(\sqrt{\delta_j})\) have a biquadratic compositum.
The splitting pattern which is trivial on the first field and nontrivial
on the second occurs at infinitely many primes. If \(\lambda_j d\)
is square, only inertness in the second field is required. Choose
mutually distinct odd primes \(q_j\), outside \(S\), the
ramification sets and the numerator/denominator supports of all
\(\mu_j,\lambda_j\), with

\[
 \left(\frac{\lambda_j d}{q_j}\right)=1,
 \qquad
 \left(\frac{\delta_j}{q_j}\right)=-1.
\]

This is the biquadratic case of Chebotarev, or equivalently Dirichlet's
theorem applied to the corresponding quadratic-character residue
classes. Only this elementary splitting consequence is used.

Choose a positive integer \(a\), supported on \(S\cup\{2\}\)
and divisible by every prime in \(S\), such that
\(v_p(16da^2)\ge n_p\) for every \(p\in S\). In particular
\(q_j\nmid 4da\). Write \(\lambda_j=A_j/B_j\), with coprime
integers \(A_j\ne0\), \(B_j>0\). The polynomial
\(f_j(T)=B_jT^2-16A_jda^2\) has a nonzero simple root modulo \(q_j\).
Among the \(q_j\) lifts of such a root modulo \(q_j^2\), exactly
one is a root modulo \(q_j^2\). Choose one of the other lifts
\(r_j\); thus \(v_{q_j}(f_j(r_j))=1\).

By the Chinese remainder theorem, there is an infinite arithmetic
progression of positive integers \(T\) satisfying

\[
 T\equiv1\pmod{2ad},
 \qquad T\equiv r_j\pmod{q_j^2}\quad(1\le j\le r).
\]

For all sufficiently large members put
\(e=16da^2/T^2\). The numerator and denominator are coprime,
because \(T\) is odd and coprime to \(ad\). Therefore the reduced
denominator is exactly \(T^2\), and
\(v_p(e)=v_p(16da^2)\) at every \(p\in S\). The two-adic
valuation is \(4+2v_2(a)\), and its local squareclass is that of
\(d\), hence seven. Increasing \(T\) gives \(0<e<\min(1,\epsilon)\).

At \(q_j\), both \(\mu_j\) and the denominator \(B_jT^2\) are
units and

\[
 v_{q_j}\bigl(\mu_j(1-\lambda_j e)\bigr)
 =v_{q_j}(B_jT^2-16A_jda^2)=1.
\]

But a nonzero norm from the unramified quadratic extension
\(\mathbf Q_{q_j}(\sqrt{\delta_j})\) has even valuation, by the
same two-term computation as in Section 1. Thus the \(j\)-th norm
equation has no point even over \(\mathbf Q_{q_j}\), and hence no
rational point. A rational square multiplier changes its valuation by
an even integer. The distinct positive values of \(T\) give infinitely
many distinct \(e\). This proves all assertions. \(\square\)

The standard splitting statement is recorded, for example, in
J. S. Milne, [*Class Field Theory*, Chapter V, Theorem 3.23](https://www.jmilne.org/math/CourseNotes/CFTc.pdf).
The norm parity and the CRT construction are proved explicitly above.

## 3. What the theorem does and does not settle

The theorem excludes replacing the prepared BB product pole by any fixed
finite menu of these conics, including fixed affine rescalings and norm
cosets, on the strength of the usual square-denominator,
real, dyadic and finitely many local preparation conditions alone. It
allows arbitrary additional prescribed positive valuation depths and
arbitrarily small positive real values. The obstruction is stronger than
a failure at one small, unprepared example.

It is **not** a counterexample to the full eleven-variable source. No
constructed number here is asserted to be an actual canonical detector
value. The theorem does not exclude moving quadratic fields, other
conic equations, or soundness arguments using more than the inert-prime
norm obstruction. Such approaches must supply their own complete
arithmetic proof. In particular it does not rule out a one-parameter
genus-one pole with a new rational realization theorem.

## 4. Exact reproduction

Run from the repository root:

    python -B papers/conditional_few_variables/reduction_under10_20261209/check_norm_menu.py

The standard-library checker constructs a single simultaneously obstructed
prepared value for the five unscaled fields with squarefree parameters
\(-1,2,3,5,7\), together with five scaled/coset tests over the same fields.
The extra \((\mu,\lambda)\) pairs are
\((3,2),(-5,3),(7,-1),(11/13,3/2),(17/19,5/4)\), respectively.
It uses \(d=23\), prepares every prime at most 37
to depth at least eight, certifies its small obstruction primes by trial
division and Euler's criterion, and verifies all CRT and exact-valuation
claims. It also checks a second member of the same progression, showing
that the certificate is stable under the stated step. The proof, not
this finite calculation, establishes the general theorem and infinitude.

Attribution: the source coordinate ledger and BB pole are retained
project work. The semilocal distinction and simultaneous finite-norm-menu
obstruction are new deductions in this continuation; the lead review
strengthened the result to fixed affine rescalings and norm cosets.
