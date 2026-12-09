# Rational descent and the limit of the exceptional-cover contraction

**Status.** Two proved refinements of the current Vojta route, with no new
literal-definition record. First, every surviving exceptional-cover function
can be taken over the rational base field. Second, this descent does **not**
give the stronger contraction needed by the proposed eight-by-four contact
reduction: even rational functions on the actual Weil restriction have polar
ratios arbitrarily close to three. A finite, exact certificate below already
gives a ratio strictly below seven halves.

These results concern the exceptional-cover method in
[the triple-polar theorem](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/docs/exceptional47_triple_polar_20261209.md).
They do not give counterexamples to its proved factor three. They do not assert
that the examples lie in the exceptional set furnished by Vojta for the
receiver, or that they satisfy its contact and pole equations.

## 1. Rational descent on the cyclic orbit

Let S be a geometrically integral variety over Q and G a rational point on an
algebraic group containing S. Assume that every infinite subset of the orbit
Gamma = { [k]G : k in Z } is Zariski dense in S over Qbar. In the application
S is the abelian surface Res_{K/Q}(E), with K=Q(sqrt(2)); independence of the
two conjugate elliptic generators and Mordell--Lang give this orbit property.
Let L/Q be finite and f in L(S).

**Descent lemma.** If f([k]G) is rational and defined for infinitely many k,
then f belongs to Q(S).

For each Q-embedding sigma of L in Qbar, and every such k, rationality gives

    (f - sigma(f))([k]G) = 0.

Both functions are defined there because [k]G is rational. A nonzero rational
function has a proper zero locus. The orbit property therefore forces
f=sigma(f). Passing to a common finite Galois extension shows that f is fixed
by its Galois group; geometric integrality and function-field descent give
f in Q(S).

In the finite list of pullback branches of the exceptional-cover proof, a
branch with f not in Q(S) consequently contributes only finitely many indices.
Choose sigma for which f-sigma(f) is nonzero and apply the existing
exceptional-index algorithm to its zero and pole loci. This also supplies a
terminating effective removal under the explicit hypotheses already used by
the parent. The lemma adds no new geometric conjecture and no quantified
coordinate. It can reduce the constant-field bookkeeping in that proof.

It is tempting to conclude that the remaining rational functions cannot have
the imaginary leading residues that caused cancellation in the triple-polar
argument. The following construction disproves that conclusion.

## 2. Rational principal parts on the trace-pole fibers

Let k be a real number field and let

    E/k : y^2 = x^3 - d^2 x,       d in k*,

so that [i](x,y)=(-x,iy) is defined over k(i). Choose an odd squarefree integer
N whose rational prime factors ell are all 1 modulo 4. Set n=N^2. The
elliptic function

    r_N(P) = x([N]P)

has exactly n distinct double poles, at E[N]. At each such point use the
pulled-back local parameter u=-x([N]P)/y([N]P). Then

    r_N=u^(-2)+O(u^2),       omega=(1/N)(1+O(u)) du,

where omega=dx/(2y) is the invariant differential. Only the displayed leading
terms will be used.

The geometric N-torsion is a free module of rank one over Z[i]/N. For each
ell|N, choose one of the two prime factors of ell in Z[i]; this identifies

    E[ell] = F_ell x F_ell.

Annihilator ideals are independent of the chosen module generator. Let T be
the set of points of E[N] whose Z[i]-annihilator ideal is not fixed by complex
conjugation. At ell, the annihilator is conjugation invariant precisely when
both coordinates vanish or neither does. Thus, writing e=|T|,

    n-e = product_{ell|N} (ell^2 - 2 ell + 2),
    e/n = 1 - product_{ell|N}(1 - 2/ell + 2/ell^2).       (1)

In particular T is nonempty for N>1 and does not contain O.

For each conjugate pair I,Ibar of the annihilator ideals occurring in T,
choose signs epsilon_I=1 and epsilon_Ibar=-1. Prescribe at a point P with
annihilator I the simple principal part

    epsilon_I i/u.                                      (2)

These principal parts are defined over k. Indeed an automorphism fixing k(i)
commutes with every CM endomorphism and preserves the annihilator. An
automorphism over k not fixing i conjugates the annihilator and sends i to
-i. It thus also preserves the prescription (2). Equivalently, the residue
field of each point in T contains i: an automorphism fixing such a point
cannot conjugate its non-invariant annihilator.

There is an explicit function with these principal parts. Write T+ and T-
for the two sign sets. Each is stable under P -> -P. Since N is odd, this
involution has no fixed points in T. Form the monic polynomials

    B_N(Z) = product_{P in T+ / {+/-1}} (Z-x(P)),
    C_N(Z) = product_{P in T- / {+/-1}} (Z-x(P)).

They lie in k(i)[Z], have the same degree e/4, and are conjugate under the
nontrivial automorphism of k(i)/k. Define

    F_N = (2 i y/N)(B_N'(x)/B_N(x)-C_N'(x)/C_N(x)).       (2a)

The difference in parentheses is anti-invariant under conjugation, so F_N
belongs to k(E). At a point in T the function B_N(x)/C_N(x) has order
epsilon_I, because x is unramified there: none of these odd-order torsion
points is a two-torsion point. The operator 2y d/dx is differentiation with
respect to omega, and omega=(1/N)(1+O(u))du. Its logarithmic derivative
therefore has leading term N epsilon_I/u. This proves (2). There are no
other finite poles. At O, the equal monic degrees cancel the 1/x terms of
the logarithmic derivatives, so F_N is regular and vanishes. Thus (2a)
constructs the normalized k-rational function directly.

For comparison, the usual genus-one principal-part criterion also gives
existence: the sum of the residues of (2) times omega is zero because the
conjugate strata have equal sizes. Formula (2a) avoids needing a separate
Riemann--Roch existence search and gives a deterministic coefficient recipe
from the division polynomial and CM annihilator strata. We do not expand
the enormous function at the numerical N in section 4.

A small explicit instance is useful for independent checking. For N=5, put
D=d^2 in y^2=x^3-Dx. One choice has

    B_5(Z)=Z^2-D(1+2i)/5,       C_5(Z)=Z^2-D(1-2i)/5,
    F_5=-16Dxy/(25x^4-10Dx^2+5D^2).                    (2b)

At D=1 the fifth division polynomial factors as

    psi_5=(5x^4-2x^2+1)(x^8-12x^6-26x^4+52x^2+1).

The first factor has exactly the eight selected nonzero torsion points as
its two-sheeted x-fibers. The exact checker verifies the division-polynomial
factorization and the cancellation of exactly one of its two denominator
powers in F_5^2+x([5]P). This is an algebraic check of the construction's
smallest split-prime example, in addition to the general proof.

## 3. Exact polar ratio over Q

Now take the project's k=K=Q(sqrt(2)), d=3-sqrt(2), and E^sigma with
d^sigma=3+sqrt(2). On the split surface S_K=E x E^sigma set

    f(P,Q)=F_N(P)+F_N^sigma(Q),
    r(P,Q)=x([N]P)+x([N]Q)+6,
    g=f^4+f^2 r.

The conjugation exchanging the two factors fixes f and r, so both belong to
Q(S) for S=Res_{K/Q}(E). These are rational functions on exactly the same
abelian surface used by the receiver. The trace function r is the pullback
by the Q-defined finite etale cover [N]:S->S of the original trace plus six.

At a selected pole in the first factor, write

    f=A/u+F_N^sigma(Q)+a_0+O(u),       A^2=-1.

The term u^-2 in f^2+r cancels. Its u^-1 coefficient is
2A(F_N^sigma(Q)+a_0), a nonzero function because F_N^sigma is nonconstant.
Hence g has pole order exactly three on this fiber. At each unselected
trace-pole fiber, f is regular and generically nonzero, so g has pole order
exactly two. There are no other polar components: the poles of f and r are
all among these coordinate fibers. The same computation holds in the
second factor. Consequently, in the notation of the triple-polar theorem,

    d_1=d_2=e,       p_1=p_2=3e+2(n-e)=2n+e,
    (p_1+p_2)/(d_1+d_2) = 1 + 2n/e.                    (3)

All assertions in this section are unconditional geometry and exact
function-field algebra. In particular rational descent does not eliminate
these cancellations.

## 4. A certified obstruction to the 2/7 contraction

Take N to be the product of all primes ell<=8009 with ell=1 modulo 4. There
are exactly 500 such primes. The attached standard-library checker proves,
using only integer arithmetic and two independent prime enumerations, that

    5 product_{ell|N}(ell^2-2ell+2) < N^2.               (4)

Equivalently e>4n/5. Formula (3) then gives

    3 < (p_1+p_2)/(d_1+d_2) < 7/2.

For orientation only, the ratio is approximately 3.499906142903681; (4) is
the exact comparison. N has 5,664 bits. Removing the last prime makes (4)
false, so 8009 is the first cutoff in this increasing-prime construction
which disproves the proposed factor seven halves.

Under the parent's fixed-variety Vojta hypothesis, its resolved-pencil
height argument applies to these fixed rational functions and the same
cyclic point G=(R,R^sigma). The CM cross terms vanish as in the parent, and
the base-point correction is o(k^2). Thus

    h(f([k]G)) = 2 kappa e k^2 + o(k^2),
    h(g([k]G)) = 2 kappa (2n+e) k^2 + o(k^2),

with kappa>0. All the function values are rational whenever defined. Their
ratio tends to e/(2n+e)>2/7. Therefore no bound

    h(X) <= (2/7) h(s) + O(1)

holds uniformly for every rational pullback branch of this trace form.
This is a method-specific obstruction to obtaining the shorter contact
system solely by improving that contraction for arbitrary etale branches.
It leaves open the use of the receiver's additional equations to exclude
these branches, a sharper contact estimate, or a stronger local comparison.

Moreover the factor three is the infimum even over Q. The reciprocal-prime
sum over ell=1 modulo 4 diverges, and hence the product in (1) tends to zero
as more split primes are included. For completeness, the divergence follows
by adding the logarithmic Euler products for zeta(s) and L(s,chi_{-4}): their
sum is 2 sum_{ell=1 mod 4} ell^(-s)+O(1), while zeta(s) tends to infinity and
L(s,chi_{-4}) tends to pi/4 as s decreases to 1. Thus e/n tends to one and
(3) tends to three from above. Together with the proved triple-polar lower
bound, this identifies its exact infimum in the rational-function class.

## 5. Reproduction, sources and scope

Run from the repository root:

    python -B papers/conditional_few_variables/alpoge_new_routes_20261209/check.py

The checker verifies the CM torsion count by explicit enumeration at small
split primes, proves primality and completeness of the 500-prime list twice,
checks the explicit N=5 polynomial identities, and checks (4), the preceding
cutoff, and the polar-ratio comparisons with exact integers. It does not
expand the huge N=product(ell<=8009, ell=1 mod 4) function,
numerically evaluate the infinite orbit, prove Vojta, or establish a new
defining polynomial.

Primary background references used in the proof are Curt McMullen,
[Complex Analysis on Riemann Surfaces, item 69](https://people.math.harvard.edu/~ctm/home/text/class/berkeley/241/96/course/course.pdf),
for the residue obstruction to principal parts, and J. S. Milne,
[Modular Functions and Modular Forms, section 12](https://jmilne.org/math/CourseNotes/MF.pdf),
for the lattice description of complex multiplication. The needed module
identity follows directly by writing the CM lattice as a rank-one
Z[i]-module, since Z[i] is a principal ideal domain. The CM conjugation
formula is explicit on the displayed Weierstrass equation; no surjectivity
claim about its torsion Galois representation is used.

The arithmetic height transfer and the conjugate-generator independence are
the retained inputs of the
[47-variable exceptional-cover proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/19658d605845a8061cf4fbfcfb6256665facf520/docs/exceptional47_etale_polar_degrees_20261208.md)
and its later effective and triple-polar continuations. The supplied
conjecture bundle is not newly reaudited or certified here. The label for
the resulting conditional height consequence remains **conditional on
Alpöge's**; the geometric construction and descent lemma have the more
precise hypotheses stated above.

Credit: the exceptional-cover reduction, CM height formula and factor-three
lower bound are inherited project work. Rational descent, the
Galois-compatible principal-part construction, the exact rational sharpness
theorem and the finite seven-halves obstruction are this continuation.
