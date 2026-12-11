# A divisible pole is necessary for a rational torus identity

Retain the elliptic trace \(r\), isogeny \(A'\), and algebraically closed characteristic-zero field \(k\) of the [torus-identity theorem](README.md). Let \(n\ge2,\ \ell\ne0\), and let \(\mu\in k(Z)\) have degree \(M\ge2\).

**Theorem.** If \(g\) is nonconstant in \(s\) and
\[
           X(s)^n+r=s^\ell\mu(g(s))\qquad (X,g\in k(A')(s)),
\]
then \(n\mid\ell\) and at least one pole of \(\mu\) has order divisible by \(n\). In particular \(\deg\mu\ge n\), or \(\deg\mu\ge n+1\) if \(\mu\) has multiple poles. Both degree bounds are sharp. The result is unconditional over the indicated function field.

## Descent to a generic curve

By the [preceding theorem](README.md), it suffices to treat \(n\mid\ell\). By inverting \(s\), take \(\ell>0\). Put \(w^{n\ell}=r\), \(t=s/w^n\), \(x=X(w^nt)/w^\ell\), \(z=g(w^nt)\), and let \(Y_0\) be a smooth projective model of the cyclic surface cover. The target curve over \(k(t)\), denoted by \(B\), is the smooth completion of \(x^n=t^\ell\mu(z)-1\). If its genus is at least two, the Albanese argument makes the map from \(Y_0\) constant: the irregularity of \(Y_0\) is two by the [cyclic-cover calculation](README.md#cyclic-cover-and-base-change); its dominant map to \(A'\) induces a surjection on Albanese varieties, so the Albanese image of \(Y_0\) is the whole Albanese surface. After extending the rational map to \(B\) across base points (rational exceptional curves are contracted), a nonconstant map would give a homomorphism whose image is a positive-dimensional abelian subvariety inside the Abel–Jacobi curve, impossible in genus at least two.

The only lower-genus cases that can occur if no pole order is divisible by \(n\) are handled at the end of the proof. In all but the explicitly contradictory trivial-twist case below, they give the same conclusion: \(x,z\) are constant in the surface coordinates. Geometric integrality then gives \(x,z\in k(t)\). For a primitive \((n\ell)\)-th root \(\zeta\), the deck action in the original coordinates fixes \(s\) and \(z\), sends \(t\) to \(\zeta^{-n}t\), and multiplies \(x\) by \(\zeta^{-\ell}\). Thus \(z\) and \(x/t^{\ell/n}\) lie in \(k(T)\), where \(T=t^\ell\). The identity becomes
\[
                       \mu(G)=F^n+Y,\qquad Y=1/T,
\]
with \(F,G\in k(Y)\).

## The Picard group and an unramified fibre

Take a pole of \(\mu\) as coordinate infinity and write \(\mu=P_0/Q_0\). The generic affine curve \(C^\circ/k(Y)\) given by \(\mu(G)-F^n=Y\) has ring
\[
   S^{-1}k[F,G,1/Q_0(G)],\qquad S=\{\,J(\mu(G)-F^n):0\ne J\in k[Y]\,\}.
\]
It is a localization of a unique factorization domain, and the generic fibre is smooth: an affine critical point would require \(F=0\) and \(\mu'(G)=0\), impossible at the generic value \(Y\). It follows that \(\operatorname{Pic}(C^\circ)=0\).

On the smooth projective completion \(C\), the boundary lies over the poles of \(\mu\). Over the pole of order \(m_i\), the cyclic projection \(\pi:C\to\mathbb P^1_G\) has \(d_i=\gcd(n,m_i)\) points of ramification index \(n/d_i\), all rational over \(k(Y)\). Indeed the leading coefficient at the pole is a nonzero constant in \(k\); extract an \(n\)-th root of the unit part in the completed local ring, and the monomial equation splits into \(d_i\) branches with this ramification. The deck generator \(\sigma:F\mapsto\zeta_n F\) permutes these points transitively, so each is fixed by \(\sigma^{d_i}\). The localization sequence for divisors shows that the boundary classes generate \(\operatorname{Pic}(C)\).

If there is just one pole and \(d_1<n\), then \(\sigma^{d_1}\) acts trivially on \(\operatorname{Pic}(C)\). In positive genus two distinct rational points cannot have the same degree-one divisor class; that would give a degree-one map to \(\mathbb P^1\). Thus every rational point is fixed and any affine point must have \(F=0\). But \(\mu(G)=Y\) is impossible by multiplication of degrees.

Now suppose there are at least two poles, all with \(d_i<n\). The operator
\[
                   \prod_{p\mid n,\ p\ {\rm prime}}(\sigma^{n/p}-1)
\]
kills the boundary classes, hence the whole Picard group: for every proper divisor \(d_i\mid n\) there is a prime \(p\mid n\) with \(d_i\mid n/p\). Apply it to the class of a putative affine rational point \(P\), for which \(F(P)\ne0\) by the same degree argument. The orbit of \(P\) has length \(n\) and is the full unramified fibre \(H=\pi^*[G(P)]\). The resulting relation makes two nonempty, disjoint effective sub-divisors of \(H\) linearly equivalent. The supports are distinct because subset sums of \(n/p\) over distinct \(p\mid n\) are distinct modulo \(n\): after division by \(n\), clear the product of those primes and reduce modulo each in turn. Consequently there is a nonconstant rational function with poles only on a proper sub-divisor of \(H\).

In fact \(H^0(C,\mathcal O(H))\) consists solely of pullbacks from the \(G\)-line. The weight-\(j\) eigensheaf of \(\pi_*\mathcal O_C\) has coefficients \(\lfloor j \operatorname{ord}(\mu-Y)/n\rfloor\) on the base, by testing regularity of \(a_j F^j\) at each place. The simple zeros contribute zero for \(0<j<n\); the pole contribution to the degree is \(-\sum_i\lceil j m_i/n\rceil\le-2\). Twisting by the rational point \([G(P)]\) therefore leaves sections only in weight zero. Any nonconstant pullback in this space has poles at every member of \(H\), a contradiction. This proves the claimed obstruction after descent.

## The low-genus cases

The genus of \(B\), and also of \(C\), is given by
\[
        2g-2=-2n+M(n-1)+\sum_i(n-d_i).
\]
Assume all \(d_i<n\). There is no genus-zero case. Genus one occurs only for \((n,M;\text{pole orders})=(2,2;1+1),(2,3;3),(3,2;2),(4,2;2)\). Indeed for \(n\ge5\) already \(M=2\) gives \(2g-2\ge n-\gcd(n,2)-2\ge2\), and \(M\ge3\) gives the bound \(n-3\). For \(n=3,4\), \(M\ge3\) gives \(2g-2>0\) using a nonzero pole contribution, and the partitions of two give the listed cases. For \(n=2\) all pole orders are odd, so only the indicated partitions of two and three can give genus one.

Write \(v=t^\ell\). For two simple poles put \(\mu=az+b+c/z\) with \(ac\ne0\). Multiplying \(x\) by \(z\) and normalizing the resulting cubic gives \((a_2,a_4,a_6)=(bv-1,acv^2,0)\), so \(c_4\) is a unit at \(v=0\) and the discriminant vanishes there. Thus \(j\) is nonconstant. For a single cubic pole put \(\mu=az^3+bz+c\); the normalized cubic has short Weierstrass coefficients \(abv^2\) and \(a^2v^2(cv-1)\). Again \(j\) is nonconstant if \(b\ne0\), by their squared-to-cubed ratio. A nonconstant-\(j\) elliptic curve cannot be a quotient of the constant Albanese: the latter is isogenous to a product of two constant elliptic curves, and a nonzero map from either would force the target \(j\) constant by a modular polynomial.

The remaining shapes are \(\mu=az^m+c\) with \((n,m)=(2,3),(3,2),(4,2)\). Put \(b_0=1-cv\). The substitution \(x=b_0^{1/n}x_0,\ z=(b_0/(av))^{1/m}z_0\) gives the fixed genus-one equation \(x_0^n=z_0^m-1\). The descent character on its differential is, up to inversion, the root character of
\[
            [b_0(av)^2]^{1/6},\qquad
            [b_0/(av)^3]^{1/6},\qquad
            [b_0/(av)^2]^{1/4}
\]
respectively. This follows by scaling \(dz_0/x_0\) in the first case and \(dx_0/z_0\) in the other two. The character is nontrivial if \(c\ne0\) (use a simple zero of \(b_0\)), or if \(c=0,\ m\nmid\ell\). Such a Jacobian twist has no nonzero homomorphism from a constant abelian variety: after splitting it, homomorphisms between constant abelian varieties descend to \(k\) by rigidity, and the nontrivial linear cocycle on an elliptic curve cannot fix a surjective image. A putative surface map supplies a \(k(t)\)-point of the genus-one target (evaluate the extended morphism at a constant point of \(Y_0\)), so a nonconstant surface map would indeed induce such a homomorphism. These nonconstant-\(j\) and nontrivial-twist cases therefore descend as above.

In the last case \(c=0,\ m\mid\ell\), let \(Z=t^{\ell/m}z\). The equation \(x^n=aZ^m-1\) is fixed over \(k\), and \(x,Z\) are independent of \(t\): a rational curve over \(k(Y_0)\) cannot map nonconstantly into a genus-one curve. The full deck generator acting with \(t\) fixed acts trivially on every morphism from \(Y_0\) into an elliptic curve. Its induced linear action on the Albanese is trivial by invariance of the regular one-forms, and the translation is zero because it fixes the point over a general simple zero of \(r\) (take a model unchanged on the corresponding smooth open). Applied instead with original \(s\) fixed, that same generator multiplies \(x\) by \(\zeta^{-\ell}\) and \(Z\) by \(\zeta^{-n\ell/m}\). Since \(x,Z\) are independent of \(t\), both actions must agree. Their nontrivial multipliers force \(x=Z=0\), contradictory. This completes the low-genus descent.

## Sharpness

For a single pole, \(\mu(Z)=Z^n+Z\), \(g=r/s^\ell\), and \(X=r s^{-(n-1)\ell/n}\) give an identity whenever \(n\mid\ell\). For multiple poles, \(\mu(Z)=Z^n+1/Z\), \(g=s^\ell/r\), and \(X=s^{(n+1)\ell/n}/r\) give one. These examples have degrees \(n\) and \(n+1\), respectively.
