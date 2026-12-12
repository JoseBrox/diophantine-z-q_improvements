# Prime pattern extension and index CRT

## Statement

Fix rational numbers c_j, pairwise distinct, and L_j>0 rational.
Here j runs through the 21 ordinary leaves,
c_j=P_s d_j in prep.md. Write
\[
 p_j=(N-c_j W^2)/L_j .
\]
Fix a residue pair at all coefficient and difference primes, the
small primes, and any finitely many further primes, making these
values integral units locally, equal to 1 mod 8, square mod 5 and
nonsquare mod 7. The pair may be specified to arbitrarily high fixed
precision. We require arbitrarily large prime values simultaneously,
N/W² tending to infinity, such that all their two reduction orders
have pairwise coprime odd parts (including the two at each position),
and avoid every prescribed odd prime. Both 2-adic order valuations
will be at most 6.

This is an extension of Sun v5 §§7–10, not the literal statement of
Proposition 10.2. The changes are accounted for below. No uniformity
in any coefficient, field, core modulus or number of positions is
required.

## Rays and easy inserted primes

At a prime p=1 mod8 nonsquare mod7 the carrier splits and the two
reductions have opposite twist characters because the norm of the
twist parameter is 7. Their unordered orders are
N(1±pi), where pi=a+bi is a Gaussian generator, a odd, b even
(Sun §7, where only nonsquareness mod7 matters).
At every odd prescribed prime use Sun §10 norm lifts avoiding both
order zeros, possible even at 3 and at 5 by the square constraint.
For odd prime powers use smooth norm lifting. At 2 take a+4i modulo
16, a=1 mod4. The four choices realize all norms 1 mod8 modulo
32, and both order valuations are at most 5. The pure ray field
has maximal abelian subfield Q(zeta_(32M)), M the odd part, by
Sun (10.1). Therefore all these rays have positive conditional
densities on the required norm residues. A change of ray at 16
or 7 requires no change in the counting argument, which uses
nonempty conjugacy classes, norm compatibility and two-order avoidance.
In particular the new rays and their conjugates are distinct
since reduction modulo 16 already distinguishes a+4i and a−4i
even up to a unit.

For each inserted prime use specifically 9 mod16 and 1+3i mod7,
and choose norm 1 mod5. Take all other fixed characters as required
in prep.md, and put all prime factors of older orders and of the
preliminary h modulus in the avoidance support. At freely chosen
odd primes a Legendre bit prescribes only a nonzero norm class,
so these lifts exist. Apply Sun Proposition 10.2 **as stated** with
the two positions u,u+w², w=0 modulo the conductor and u the
common prescribed norm class, assigning both the identical ray.
The unused position imposes no extra requirement. This supplies
the inserted prime u with odd self-gcd eliminated, something
Dirichlet in rays by itself would not imply. Take primes sequentially,
adding earlier insertions as split character constraints. They avoid
all finite excluded primes by taking u large.

## Counting the weighted patterns

The changes to Sun Proposition 8.1 and §10 are as follows. Keep
the notation V for Sun's W-trick modulus. For any fixed ray cutoff
use a fixed core modulus D large enough to include the conductor
and any prescribed congruences, including the extra powers required
to ensure integrality and constancy modulo the conductor after
division. Include all prime divisors of the positive integer K
chosen so that K/L_j and K c_j are integers for every j.
Take V=D times the small primes outside D, as in Sun, and
A=V^(1/rho). The original pair is partitioned into residues
N0 mod KV, W0 mod K²V, retaining exactly those satisfying the
fixed conditions and giving all unit outputs at primes of V.
Write
\[
 N=N_0+KVx,qquad W=W_0+K^2 V y.
\]
At position j the prime argument is
\[
 a_j V(x+P_j(y))+b_j,qquad
 a_j=K/L_j,quad
 P_j(y)=-c_j(2 K W_0 y+K^3 V y^2)+d_j',
\]
where the constant d_j' reduces (N0−c_j W0²)/L_j to the
representative b_j in [1,a_j V]. Thus the shifts are integral,
their coefficients are O(V), all leading differences are nonzero,
and a_j is a fixed positive integer supported on V. The residues
b_j are coprime to a_j V and the conditional means are exactly
those of (8.1) on b_j. In the numerical scales of Sun use
n=floor(N_max/(K V)), M0=floor(T/(K² V)), where W is counted
up to T. In (8.8) enlarge the lower threshold for T/sqrt(N_max)
by a fixed factor K^(3/2), still tending to zero. The upper and
lower bounds, with the same room for floors, are unchanged.
All complexity constants remain fixed before the counting limit.

* In Lemma 8.2 the affine forms for a single position have common
  x-coefficient a_j V in place of V. They have finite complexity
  exactly as there. The coefficient is bounded at fixed cutoff,
  all prime divisors of a_j are in V, and
  phi(a_j V)/(a_j V)=phi(V)/V. Thus every local estimate and
  the Artin-factor cancellation there are unchanged, including
  the uniform exceptional estimate for prime divisors of q>0.
  This proves (8.4) for each of the finitely many multipliers.
* Use the label (a,b) for the Goldston–Yıldırım weight (3.5) of
  Tao–Ziegler [TZ], with divisibility condition m | a V x+b,
  normalized by phi(V)/V. The pointwise bound (3.6) holds on
  the same support for these ordinary prime weights; the Artin
  weights are bounded by them. For the polynomial-forms estimates
  with independently assigned labels use Sun (8.5) with
  F_j=a_j V (x+P_j(h))+b_j. The lattice error (8.6) is unchanged.
  Outside V the congruence can be divided by a_j. Thus the
  singleton density is 1/p, and simultaneous zeros force
  P_i−P_j equal to a constant modulo p. The very same product
  J0 of nonzero positive-degree coefficients controls exceptions.
  This proves all of (8.7), including uniformity in translated
  cyclic cells, with no change. At primes of V the divisor support
  is empty and the local normalization is identical. The bounds
  apply separately at rho and rho_* of Sun §8.3.
* This suffices for the precise uses of [TZ]. The arbitrary-function
  part of §3, Corollary 3.9, is single-label. It uses a fixed
  prime-power enlargement of the primorial, exactly the change
  justified in Sun §8.3, now by the fixed factor a_j as well.
  A may throughout be defined with V, since the divisor estimates
  above allow this coefficient range uniformly for all labels.
  The proof of [TZ] §4 Theorem 4.1 via Theorem 4.4 uses nodes
  with individually assigned majorant labels (Definition 4.3).
  Replace the label b by (a,b) there. Domination for active nodes
  and equality with the same majorant plus 1 for inactive nodes
  are unchanged. The polynomial systems, cloning and translation
  of nodes in the PET induction, and the final weighted
  Cauchy–Schwarz step depend on the assigned labels only through
  the mixed polynomial-forms estimates just proved. In particular
  all nonconstant-difference conditions of Definition 4.2 concern
  the shifts, not the arithmetic labels. Thus the argument yields
  (8.9) for these nodes. Apply Corollary 3.9 to the singled-out
  centered function via its Artin weight minus the constant mean,
  as in Sun, then use (8.4) and [TZ] Theorem 2.5 on the bounded
  model with this mean subtracted. This gives the same o(1) bound.
* The endpoint strip proof uses the mixed polynomial-forms estimate
  already checked. The allowed original residues are counted with
  denominator (KV)(K²V); the extra K and K² lifts at fixed primes
  simply refine the original progression because the fixed modulus
  D already fixes the local properties. The normalized admissible
  mass remains bounded as in Sun. At primes outside the fixed
  modulus and coefficient exceptions the unit conditions are
  exactly N−c_j W² nonzero for all j. The local probabilities
  and products are therefore those of Sun.

Here [TZ] is Tao–Ziegler, [Polynomial patterns in the primes](https://arxiv.org/abs/1603.07817).
This adaptation invokes the **proof** of their weighted estimates,
not a new uniform version of their theorem for varying fields.

For the additional cutoff primes up to L use the pure Gaussian
ray fields of Sun Proposition 10.2. The assertion on commutator
subgroups and independent norm fibers is unchanged. At each new
prime retain every locally admissible residue pair; on each norm
fiber at most four elements violate order avoidance. The resulting
leading constant is therefore at least c (log L)^(-4k), with
c>0 independent of L. The tail bound below is applied only after
dropping the growing ray conditions. Take L large relative to
the **fixed** data, then the counting parameter large, and T/B
tending to zero sufficiently slowly, as in Sun §10. In particular
the constants from the transference argument never have to be
uniform in L.

## Weighted order tail

For the local and medium-prime counts of Sun §7 fix two positions
i,j and put
\[
 Q=L_i(a^2+b^2)-L_j(c^2+d^2)-(c_j-c_i) W^2=0.
\]
Clear fixed rational denominators throughout. This is nonsingular
of rank five and indefinite. The other prime forms are
(L_i(a²+b²)+(c_i−c_h)W²)/L_h. Outside finitely many fixed
bad primes the following are unchanged.

* The cone has p^4−1 nonzero residues. For each value of W,
  a nonzero norm value has p−chi(p) representations and zero has
  p+(p−1)chi(p); distinct c_h imply distinct norm zeros when W
  is nonzero. Thus (7.5),(7.6) and the self-gcd analogue are
  unchanged. At split primes the shifted norm zero conditions give
  four branches with a linear equation in b,d and a quadratic
  term in W on each, hence at most 4p² points. At inert primes
  a,b,c,d are fixed and there are at most two W values (one
  need not claim exactly one). The zero vector never satisfies
  the shifted conditions.
* The primitive congruence estimate (7.7) and its inversion apply
  to this nonsingular fixed cone, since the bad primes include
  all divisors of twice its discriminant. Primitive vectors suffice
  because one norm is prime. Polar coordinates for the two norms
  give the same O(tau) real-density bound with fixed coefficients.
  Consequently the exact proof of (7.8)–(7.11) and the self-sieve
  applies. The squarefree sieve denominators may omit the additional
  fixed bad primes. As in Sun §7, the implied main-term bound is
  independent of tau and L.

For Appendix A a rational change to a hyperbolic plane replaces the
special coordinates there. Work over an algebraic closure for the
geometric checks. The locus of Q and the two shifted norm zeros
has four irreducible components, each isomorphic to \(\mathbf A^2\) by the coordinates \(b,W\). To see this, choose one
linear factor from each shifted norm and substitute; the relation
has nonzero linear coefficients on b,d and a nonzero term in W².
Choose two rational isotropic directions e0,e1 with nonzero mutual
pairing such that for each direction

1. both leading homogeneous norms on that direction are nonzero,
2. the corresponding polar linear functional is nonconstant on
   each of the four components.

These are finitely many nonempty open conditions on the projective
quadric. For the second, a component contains distinct points, so
the exceptional directions lie in a proper linear subspace by
nondegeneracy. For the first, neither rank-two quadratic is a
multiple of Q. Rational points are Zariski dense by Meyer's theorem
and rational parametrization from an isotropic point. The same
conditions persist outside finitely many primes, as is also seen
by the explicit parametrizations of the four components.

Complete to a rational orthogonal splitting, changing and scaling
coordinates to write x0 x1=R(z) with R a nonsingular integral
ternary form and the original integer vectors mapping injectively
into an integral box of fixed multiple size. The inverse map has
fixed rational denominators. When both hyperbolic coordinates are
divisible by an obstruction prime, Sun's first bound applies:
R(z)=v has O(B^(1+epsilon)) solutions for each v=O(B²) by
rational diagonalization, freezing the third coordinate and
counting representations by a definite integral binary form.
For nonzero right side the latter bound follows by factoring
principal ideals of the fixed imaginary quadratic field and
using the divisor bound; at zero there is at most one pair.
Counting pairs x0,x1 by divisors gives the stated contribution,
including R=0 as in Appendix A.

In either chart freeze the nonzero coordinate t and replace the
other by R(z)/t. Multiply the two shifted norm polynomials by
t² and fixed denominators. Their common zero set has dimension
at most one, since each component above has nonconstant t;
the chart map is an isomorphism onto the t-slice. Thus the two
polynomials in three variables are coprime over Q. Their leading
quartic terms are fixed nonzero multiples of R(z)² by condition 1,
so their individual contents have support in a fixed finite set
before lattice substitution. On a covering lattice the determinant
of the basis matrix is q² with q|t as in Sun. Hence the substituted
contents are supported on the fixed set and primes dividing t.
Removing both full contents retains every relevant obstruction
prime outside this set with ell not dividing t. Rational coprimality
persists under the invertible substitution. Thus (A.2) applies with
the same polynomial height bounds. The lattice estimates (A.4),
(A.5), their choice of threshold, and the self-gcd large-prime
argument apply unchanged. This gives exactly the weighted tail
shape (7.12).

Distinct positions give distinct primes for all sufficiently large terms in the resulting sequence. Indeed when \(L_i\ne L_j\), equality would prescribe the fixed finite number \(N/W^2=(L_j c_i-L_i c_j)/(L_j-L_i)\). When the multipliers agree, distinct shifts suffice. Also \(W^2=o(N)\) and each prime is asymptotic to \(N/L_j\), so every fresh prime is larger than \(W\).

## Index CRT

Choose h0 initially divisible by 64 and sufficiently deep at S'.
Take a modulus preserving the finite prescribed scalar depths.
Include all its odd prime factors and those of both orders of all
earlier insertions in the respective ray supports. At each ordinary
contact prime except the three core q_i, namely the fresh primes
and all insertions (including I_s), send h to 0 modulo the first
order and to 64 modulo the other. Together with h=h0 modulo the
preliminary modulus these are compatible by the odd avoidance
and valuation bounds just proved. Use an arbitrary sufficiently
large representative, avoiding the finitely many exceptional chart
indices. Each ordinary test now holds at one chosen slot, since
U_i=[hi]G, the opposite translate has label (h−64)i and both
formal ratios recover i to the required precision.
