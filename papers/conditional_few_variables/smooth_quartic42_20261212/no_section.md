# Excluding every isogeny section by specialization

Work in characteristic zero. Let \(C\) be a smooth projective
geometrically integral curve, with \(f:C\to\mathbf P^1\) of degree
\(m\ge2\) and at least one pole of odd order. Take a finite regular
value \(B_0\) of \(f\), and \(\kappa=(qq')^2\).
The [exceptional-curve argument](log.md) reduces the problem to
excluding a rational section of
\[
 f(z)=8\kappa\big(X^4+T t_0(A) X^2\big)+B_0+w                    \tag{1}
\]
over a translated semiabelian isogeny to \(S\times\mathbb G_m^2\).
Here \(S\) is the carrier surface or a point, \(t_0\) is nonzero
in its function field, and \(T,w\) are the two independent torus
coordinates.

Translate the source of the isogeny to absorb any target translation
over an algebraic closure. Since a sufficiently divisible multiplication
kills its finite kernel, an isogeny in the reverse direction has
composite multiplication by a positive integer \(n\). Pull the
putative section back along this dominant map, then enlarge the
coefficient field to an algebraic closure \(k\) of the function
field of \(S\). Writing \(\alpha=t_0([n]A)/2\in k^\times\),
or the corresponding constant for fixed \(A\), gives
\[
 z,X\ \text{defined over }k(u,v),\qquad
 f(z)=8\kappa Y^2+b,\qquad
 Y=X^2+\alpha v^n,\qquad b=B_0+u^n-8\kappa\alpha^2v^{2n}.        \tag{2}
\]
The two powers \(u^n,v^n\) come from \(w,T\) respectively.

## A smooth special fibre

View \(b\) as transcendental over \(k\). The smooth projective
completion of
\[
                  D_b:\quad 8\kappa Y^2=f(z)-b
\]
is geometrically integral. It is a double cover of \(C\) branched
at the \(m\) distinct zeros of \(f-b\) and the odd poles of \(f\).
Their total number is even and at least four. In degree two there
must be two simple poles and in degree three at least one odd pole.
Hence the genus is at least one by Riemann–Hurwitz. The same
holds at \(b=B_0\). These double covers form a smooth proper
family near \(B_0\). Indeed, normalize the product with \(C\)
in the double cover. The zeros form disjoint local étale sections
away from the critical values. At each pole remove the even part
of its order from the radicand by multiplying by the appropriate
square of a local parameter. The resulting local cover is étale
or simply branched on the constant pole section.

Make the base change \(b=B_0+s^{2n}\), \(u=s^2U\), \(v=sV\).
Over \(k(s)\), (2) gives a rational map from the constant smooth
projective model \(H\) of
\[
                     U^n-8\kappa\alpha^2 V^{2n}=1
\]
to \(D_{B_0+s^{2n}}\). The polynomial in \(U\) is Eisenstein at
any simple zero of \(1+8\kappa\alpha^2 V^{2n}\) when \(n>1\).
The case \(n=1\) is linear. This proves geometric integrality,
and the same calculation with \(b-B_0\) in place of \(1\) works
over an algebraic closure of \(k(b)\).

The map extends over \(s=0\). Indeed resolve the rational map
from the smooth surface \(H\times\mathbf A^1_s\) near that fibre
by point blowups. The exceptional trees of rational curves have
constant image in the positive-genus special fibre by Riemann–Hurwitz.
They are connected, so the closed graph projects with singleton
fibres to the original surface. That proper birational projection
is finite and the surface is normal, proving extension.
The degree of the pullback of a relative ample line bundle to
\(H\) is constant in this family.

The defining functions on the original field are unchanged by
\[
 (s,U,V)\ \longmapsto\ (\zeta s,\zeta^{-2}U,\zeta^{-1}V),
 \qquad\zeta^{2n}=1 .
\]
Equivariance extends to the special fibre by separatedness.
There the target action is trivial, hence the specialized map
factors through the quotient of \(H\). That quotient is rational.
Indeed \(a=U/V^2\) is invariant and
\(V^{2n}=1/(a^n-8\kappa\alpha^2)\). The invariant field equals
\(k(a)\) since the group acts faithfully with order \(2n\).
The special map is therefore constant. Its degree is zero, so
the geometric generic map is constant as well.

## Descent and the final square

Geometric integrality of the original generic curve in \(u,v\)
over \(k(b)\) implies that \(k(b)\) is algebraically closed in
its function field. The geometric constancy just proved yields
\(Y,z\) defined over \(k(b)\). If \(Y=0\), then \(f(z)=b\)
gives a degree-one section, impossible by multiplication of
degrees. Otherwise take a simple root \(v_0\) of
\(Y-\alpha v^n\) over an algebraic closure of \(k(b)\). The
projection of the generic source curve to the \(v\)-line is
unramified there, since
\[
      u^n=b-B_0+8\kappa\alpha^2 v_0^{2n}
          =b-B_0+8\kappa Y^2\ne0 .
\]
Equality to zero would make \((B_0-b)/(8\kappa)\) a square in
\(k(b)\), contrary to its simple zero. Thus \(Y-\alpha v^n\)
has a simple zero on the source curve. This contradicts
\(X^2=Y-\alpha v^n\) and excludes (1) on every isogeny.
