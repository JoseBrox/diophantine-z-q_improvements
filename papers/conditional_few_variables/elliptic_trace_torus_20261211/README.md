# An elliptic trace excludes rational composite torus identities

Let \(k\) be algebraically closed of characteristic zero, \(A=E_1\times E_2\) a product of elliptic curves, and \(r=\alpha x_1+\beta x_2+c\) with \(\alpha\beta\ne0\). Assume that the two maps \(x_1\) and \(-(\beta x_2+c)/\alpha\) have disjoint finite branch triples. Let \(A'\to A\) be any finite isogeny, write \(K=k(A')\), and use the same \(r\) for the pullback. Let \(s\) be transcendental over \(K\).

**Theorem.** For integers \(n\ge2\) and \(\ell\ne0\) with \(n\nmid\ell\), and every \(\mu\in k(Z)\) of degree \(M\ge2\), there are no \(X,g\in K(s)\), with \(g\) nonconstant in \(s\), satisfying
\[
             X(s)^n+r=s^\ell\mu(g(s)).
\]
The bound on \(\deg\mu\) is sharp: for degree one, solve for \(g\) by the inverse Möbius map, for instance with \(X=0\). This is an unconditional function-field obstruction. In particular it applies when a projected rational contact curve has parameter \(g\) and the torus parameter \(s\) is a rational coordinate, without any restriction on the pole profile of its projection \(\mu\). It does not exclude multisections on which the torus parameter has higher degree.

## Cyclic cover and base change

Replace \(s\) by \(1/s\) if necessary, so that \(\ell>0\). For any integer \(N\ge2\), let \(Y_N\) be a smooth projective model of \(w^N=r\) over \(A'\). The [cyclic-cover calculation](../odd_divisors_elliptic_trace_20261211/README.md#reduction-to-a-cyclic-cover) gives the following properties:
1. \(r\) has valuation one on the irreducible zero curve, so \(w^N-r\) is Eisenstein there.
2. Every regular one-form on \(Y_N\) comes from \(A'\) and is invariant under the deck group.

The calculation there is written for even \(N\). For general \(N\), on the blown-up surface the nontrivial weight-\(j\) eigensheaf is still \(\mathcal O(-m_j(V'+H'+Q))\), now with \(m_j=\lceil 2j/N\rceil\in\{1,2\}\) for \(0<j<N\). The identical vanishing proof uses only these two values. These properties persist after extension of the algebraically closed constant field.

Take \(N=n\ell\). Over \(\overline{k(t)}\), where \(t\) is a new indeterminate, substitute \(s=w^n t\) and set
\[
                 x=X(w^nt)/w^\ell,\qquad z=g(w^nt).
\]
Since \(w^{n\ell}=r\), these functions on \(Y_N\) satisfy
\[
                    x^n=t^\ell\mu(z)-1.
\]
Let \(B\) be the smooth projective curve with coordinates \(x,z\) given by this equation. The right-hand side has \(M\) distinct simple zeros, because \(t^{-\ell}\) is transcendental over \(k\) and therefore is not a branch value of \(\mu\). In particular the cyclic curve is connected, and \(B\to\mathbb P^1_z\) has degree \(n\). The deck transformation \(w\mapsto\zeta_n w\) on \(Y_N\) fixes \(s\) and \(z\), and sends \(x\) to \(\zeta_n^{-\ell}x\). It acts equivariantly with the corresponding generator of a nontrivial cyclic subgroup \(G\) on \(B\).

The map \(Y_N\dashrightarrow B\) cannot be constant. Otherwise \(x,z\in\overline{k(t)}\), and invariance against a nontrivial root-of-unity multiplier forces \(x=0\), hence \(X=0\) in the original identity. That would give \(\mu(g)=r/s^\ell\). Over \(\overline K\), surjectivity of \(g:\mathbb P^1\to\mathbb P^1\) forces \(\mu\) to have exactly one zero and one pole: the pulled back zero and pole supports are each singletons. Hence \(\mu=c_0 L^M\) with \(c_0\in k^\times\) and a Möbius function \(L\) over \(k\). The Gauss extension to \(K(s)\) of the valuation at the simple zero of \(r\) has \(v(s)=0\), so \(M v(L(g))=1\), impossible.

If \(B\) has positive genus, the rational map extends to a morphism: on a resolution, the exceptional rational curves are mapped to points. Pullback on regular one-forms is injective by separability. Invariant regular one-forms are precisely the pullbacks of regular one-forms on \(B/G\): descent is separable, and local ramification parameters show that an invariant regular form descends regularly. The quotient map is ramified over each simple zero of \(t^\ell\mu(z)-1\), where \(G\) fixes the unique point. By Riemann–Hurwitz, \(g(B/G)<g(B)\) if \(g(B)\ge1\). (If \(g(B/G)=0\), this is immediate; otherwise use the positive ramification term.) Thus \(B\) has a non-invariant regular form. Its nonzero pullback contradicts the deck invariance of all regular one-forms on \(Y_N\).

## The one genus-zero case

If \(m_j\) are the pole multiplicities of \(\mu\), Riemann–Hurwitz gives
\[
  2g(B)-2=-2n+M(n-1)+\sum_j\bigl(n-\gcd(n,m_j)\bigr).
\]
For \(n\ge3,\ M\ge3\), the first two terms are already nonnegative. For \(M=2,\ n\ge3\), the pole profile is either \((1,1)\) or \((2)\); its contribution is at least two, again giving positive genus. For \(n=2,\ M\ge3\) the formula is \(-4+M+\#\{j:m_j\text{ odd}\}\), nonnegative since the last count has the parity of \(M\). For \(n=2,\ M=2\), only the pole profile \((2)\) gives genus zero.

In this last case \(\ell\) is odd. At \(s=0\), the valuation of \(s^\ell\mu(g)\) is positive if \(g(0)\) is not a pole of \(\mu\). Otherwise it is \(\ell-2e\) for the positive ramification index \(e\), so it is odd and nonzero. A negative odd valuation contradicts the even pole valuation of \(X^2+r\) at \(s=0\). A positive valuation forces \(X\) to be regular there and \(X(0)^2=-r\) in \(K\), again impossible at the simple zero of \(r\). This completes the proof.

## Sharpness of the exponent condition

When \(n\mid\ell\) there are genuine identities with \(M>1\), for example \(\mu(Z)=Z^n+1/Z\), \(g=s^\ell/r\) and \(X=s^{(n+1)\ell/n}/r\).

For the cyclic eigensheaf calculation and its general background see the [odd-zero proof and references](../odd_divisors_elliptic_trace_20261211/README.md#reduction-to-a-cyclic-cover), and H. Esnault and E. Viehweg, [*Lectures on Vanishing Theorems*](https://link.springer.com/book/10.1007/978-3-0348-8600-0), §§3 and 5.
