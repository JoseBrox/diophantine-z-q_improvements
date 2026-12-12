# Arithmetic construction for integral X

Take all fixed exceptional primes up to 1000 and ordinary bad primes
from the carrier, height and formal-series references. Choose distinct
primes q_i>10^17, congruent respectively to 7,3,3 mod8 and inert in
Q(sqrt(21)), then q_s still larger 3 mod8 nonsquare at each q_i.
Choose q_a larger 3 mod8 inert in 21 with q_a q_s square mod5 and
mod7. CRT and Dirichlet apply, with the mod3 choice available to fix
inertness. The q_i,q_a are exceptions, q_s is the tested anchor.
Use integer dummy roots and integral offsets u_i^0 as in README.
Write alpha=(1/q0,F q_a/q1,F q_a/q2), b=(0,u1^0+U,u2^0+V),
d_ij=(root_ij-b_i)/alpha_i. Distinguish dummy *=7 in each group.

## Private primes and parameters

For every cross-list pair and for each within-list pair involving *
choose a different large prime inert in 21 outside all old data.
Force the chosen difference of d's to have valuation one, every
other difference valuation zero. This last assertion needs care for
the repeated four fixed roots. For cross-list pairs the two linear
coefficients of lists 1,2 have fixed ratio q2/q1 and the ratios with
list 0 involve F. Choose q2/q1 avoiding all fixed ratios of nonzero
fixed-root differences (automatic for large primes). At a private
prime choose c mod p² avoiding P and making
F=q_s(P(c)/4)^2 avoid all finitely many forbidden ratios with list 0.
Then translated fixed lists can have the chosen single coincidence,
or none if a dummy participates, using the two independent offsets.
The other dummies can be chosen freely to avoid collisions. Lifting
one free coordinate mod p² fixes depth one. All conditions concern
residue fields large enough for these finite exclusions.
Take beta divisible by each of these primes, q_i and q_a. Since 21
is a nonsquare there, beta/(S²-21) is uniformly small. Thus U,V
are fixed mod p² (take A=B1=1). Choose beta also divisible by high
powers of 2,3. At q_i choose the remaining two lists disjoint and
each internally distinct modulo q_i, their offsets being free and
F a prescribed unit. Ensure D is a unit at q_i (−1 nonsquare).
Choose T unit with both remaining G_j characters as in graph.md
and all roots and e_j avoided by the Weil bound. At q_a arrange
t1,t2 distinct from every corresponding root, and choose T unit
avoiding the seven roots at t0. The e_i are integers outside the
root lists, chosen subject to these finite restrictions.

Take CRT representatives so also that the dummy roots and e_i in
each list are distinct integers. Include all prime divisors of
within-list root differences, e_i differences with roots, and beta
in the fixed exceptions (ensure none equals q_s, by imposing distinct
residues there). Complete c by CRT avoiding the P roots at the
exceptions and anchor, c=5 mod8; this has v2(P(c))=2. Use the additional squarefree sieve of parameters.md, then
choose lambda as specified there. Divisors of P(c) added only in the height
constant require no further exclusions.

## Choosing the data

Fix integral X and n=gamma. Write S' for the old scalar primes,
the odd support of F, including q_s. Choose h0 nonzero making
H formal in both slots at every such prime. Prescribe h=h0
modulo an integer preserving these depths. Take h0 divisible by
64, so this is compatible with every later dyadic request. Use this same
h residue later. Choose the positive Pell solution by a sufficiently
divisible exponent so v_p(z) is arbitrarily large, Q_z formal and
Q_m formal in both slots, m=y−1+(n−1)z with y near 1. This follows
by taking the exponent divisible by the orders of the Pell unit
in the quadratic order modulo sufficiently divisible integers,
including the reduction orders of G. Hence the scalar tests hold in
both slots as soon as the prescribed depths are sufficiently large:
v_p(m/z)=v_p(n−1)>0. Compute U,V,d_ij from this data.

Choose scalar inserted primes I_s with the links of graph.md,
split against q_i,q_a and against all factors of F²+1, in particular
F and D squares locally (F has exactly two nonsquare neighbours
counted at each insertion). Require 1 mod8 and norm 3 mod7, 1 mod5,
so 7 is nonsquare. As F²+1 is prime to F and to 7, these prescriptions
are compatible, provided its factors at q_i,q_a are split as already
required. They give U,V units: D^5−7r² cannot vanish modulo such a
prime if r integral, and we must also ensure 21 nonsquare, achieved
by making the prime 1 mod3. Avoid the support of beta, differences,
and denominators of the fixed true data. Write P_s for their product, equal to 1 if there are no such insertions.

Choose 12 inserted primes I_i in each ordinary group as in graph.md.
All are 1 mod8, 3 mod7, 1 mod5. All inserted primes are chosen
successively avoiding previous primes, with all earlier inserted
primes split, and splitting all old S' unless assigned neighbours.
In J_i link q_i, split the other q's and q_a. Choose T=N/(P_s W²)
to approach d_i* to exact order one at each prime in I_i.
The additional characters to force the intended links to the fresh
leaves are described below. Gaussian conditions apply as in prime.md.

## Normalization and reciprocity

At scalar p in S' take T=q0 F^{-2} u as in local.md, v_p(W)=v_p(F),
N unit. At q_i,q_a take T as prescribed, W unit. At all other
coefficient, denominator, difference, F, and fixed primes take
v_p(W) sufficiently large and N a unit, so every t_i has polar
even valuation (F then has even valuation); choose the depth fixed
at 2,3 as in local.md. At I_s take W,N units with N square,
and at I_i take W unit with N as prescribed by the contact.
Use all the above primes including all small primes as congruence
support. Define L_ij positive rational with valuations exactly those
of N−P_s d_ij W² on this support, and 0 elsewhere. Then
p_ij=(N−P_s d_ij W²)/L_ij
is a primitive integer on those congruences, required prime by
prime.md. Indeed L has valuations 0 except −1 at q_a for i>0,
v_p(U)+v_p(F) or v_p(V)+v_p(F) at S' for i=1 or 2,
and 1 at each I_i for its own dummy. Consequently
L_ij ~ (F q_a)^[i>0] times product(I_i)^[j=*].
Thus all L are squares at 2,5,7. Set N so every p_ij is
1 mod8, square mod5 and nonsquare mod7.

At I_s all fresh primes are squares by N and the L classes. At
an inserted prime r in I_i the fresh primes other than its own
dummy have symbol that of P_s (d_i*−d_kl)/L_kl. This can be
specified independently when choosing r by quadratic reciprocity,
using the unique private prime for that difference. These primes
are disjoint from all other constrained factors including F.
For L_kl involving other insertions their symbols are fixed by
splitting, and L has no I_i factor except for the own dummy.
The own dummy symbol is set by the next digit of N at r.

The squareclasses of positive G_i are J_i I_s, since
t_i−root_ij=alpha_i L_ij p_ij/(P_s W²);
the seven copies yield precisely these classes. At original scalar
primes all G_i are local squares by the leading terms in local.md.
Therefore [J_i/p]=[P_s/p] at each p in S', whose sum over S' is
zero by the two assigned links per inserted scalar prime.
At q_i the other G_j give the prescribed rows because P_s is split,
and [S/q_i]=1 by the initial choices. For each fresh p in J_i
the value [S/p] is fixed by the congruences already given. Its sum
over these leaves is zero by reciprocity with S, as in graph.md.
For each pair of distinct ordinary groups prescribe the binary matrix
of fresh cross-symbols to make each fresh exterior sum equal [S/p].
For rows of fresh J_i against fresh J_j the required total is
[q_i/q_j] plus the prescribed J_i bit at q_j, because [S/p] sums
to zero on the seven fresh leaves, and all their symbols with
I_j vanish. The column total is [q_j/q_i] plus the prescribed
J_j bit at q_i, equal by reciprocity since each pair of centre
rows has complementary cross bits.
Thus a matrix exists by filling one last row and column. To realize
these entries use, modulo p_kl,
p_ij ~ P_s (d_kl−d_ij)/L_ij.
The unique private prime for this cross pair allows its symbol to be
changed by changing the Legendre bit of N at that prime; all p_kl
are 1 mod4. This affects no other cross pair, or prescribed earlier
symbols. All choices of rays can be completed after this operation.
Finally choose h by CRT as in prime.md and take j_i=h i.
