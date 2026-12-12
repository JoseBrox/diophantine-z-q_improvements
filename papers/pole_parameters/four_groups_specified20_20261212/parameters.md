# Explicit finite choices and the two height contradictions

This file fixes one polynomial by a deterministic finite search for
its constants. Whenever a congruence choice is nonunique, take the
least nonnegative allowed residue, or first tuple in lexicographic
order on the finite residue product, and the least eligible prime
above all preceding primes and all given lower bounds. Order lists
by i, then j, and pairs lexicographically. For tuples of positive
integers with a lower bound use least max norm, then lexicographic
order. Use the private preparations in prep.md with A=B1=1.
Use all primes <=1000, the primes of the five-contact source set
(including 2399), 2,7, the q_i,q_a, the private primes, the primes
in the fixed differences and beta as the exceptional set. All
additional large primes q_i,q_s,q_a and private primes are >10^17;
when needed choose a private prime outside the finite support of
forbidden equalities of the two scaled lists of fixed differences.
The anchor q_s is separate, never a member of the exceptions.
Take beta=(2·3)^10 times the product of q_i,q_a and all private
primes, and lambda the ninth power of the product of all exceptions
and the anchor.

Use d=1. In the progression for c from prep.md also avoid p² dividing
any individual c−r, P(r)=0, at every p outside the prescribed set
including the anchor. This is possible by an elementary sieve. In
the progression c=c0+M0 j for 1<=j<=J, each of the four factors
excludes at most J/p²+1 indices. Only p=O(sqrt(J)) matter,
with constants depending on the fixed progression. Thus at most
4J sum_(n>1000) n^(-2)+O(sqrt(J)) indices are excluded, fewer
than J for large J. The within-list differences ensure that no
outside prime divides two factors. This construction is effective
by searching c and factoring the four ordinary integers. At a
denominator prime of X outside the prescribed set
v(F)<=1+8v(X), and inside it v(F)<=1 by the even valuations of
the fixed differences c−r (at 2 only r=−343 has depth 2).
Thus 1+F(X²+1) is nonintegral at every pole of X.

Write B0 for the product of all fixed exceptions and the anchor
multiplied by P(c). Define the integer
\[
 H_0=10^{100} ( B_0^4+1+c+\lambda+\beta+
 q_s+q_0+q_1+q_2+q_a+|u_1^0|+|u_2^0|),\qquad
 N_{\rm depth}=10^6 H_0 .
\]
This is N in the scalar test, unrelated to the numerator N in
prep.md. We verify its sufficiency directly.

By the explicit five-contact estimate H4.1 as quoted in the
quartic source (apply to Y/32 and t_i/32), h(Y)<=H0 M^4
and h(t_i)<=H0(MR)^4. Here R and M are the radicals in README.
Indeed the source constant is bounded by
75·2^68·3^16·5^16·7^4 and the argument radical by B0 M
or B0 MR. Use E(s)<=s and log s<=s. Then h(X)<=2H0 M^4,
h(F)<=12H0 M^4 and h(gamma)<=20H0 M^4 by the product
and sum inequalities, counting log 2 for each addition.
Write H=H0(MR)^4. Consequently h(T)<=2H, h(D)<=25H,
h(U),h(V)<=24H. Recovering 7r0² and 7r1² from the signed
square roots gives h(r_i)<=100H. Recovering S_i²=21+beta/r_i
then gives h(S_i)<=60H.

For the generator and torsion one may use the snapshot, or the
elementary proof in the [saturation proof](../../../docs/audits/compact_quartics_20261212/saturation.md). The latter gives
2 hhat(G)>=4(log(7)/2−log(2))>1 and
h(x([i]G))>=i²−3. Apply Theorem 1.1 of
papers/effective_sums/effective_torsion_sums_20261117_v62.tex
to Z_agg=S0+sqrt(2)S1+3(3−sqrt(2))+1, with r=3, A3=8,
B3=log(12), R_K=0. Thus
B²<=2h(Z_agg)+100 using 8log B<=B²/2+8 (and the trivial
bound if B=2). It follows that
\[
 B^2\le N_{\rm depth}(MR)^4,\qquad
 h(\gamma)\le N_{\rm depth} M^4.
\]
Let N=N_depth. If Delta is nonzero, B^(25/16)<=20^(1/16) N,
impossible because B>=q_s^N>exp(N). If Delta=0 but n differs
from gamma, the inequalities in README give
\[
 (31/16)\log B\le \log N+4\log M+(\log 2+N M^4)/16
 \le (2N+5)M^4.
\]
In contrast log B>=(q_s^N M^16−1)log2, again impossible.
All constants are now specified independently of the input.
