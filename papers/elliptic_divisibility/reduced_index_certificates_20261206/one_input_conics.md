# Conic tests on one rational input

Suppose a predicate on $x\in\mathbb Q$ is a fixed finite union of
branches. Outside finitely many input values, a branch asks for simultaneous
rational points on a fixed list of conics with coefficients in
$\mathbb Q(x)$. The witnesses belong to nonempty Zariski open subsets of
the product of the nonsingular conics. This includes individual affine
patches, clearing rational denominators and polynomial nonvanishing guards
that leave a nonempty open set on the generic fibre. It excludes additional
arithmetic restrictions on witnesses and equations between witnesses of
different conics. There is no limit on the polynomial degree.

**Proposition.** If such a predicate accepts every sufficiently large
integer in even one fixed arithmetic progression with nonzero step, then
some branch accepts every rational input outside a finite set. In particular
a proposed two-witness single-input conic that represents all integer
inputs cannot by itself recognize the integers.

**Proof.** A nonsingular conic over $\mathbb Q(x)$ has a quaternion class
$\alpha=(f,g)$; it has a rational point precisely when the class splits.
If $\alpha$ is nonconstant, it has a nonzero residue at a *finite* closed
point. Indeed the kernel of all the finite residues on $\mathbb A^1$ is
$\operatorname{Br}(\mathbb Q)$ by the Faddeev exact sequence. This step
also rules out a class ramified only at infinity.
[Colliot-Thélène and Skorobogatov, *The Brauer–Grothendieck Group*, Proposition 1.5.1](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf)

Let $P(x)$ be the irreducible polynomial of such a point, let
$k=\mathbb Q[x]/P$, and write $f=P^a f_0$, $g=P^b g_0$ with
$f_0,g_0$ units there. The residue is the nonsquare class
$$
               e=(-1)^{ab}\overline{f_0}^{\,b}/\overline{g_0}^{\,a}
                  \quad\text{in } k^\times/k^{\times2}.
$$
There are infinitely many rational odd primes $p$ admitting a simple root
$u$ of $P$ modulo $p$ at which this residue is a nonsquare. To see this
choose a finite Galois extension $L/\mathbb Q$ containing $k(\sqrt e)$,
and an element of $\operatorname{Gal}(L/k)$ acting nontrivially on
$\sqrt e$. Chebotarev gives infinitely many unramified primes with its
conjugacy class. Choose a prime of $L$ with that particular Frobenius.
Its restriction to $k$ has residue degree one and is inert in
$k(\sqrt e)/k$. Omit the finitely many coefficient, index, discriminant
and unit exceptions. This yields the indicated simple residue root.

Choose an integer congruent to $u$ modulo $p$ but outside the unique
lift with $P(n)=0$ modulo $p^2$. The entire resulting class modulo $p^2$
satisfies $v_p(P(n))=1$. The odd-prime Hilbert symbol of
$(f(n),g(n))$ equals $(e/p)=-1$: in the unit factors
$f_0(n)(P(n)/p)^a$ and $g_0(n)(P(n)/p)^b$ the extra unit contributions
cancel. Thus this conic is insoluble for every such integer.

For each branch with a nonconstant class choose one such class and a
different obstruction prime, all outside the fixed progression modulus.
CRT makes every one of those branches fail at arbitrarily large integers
in the given progression. A branch consisting of constant classes and
containing a nonsplit constant also fails away from finitely many
specializations. Consequently some branch contains only zero classes.
The conics in that branch are generically split and their product is
rational. Away from finitely many inputs each individual specialization
is a split conic and the specified open remains nonempty; its rational
points exist since the rational points of a product of projective lines
are Zariski dense. This proves the claim.

For $A,B\ne0$, dehomogenizing $U^2-AV^2=BW^2$ loses no soluble fibre.
If $A$ is nonsquare, a nonzero isotropic vector cannot have $W=0$.
If $A$ is square, factorization gives affine solutions directly.
Accordingly this change of coordinates cannot evade the proposition.
The result does not restrict a conic whose coefficients also depend on
an independently chosen elliptic or slope witness; that auxiliary choice
alters the fibre for the same integer input.

## The obstruction extends to independent quadrics of every dimension

There is also an elementary argument for a finite menu of finite conjunctions
of independent projective quadratic equations over $\mathbb Q(x)$, each
in its own vector of witnesses. Assume each generic quadratic form has
rank at least two after removing its radical and deals with nonsingular
projective quadrics. As above, nonempty Zariski open subsets of their
product are permitted, with finitely many exceptional inputs omitted.
This includes the homogenization of the ternary trace representation
whenever its discriminant is nonzero. Coupled intersections of quadrics
on the same witnesses do not satisfy this hypothesis.

If this menu covers all sufficiently large integers of a fixed progression,
then one branch accepts nonintegers
$$
                       x=n_0+(K/p)^2
$$
for a fixed accepted integer $n_0$, a fixed positive integer $K$, and
infinitely many rational primes $p\nmid K$. Thus these false positives
can have arbitrarily large squared denominator and converge to $n_0$
in the real topology. One need not assume any conjecture on rational
points of general surfaces.

Discard the finitely many branches accepting only finitely many integers
of the progression. For each remaining branch let $S$ consist of primes
$q$ at which *some* regular integral parameter in $\mathbb Z_q$ has an
insoluble projective quadric in that branch. Insolubility persists on an
open neighborhood: otherwise take a convergent sequence of local
projective witnesses using compactness of projective space. If every
remaining branch had infinite $S$, choose different obstruction primes
away from the progression modulus and apply CRT to these neighborhoods.
Arbitrarily large integers of the progression would fail in every branch.
Consequently one branch has finite $S$ and an accepted regular integer
$n_0$ with nonempty allowed open fibre.

Diagonalize its finitely many quadratic forms over $\mathbb Q(x)$.
Exclude the finitely many poles, vanishing pivots, singular fibres,
and inputs where the open is empty. The specializing values of interest
avoid these exceptions. For all $q\in S$, local solubility persists in a
$q$-adic neighborhood of $n_0$ by smoothness. The same is true at the real
place. Choose $K$ sufficiently divisible at $S$. Take large primes $p$
outside $S$ and the fixed coefficients' exceptional set, splitting in
the compositum of $\mathbb Q(i)$ and the quadratic fields generated by
square roots of the leading coefficients at infinity of all the nonzero
diagonal entries. Such primes exist by Chebotarev (or rational quadratic
reciprocity and Dirichlet in this multiquadratic case). At
$x=n_0+(K/p)^2$ the valuation is $-2$ at $p$, and $x$ is a $p$-adic
square since $x/(K/p)^2\in1+p^2\mathbb Z_p$. Every diagonal coefficient
$f(x)$ is a $p$-adic square: at this $x$ it is its square leading
coefficient times an integral power of $x$ times a unit congruent to 1
modulo $p$. Also $-1$ is a square there, so every diagonal form of rank
at least two is isotropic. At $q\notin S\cup\{p\}$ the new parameter is
integral and the definition of $S$ supplies local solubility; at $S$ and
the real place use the selected neighborhoods. Hasse–Minkowski gives
global points on every quadric. Each positive-dimensional smooth quadric
with a rational point is rational; each soluble zero-dimensional one is a
pair of rational points. Thus the nonempty open in their product has a
rational point. This proves the assertion.
[Hasse–Minkowski, local-to-global principle for isotropy over number fields](https://math.mit.edu/~poonen/papers/ae.pdf)

## What a single rational input *can* detect

On $\mathbb Z_2\cap\mathbb Q$, the following finite menu detects exactly
the inputs whose **negative valuations at primes $p\equiv5,7\pmod8$ are
all even**. Accept zero separately. For $x\ne0$ take either $b=x$ or
$b=-x$, set $z=2/3+2^8x$, and require
$$
               z^2-4=-2u^2+bv^2+2bw^2 .
$$
This is two ordinary extra coordinates and a finite rational square root
in the existing unrestricted encoder. If an inert prime has odd negative
input valuation, $(-2,b)$ is division there for both signs and $z$ has
negative valuation. Thus its trace is impossible. Conversely choose the
sign giving $b>0$. At odd ramified places $x$ has positive odd valuation,
and $z^2-4$ is a unit in the nonsquare class $-2$ since $p\ne3$. At 2,
$z^2-4$ divided by $-32/9$ is $1\bmod8$ because $x\in\mathbb Z_2$.
At the real place the quaternion is split. Hence the [quaternion
trace argument](quaternion_trace.md) gives actual rational witnesses.
In particular all integers are accepted together with every $1/p^2$
for odd $p$. This example distinguishes what follows from testing a
moving, infinite set of places from testing integrality at all of them.
