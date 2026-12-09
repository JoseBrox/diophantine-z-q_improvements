# Infinitely many prepared fibers with no simultaneous square witnesses

There are infinitely many \(0<\beta<1/4\) in the rational squareclass of \(7\), tending to zero, with \(v_p(\beta)>0\) for every prime \(p\le37\) and all negative valuations even, for which the equations

\[
Y^2=1+\beta(s^2-1),\qquad Z^2=1+\beta(s^2-4)
\]

have no common rational solution. The construction uses fixed integers, elementary quadratic reciprocity and an explicit biquadratic norm. The companion checker uses only Python's standard library.

## Fixed constants and the infinite sequence

Let \(K=4\prod_{3\le p\le37}p=14841476269620\) with the product over odd primes, \(a=58379,\ \ell=300301,\ \rho=134475,\ c=2\prod_{3\le p\le37,\ p\ne7}p\) with the same prime convention, and \(J=Ka^2\). Trial division verifies that \(a,\ell\) are primes. Direct modular arithmetic gives

\[
\ell\equiv5\pmod8,\qquad \rho^2=7\pmod\ell,\qquad
(K/2)^2+7a^4=2J\rho\pmod\ell.
\]

Every odd prime divisor of \(3\cdot7J\), as well as \(\rho\), is a nonzero square modulo \(\ell\). Set

\[
D=(7a^2-\ell c^2)^2-7(K/2)^2,\qquad n=2Ka|D|j,\qquad j=1,2,\ldots .
\]

Here \(D\ne0\) since 7 is nonsquare. Define

\[
m=K/2+\ell c n,\qquad N=m^2+7a^4-\ell a^2(c^2+7n^2),\qquad A=N^2-7J^2,\qquad \beta=7J^2/N^2.
\]

The polynomial \(N\) has positive quadratic coefficient \(\ell(\ell c^2-7a^2)\) and positive linear coefficient. Thus \(N\) grows strictly for \(n\ge0\), and the sequence gives distinct positive \(\beta\to0\) for sufficiently large \(j\). At \(p=2\), \(N\) is odd. At odd \(p\mid K\) other than 7, \(n,c,K\) vanish modulo \(p\), so \(N=7a^4\ne0\bmod p\). At 7, \(N=-\ell a^2c^2\ne0\bmod7\). At \(a\), \(N=(K/2)^2\ne0\bmod a\). This proves \(\gcd(2J,N)=1\), so the valuations have the asserted properties, including \(v_2(\beta)=4\).

## Prime divisors of the norm

We have \(N=2J\rho\bmod\ell\), hence \(A=21J^2\ne0\bmod\ell\). Every prime divisor \(p\) of \(A\) is odd and coprime to \(7J\ell\). The residue \(e=-N/J\bmod p\) satisfies \(e^2=7\), so this covers every possible prime divisor, including the exclusion of primes inert in \(\mathbb Q(\sqrt7)\). The polynomial identity in that quadratic field is

\[
N+J\sqrt7=(m+a^2\sqrt7)^2-\ell a^2(c+n\sqrt7)^2.
\]

Reduction at \(\sqrt7=e\) gives \((m+a^2e)^2=\ell a^2(c+ne)^2\bmod p\). If both linear expressions were zero, multiplying the first by \(e\) and using \(ne=-c\) would give \((K/2)e+7a^2-\ell c^2=0\bmod p\). Squaring forces \(p\mid D\), hence \(p\mid n\), whence \(p\mid c\). This is impossible because every prime divisor of \(c\) divides \(2J\). Therefore \(\ell\) is a nonzero square modulo \(p\). As \(\ell=1\bmod4\), quadratic reciprocity proves that every prime divisor of \(A\) is a square modulo \(\ell\).

## Squareclass obstruction

A solution would give a primitive integral quadruple satisfying

\[
x^2=7y^2-7At^2,\qquad y^2-z^2=21J^2t^2,
\]

by setting \((x,y,z,t)=(7Js,NY,NZ,1)\) before clearing denominators. A primitive solution has \(t\ne0\), as \(t=0\) forces \(x^2=7y^2\) and then all four coordinates vanish. Define \(F_\pm=5y-2z\pm21Jt\), \(G_\pm=Ny-Jx\pm At\). Direct identities give

\[
F_+F_-=(2y-5z)^2,\qquad 7G_+G_-=(Nx-7Jy)^2.
\]

Choose any nonzero mate of each pair, with product \(H\). For odd \(p\nmid 3\cdot7JA\), the two \(F\) forms cannot both vanish modulo \(p\), since that would imply \(t=0,\ y=\pm z,\ 5y=2z\), hence all coordinates vanish. The two \(G\) forms cannot both vanish either, as that would give \(t=0,\ Ny=Jx,\ x^2=7y^2\) and consequently \(Ay^2=0\bmod p\). The identities prove \(v_p(H)\) is even. If one form vanishes exactly its nonzero mate is a unit at every such prime by the same argument.

Since \(A=1\bmod8\), primitivity gives \(t\) odd. Indeed if \(t\) were even then even \(y\) would force every coordinate even, and odd \(y\) would give \(x^2=3\) or \(7\bmod8\). For odd \(y\), \(F_\pm\) are odd and the even \(G_\pm\) differ by \(2At\) with valuation one. For even \(y\), \(y=2\bmod4\) would give \(x^2=5\bmod8\), so \(y=4u,z=4v\) with \(u^2-v^2=21(J/4)^2t^2\), hence \(u\) odd and \(v\) even. The \(G_\pm\) are odd while \(F_\pm/4=5u-2v\pm21(J/4)t\) are even and differ by an integer of valuation one. In either case the tangent identities ensure that switching between two nonzero mates preserves valuation parity, proving \(v_2(H)\) is odd.

Thus the squareclass of \(H\) has odd 2-adic valuation and otherwise is supported on \(-1\) and odd primes dividing \(3\cdot7JA\). All the latter classes are squares modulo \(\ell\), as is \(-1\). Since 2 is a nonsquare modulo \(\ell\), the \(\ell\)-adic unit part of \(H\) must be a nonsquare modulo \(\ell\).

At \(\ell\), however, \(x=\pm Nz/(2J)\) and \(y^2-z^2=21(Jt)^2\). Primitivity ensures \((Jt,y,z)\ne(0,0,0)\). Parametrize

\[
(Jt,y,z)=\lambda(2vw,\ v^2+21w^2,\ v^2-21w^2),\qquad\lambda\ne0,\ (v,w)\ne(0,0).
\]

This covers the whole conic, using \(v=1, w=Jt/(y+z), \lambda=(y+z)/2\) when \(y+z\ne0\) and \(v=0,w=1,\lambda=y/21\) otherwise. Now

\[
F_\pm=3\lambda(v\pm7w)^2,
\qquad G_\pm=\begin{cases}
(N\lambda/2)(v\pm42Jw/N)^2 & x=Nz/(2J),\\
(3N\lambda/2)(v\pm14Jw/N)^2 & x=-Nz/(2J).
\end{cases}
\]

The identities use \(N^2=28J^2\) and \(A=21J^2\bmod\ell\). At least one mate of each pair is a unit by the preceding primitivity arguments. The product of two unit mates has square residue, as \(N/2=J\rho\) and both \(J,\rho\) are squares modulo \(\ell\). The tangent identities imply that switching between two nonzero mates preserves the squareclass of the \(\ell\)-adic unit part, since 7 is also square modulo \(\ell\). This contradicts the preceding nonsquare conclusion.

The obstruction concerns simultaneous square witnesses. An obstructed value of \(\beta\) need not arise from an integer input of a particular detector.

## Local solvability at every place

Every sufficiently large member of the sequence has a point over every completion of \(\mathbb Q\). Over the reals set \(s=0\), since \(0<\beta<1/4\). At \(p\mid 2\cdot3\cdot7J\) also set \(s=0\). The required two units are \(1\bmod p\) at every odd such prime and \(1\bmod8\) at 2, hence are local squares.

At any remaining prime where 7 is square modulo \(p\), choose \(t=p, y=1\) in the homogeneous equations. Both \(7(1-Ap^2)\) and \(1-21J^2p^2\) are squares by their nonzero square residues, giving \(x,z\) and \(t\ne0\). This covers every prime divisor of either \(A\) or \(A-21J^2=N^2-28J^2\), since \(7=(N/J)^2\) or \(7=(N/(2J))^2\) at the respective prime. At all remaining primes the two diagonal quadrics have smooth complete intersection in projective three-space. Indeed the four coefficient pairs of their pencil are \((1,0),(-7,1),(0,-1),(7A,-21J^2)\). Under the exclusions every two-by-two minor is nonzero modulo \(p\), so a point where the gradients were dependent could have at most one nonzero coordinate, which is impossible on the intersection. This smooth complete intersection is geometrically connected by the projective complete-intersection connectedness theorem, hence geometrically integral. Adjunction gives genus one. The Hasse–Weil bound \(\#C(\mathbb F_p)\ge p+1-2\sqrt p>0\) supplies a smooth point; Hensel's lemma lifts it. If the reduced point has \(t=0\), then its nonzero coordinates give \(x^2=7y^2\), putting it in the split case already handled. This proves local solubility with an affine parameter in all cases. These fibers therefore give failures of the Hasse principle.

## Any finite collection of odd preparation primes

More generally, prescribe any finite set of odd primes and lower bounds on their positive valuations. Enlarge the set to \(S\) containing 3 and 7, and use \(K=4\prod_{p\in S}p^{e_p}\) with positive integer exponents large enough for those bounds. The dyadic valuation of \(\beta\) remains four. We give the existence argument for replacement constants here; the preceding fixed example uses no distribution theorem for primes.

Put \(M=\mathbb Q(i,\sqrt p:p\in S)\) and \(L=M(\sqrt[4]7)\). The quadratics in \(M\) have squareclasses generated by \(-1\) and the odd primes in \(S\), so \(\sqrt2\notin M\). As \(\sqrt7\in M\), one has \([L:M]\le2\). If \(\sqrt2\in L\) then \(L=M(\sqrt2)\) would be abelian over \(\mathbb Q\). This is impossible because \(L\) contains the nonabelian splitting field of \(X^4-7\). Explicitly the polynomial is Eisenstein at 7, the real quartic root field misses \(i\), and the splitting field has degree eight. Its automorphism sending the positive fourth root to \(i\) times itself while fixing \(i\) does not commute with complex conjugation. Thus \(\sqrt2\notin L\). The fields \(L\) and \(\mathbb Q(\sqrt2)\) are Galois and linearly disjoint, so the Galois group of their compositum has a central element acting trivially on \(L\) and nontrivially on \(\sqrt2\). Chebotarev gives infinitely many unramified primes \(\ell\) with this Frobenius. They split in \(\mathbb Q(i)\) and have 2 nonsquare, hence \(\ell=5\bmod8\). Every \(p\in S\) is square modulo \(\ell\), and 7 admits a fourth root there. We may choose \(\ell\notin S\). [Chebotarev and Dirichlet](https://math.stanford.edu/~conrad/154Page/handouts/dirdensity.pdf)

In \(\mathbb F_\ell\), choose \(r^2=3\) and choose a square \(\rho\) with \(\rho^2=7\). Seek \(a\) satisfying \(K/(2a^2)=(2\pm r)\rho\). Both values of \(a^2\) are nonzero squares since \(K,\rho\) are squares and \(2(2\pm r)=(r\pm1)^2\). The ratio of choices of their square roots is \(\pm(2+r)\) or its inverse. This is nonsquare, because \(2+r=(r+1)^2/2\) and \(-1\) is square. Thus one of the two branches makes \(a\) itself a quadratic residue. Choose a positive prime in that residue class modulo \(\ell\), outside \(S\), by Dirichlet's theorem. Multiplication of the identity \(((2\pm r)\rho)^2-4\rho((2\pm r)\rho)+7=0\) by \(a^4\) gives precisely \((K/2)^2+7a^4=2Ka^2\rho\bmod\ell\).

Choose \(c=2^h\prod_{p\in S,\,p\ne7}p\) with \(h\ge1\) large enough for \(\ell c^2>7a^2\). The preceding norm, primitivity, local solubility and tangent arguments now apply verbatim with these constants. At prescribed odd primes one has \(v_p(\beta)=2e_p+\mathbf{1}_{p=7}\), and the real parameter still tends to zero.
