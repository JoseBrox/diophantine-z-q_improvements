# Ordinary-abc quartic: a projective 49-coordinate pole

**Theorem.** Under exactly the arithmetic hypotheses of the [50-coordinate
parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md)
(in particular ordinary rational abc), for every sufficiently large fixed
positive B = 1 mod 8 the sum of the 39 integer quadratic residuals in
quadrics.json has rational input projection Z. It has 49 coordinates
including X, exact degree four and content one. The cutoff is still
ineffective. This is a relative transfer; none of the parent's
arithmetic suppliers is asserted to follow from abc.

## 1. Exact replacement

Keep every point, height, contact, detector and norm row of the pinned
50-variable parent, including the unit cu=1 and reciprocal gate
(t0-1)(u+Ds)=1. Remove only the eight coordinates at old indices 32--39
(Ks, es, Us, p', Vs, q, Ps, Qs), and the six rows named
detector0.pole.* and single.reciprocalPoleInput. Insert seven coordinates
P0,Z0,p0,q0,L0,U0,V0 with these five literal quadrics (R=7c is an
abbreviation, not a coordinate):

    R P0=p0^2,   R Z0=q0^2,
    L0=1-P0 Z0,
    U0 V0=t0^2-R,
    (L0+P0-Z0)U0=(L0-P0+Z0)V0.

This is the projective pole from the previous lead growth circuits,
transferred here to the reciprocal ordinary-abc route. All retained
variables through x31 keep their old indices. New indices 32--38
are the seven listed coordinates; old indices 40--50 become 39--49.
In particular Ds,c,u are now x39,x40,x41. No new inverse or guard
coordinate is used.

## 2. Soundness on every rational fiber

The parent's Sections 2--4 give the contact lower bound and independent
existence of at least one consumed good odd prime for sufficiently
large B. At any such prime p outside the fixed exceptions, put
mu=v_p(u)>0 odd. Then v_p(R)=-mu. Each nonzero P0 or Z0 has odd valuation
by its square row. For either such value Z, 1+Z and 1-Z are nonzero and
have the same valuation min(0,v_p(Z)); this also holds for Z=0.

If 2v_p(t0)>v_p(R), including t0=0, then U0 V0 has valuation -mu,
finite and odd. Both factors are nonzero. The last row factors exactly as

    (1+P0)(1-Z0) U0 = (1-P0)(1+Z0) V0.

The four factors are nonzero and the two products of factors have
equal valuations. Thus v_p(U0)=v_p(V0), contradicting odd v_p(U0 V0).
Equality 2v_p(t0)=v_p(R) is impossible by parity. Consequently
t0 is nonzero and v_p(t0)<-mu/2 at **every** consumed prime. This is
precisely the implication needed in parent Section 2; no equivalence of
the projective system with the native system at every arbitrary fiber
is assumed. The reciprocal gate gives v_p(Dg)>-mu/2, and the same
trace/norm estimate gives the successful slot of W.

Now apply parent Sections 3--4 literally, including discarding the
nonunit X primes in the radical budget. The strengthened p^2 comparison
at unit-input primes yields the same strictly positive height margin
20309/199400, hence X=0 or X=m in Z. All zero point, secant, pole and
comparison fibers are covered by the same arguments. In particular
the local projective proof never divides by a projective coordinate.

## 3. Ordered integer realization

Take precisely the genuine parent witness for any integer X, including
its zero-input chart. Before filling the pole registers, parent Section
5 proves that b=R/t0^2 lies in (0,1), has square reduced denominator,
is in the class 7 over Q_2 and v_2(b)>=4. Here we retain the same
class-seven native pole theorem (BB/Burungale as in the pinned parent).
It supplies e,p,u0,v0,q with

    e^2+b p^2=1,   u0 v0=e(1-b),   u0^2-v0^2=b q^2.

Since b is nonsquare, e is nonzero; since b<1, both u0,v0 are nonzero.
Choose e,u0,v0 positive by the sign symmetries. All denominators in
the following lift are nonzero:

    P0=(1-e)/(1+e), Z0=(u0-v0)/(u0+v0),
    p0=R*p/(t0*(1+e)), q0=R*q/(t0*(u0+v0)),
    L0=1-P0*Z0, U0=t0*u0, V0=t0*v0/e.

Direct substitution gives all five rows: the first two use
1-e^2=b p^2, u0^2-v0^2=b q^2 respectively; the product uses
u0*v0/e=1-b; the ratio uses (1+P0)/(1-P0)=1/e and
(1+Z0)/(1-Z0)=u0/v0. The lift works even when p or q is zero.
Thus every integer has a lift without a further arithmetic hypothesis
or any assumption of density on an arbitrary fixed fiber.

## 4. Replay and scope

Pinned parent blob db36624fe070015ccda873f2602f08508a3ba351.
Run node computation/abc_projective49_20261208/build.mjs /path/to/parent/quadrics.json.
The two exact expansion algorithms (pair-symmetric sparse monomials
and independent ordered pairs in exponent vectors) were executed for
the parametric polynomial and B=1,9,65. All agree. The parametric sum
has 1034 parameter-separated terms and 1030 coordinate profiles;
each of those three fixtures has 1030 monomials, degree 4, full
support 49, maximum coefficient 5531402752 and content 1. The
coefficient of X^4 is 1 independently of B. Fixtures are not asserted
defining. The full inherited arithmetic audit, local repository
verification and a new explicit sufficient B are outstanding (the
container cannot resolve github.com). The 50-coordinate parent and
48-coordinate degree-eight tradeoff remain archived.

Credit: the original paired point/comparison charts derive from Gabe
Conant's notes with Astra 6.2 and earlier project work; the previous
lead developed the projective pole for the growth circuits. This
transfer is a new complete conditional variable-count reduction,
not a new proof of BB or ordinary abc.
