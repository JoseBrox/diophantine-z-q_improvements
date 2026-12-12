# Independent review of the support and cover in twenty variables

The Astra 6.3 source agent checked the [three-root cover](README.md) with its [corrected local estimates](local.md). The single parameter is the normalized abscissa on the congruent-number curve. The review concerns the reduction relative to the parent inputs. The [prime-pattern audit](prime_review.md) examines the extension of Sun's argument.

## Input and exceptional support

At \(c\equiv5\bmod8\), the four differences with the fixed roots have
2-adic depths \(0,0,0,2\), respectively. At odd exceptional primes and
the anchor the four depths vanish. For \(v_p(X)=-m<0\), the moving
summand has odd valuation \(9-2m\), so no equality with a fixed depth
is possible. Thus \(v_2(F)\le0\) and \(v_p(F)\le1\) at the odd fixed
primes, including the anchor. At the anchor the exact valuation
is \(1+4\min(0,9-2m)\). Outside the fixed set all four moving
differences have valuation \(-2m\), and the fixed product has valuation
at most one by the squarefree search and the exclusion of prime
divisors of the fixed differences. This proves reflection by
\(v_p(F(X^2+1))<0\). Extra divisors of the fixed product are charged
in the height constant, even if they cancel a raw odd depth of
the moving product.

The carrier prime support, H4.1 set including 2399, and all
within-list differences and normalizer differences must be in the
permanent exceptional set. The separate anchor is in the support
of \(\lambda\). Every further prime divisor of a difference of two
shifted positions and all divisors of their denominators belong to the
congruence support for the particular input. In the prescribed order
there is no dependence of a permanent coefficient on a later
choice of integral input. In particular the private prime restrictions
on \(F\bmod p^2\) persist since \(9>2\), and \(\beta/(S_i^2-21)\)
has positive valuation uniformly there. The squarefree sieve for the
constant \(c\) can be performed after these choices. None of the
private primes divides \(F\).

## Support of the cover

Denote by \(I_i,P_s\) the products of the ordinary and scalar
insertions. With \(j=*\) the distinguished position, the rational
normalizations \(L_{ij}\) have classes
\[
 [L_{ij}]=[(Fq_a)^{[i>0]}I_i^{[j=*]}].
\]
Indeed at an old scalar prime of odd depth \(f\), the depths of U,V
are even and at most \(-10f,-30f\), giving normalization depths
\(v(U)+f,\ v(V)+f\) in the two moving lists. At \(q_a\) only the
two moving lists have depth \(-1\), by choice of their offsets.
At an ordinary insertion exactly its distinguished position has
depth one. At every other place in the congruence support take the
specified units and sufficiently large even polar depths where
required. In particular polar depth 20 at 2 and 3 dominates all
fixed offsets and U,V there. Outside the support the coefficients
are integral and the final primitive values are the fresh primes.
The prescribed norm classes are possible at 2,5,7 because the displayed
\(L_{ij}\) are squares there. This uses all 12 ordinary insertions
for a given distinguished position, each nonsquare modulo 7.

It follows from
\(t_i-r_{ij}=\alpha_i L_{ij}p_{ij}/(P_sW^2)\)
that \([G_i]=[J_iP_s]\) and
\([D_*]=[FJ_0J_1J_2P_s]\). The classes of \(D_*FG_i\) are
\([J_1J_2],[J_0J_2],[J_0J_1]\), respectively. Thus the group
kernel labels give the three required roots simultaneously. At an
original scalar prime the achieved \([G_i]\) are squares, so each
exterior sum from that vertex equals its symbol against \(P_s\).
These sum to zero over the original scalar vertices because each
insertion has exactly two original neighbors. As \([F]\) has type
3 modulo 8, reciprocity with the centre \(q_i\) gives zero total
common bit over the seven fresh leaves in \(J_i\). For any pair
of ordinary groups the two centre bits are complementary and so are
the two centre-to-centre symbols. Hence the row and column sums
required of the cross-leaf matrix have equal total, whether zero
or one. The private prime for that pair occurs to odd depth in
no other difference and contributes one independent bit of N. At
ordinary insertions all earlier choices use the insertion prime's
own character, independently of those later bits of N. The
adjustment therefore preserves the insertion links. The simple
two-position dummy application of Sun 10.2 for each insertion has
a compatible residue pair with zero step modulo the conductor, even
with the prior odd-order avoidance conditions. In the final CRT
the two orders at each fresh place have 2-parts dividing 64, and
all their odd factors have the required coprimality including
against the previously fixed index modulus.

For arbitrary rational zeros, \(w\ne0,\pm1\) and \(F,G_i\ne0\)
by the guards. At good primes the three reductions are distinct.
If \(w\) is integral and some \(FG_i\) is odd in valuation, exactly
that one branch has positive odd depth \(v(w-a_i)\). If \(w\) is
polar all three differences have that common valuation and the
presence of one odd depth implies that all three are odd. In both
cases \(v(J)\) is odd. For odd \(v(F)\) there is always a negatively
even argument, since the two shifts have distinct even negative
depths exceeding the possible common linear contribution when T is
integral, and a negative odd T permits at most one cancellation.
This gives a scalar test regardless of any overlap. When \(v(F)\)
is even the ordinary gate is a unit. The H4.1 estimate charges all
untested overlaps to the scalar radical. A pole of an argument
with odd depth contributes odd valuation to its monic seven-factor
product. No untested infinity contact remains.

## Local score

At the old scalar places the limiting identity
\[
 J/(3C^2 F)=u^{-1}\,(t_1/U)(V/t_2)
               \prod_i G_i(t_i)/t_i^7
\]
for \(T=q_0F^{-2}u\) is obtained by direct cancellation. Each
correction after \(u^{-1}\) equals one modulo p as a function
of the unit u and has derivative zero modulo p. This gives
the stated Hensel precision. Each ordinary gate gains at least
\(2002v(F)\), outweighing all possible clipped pole orders.
At scalar insertions one has \(v(D_*)=-21,\ v(R_\infty)=11\);
hence \(v(J)=1\) and the ratios of the normalized roots give
\(R_l^2\equiv F c_l\). At an ordinary insertion or fresh contact,
the matching gate has its zero from the marked factor, and
every nonmatching gate can take arbitrarily large depth from
movement of \(w\). A finite nonzero limiting ratio there has
a nonzero rational sum-of-squares denominator. The shared
bound \(4k+2\) suffices even for a clipped test of valuation
\(-2\). At other odd primes away from the core the squareclass
of \(J\) already makes the valuation of the pole argument even.

At the odd core primes one must treat the rational gate factors
separately from field-valued clipped tests. At inert primes \(-1\)
is a square in the residue extension. Here \(v_3(J)=1-420+500+2a\)
and \(v_{q_i}(J)=-7+500+2a\) are odd, so \(2v(J)+4v(E)\ne0\)
in all the unramified slots. At 2, if \(JE^2\) is a unit, write
\(E=(\sqrt2)^m\epsilon\) with \(\epsilon\) a unit. Then
\(\epsilon^2\equiv1\bmod2\) and \(2^mJ\) is an odd rational
unit. Thus \(1+(JE^2)^2\equiv2\bmod4\). This proves the claimed
lower bound \(-2v(J)-1\) in every case. At real places all denominator norms
in the tested rational expressions are nonzero on the prescribed
short interval after the finite point exclusions. The intermediate
value argument near \(J=1/4\) avoids the excluded value itself.
The odd multiples giving this approximation preserve the finitely
many required p-adic approaches to the specified two-torsion limits.

Run `python -B audit20.py` for finite supplementary verification.
The arguments above apply with unbounded depths and support sizes.
