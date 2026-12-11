# The four-branch pole condition: exact descent and a sharp ramification bound

For \(e\ne0,1\), let \(C_e\) be the smooth projective curve with affine equation
\[
  Y^2=(1+es^2)\big[(1+e)(1+es^2)+4es\big].
\]
This is the four-branch specialization of the [two-parameter pole equation](../shared_elliptic_minimum_branch_20261211/README.md). Over \(\mathbb Q\) it tests one specific rational \(2\)-isogeny class, not merely the corresponding Selmer class. Over the frozen split-eight contact chart, the minimum genus of any degree-\(d\) curve supplying a section is exactly \(d+1\) for even \(d\), and no cover of odd degree supplies one. Here freezing means fixing the point data and \(U\) while leaving the contact coordinate free. There is no assertion about prime-dependent point choices in an actual integer realization.

## 1. The rational class

Put \(a=Y/(1+es^2)\), \(q=(es^2-1)/(1+es^2)\), and \(w=2e q\). Then
\[
 w^2=-e a^4+2e(1+e)a^2-e(1-e)^2,\qquad
 s=\frac{a^2-1-e}{2e(1-q)}.
\]
These identities give inverse maps on dense open subsets. The smooth projective curves are therefore isomorphic. The displayed quartic is the standard isogeny homogeneous space testing the class \([-e]\) under the squareclass map \(\alpha'\) on
\[
 E'_e:\quad Z^2=X[X^2+2e(1+e)X+e^2(1-e)^2];
 \qquad X=-e a^2,\quad Z=eaw.
\]
In particular, for positive nonsquare \(e<1\), a rational point on \(C_e\) is equivalent to \([-e]\in\alpha'(E'_e(\mathbb Q))\). Neither \(a=0\) nor the infinity chart can be a rational exception to this test, since each would require \(-e\) square. Everywhere-local solubility puts \([-e]\) only in the isogeny Selmer group.

The quadratic factor of the equation of \(E'_e\) has discriminant \(16e^3\), so there is exactly one nonidentity rational \(2\)-torsion point, \((0,0)\), and its class is trivial. Doubling a point to \((0,0)\) forces \(X^2=e^2(1-e)^2\); the choice \(X=e(1-e)\) would require \(Z^2=4e^3(1-e)^2\), and \(X=-e(1-e)\) gives \(Z^2=4e^4(1-e)^2\). The latter class is nontrivial, and the squareclass map kills doubles, so there is no rational point of order eight. Odd-order torsion maps trivially. The torsion image is thus precisely
\[
 \{1,[-e(1-e)]\}.
\]
It supplies \([-e]\) if \(1-e\) is square. Otherwise a point on \(C_e\) requires a nontorsion rational point in exactly the class \([-e]\). This recovers the rank-zero obstruction without computing the torsion size of individual fibers.

There is a useful sufficient test in the nonsquare-complement case. On the isogenous curve \(E_e:y^2=x(x-e)(x-e^2)\), the image under the squareclass map \(\alpha\) contains \([e]\) by \((0,0)\). Suppose the Selmer groups containing \(\operatorname{im}\alpha\) and \(\operatorname{im}\alpha'\) have dimensions one and two, respectively; the latter contains \([-e]\) by local solubility. Suppose also the common algebraic rank is at least one. The two rational image dimensions sum to rank plus two: in the isogeny index formula the kernel of the dual isogeny is already in the image of the \(2\)-torsion of \(E_e\), which is fully rational. Both rational images must then exhaust the stated Selmer groups, and \([-e]\) is realized. These Selmer and rank hypotheses are not proved here for scores from full prime packets.

### Generic index

Over algebraically closed constants of characteristic zero, regard \(e\) as indeterminate. The minimal elliptic surface for \(E'_e\) has \(I_1^*,I_4,I_1\) at \(0,1,\infty\), respectively. Indeed \(\Delta=256e^7(1-e)^4\) and \(c_4=16e^2(1+14e+e^2)\); at infinity scale the coordinates by \(e^{-2},e^{-3}\). The integral local models have discriminant orders \(7,4,1\), hence are minimal. The rational elliptic surface then has rank \(10-2-5-3=0\) by Shioda–Tate. The same torsion image calculation holds over \(k(e)\); the classes of \(e\) and \(1-e\) are distinguished by their odd divisors at \(0\) and \(1\). So \([-e]\) is absent and \(C_e\) has no \(k(e)\)-point. It has a degree-two divisor by projection to \(s\). Its index is therefore two: any odd-degree point together with this divisor would give a rational divisor of degree one, and genus-one Riemann–Roch would yield a rational point.

For the isogeny formulas see [Silverman, *The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6); for the elliptic surface calculation see [Schütt–Shioda, *Elliptic Surfaces*](https://arxiv.org/abs/0907.0298) and the [Legendre surface calculation of Caro–Pasten](https://arxiv.org/abs/2210.14181).

## 2. Sharp genus of covers of the frozen contact chart

Work over an algebraically closed characteristic-zero field \(k\). In the [split-eight chart](../../conditional_few_variables/split_genus_three_contact_20261211/README.md), freeze the nondegenerate point data, \(F\), and \(U\), so that the eight roots \(t_i\) are distinct and the reciprocal coordinates \(z,y\) are finite at them. Write
\[
 L=-(z^2-a_0^2)(y^2-b_0^2),\quad u=F^2 L,\quad
 c_0=(uy^2-1)^2/u,\quad
 Z_0=c_0\,\frac{W_1+W_2}{1+W_1W_2},\quad
 \tau=1+\frac{Z_0}{1+Q_0L^3Z_0^2},\quad e=\frac{\kappa c_0}{\tau^2},
\]
where \(F,Q_0,\kappa\ne0\) are constant in \(t\). This is the [shifted score](../../conditional_few_variables/split_genus_three_contact_20261211/local_guards.md), and includes \(\kappa=1\). Each \(t_i\) is a simple zero of \(L\) by the split identity, so \(c_0\) has a simple pole. For the [paired receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md), each \(W_j\) includes two factors of the form \(1+c_0 F_H+c_0^2F_U^2\), with nonzero constant \(F_U\); both have valuation \(-2\). The remaining two factors \(1+c_0 C_N\) have valuation \(-1\) or zero. Hence \(v(W_j)\le-4\), \(v(1+W_1W_2)=v(W_1)+v(W_2)\), and \(v(Z_0)\ge3\), even if the trace vanishes. Thus \(\tau\) is a unit with residue one and \(e\) has a simple pole at every \(t_i\).

At a discrete valuation of residue characteristic different from two, an odd negative \(n=v(e)\) prevents a point on \(C_e\). The charts \(s=0,\infty\) would require \(1+e\) square. In the other charts put \(w=v(s)\) and \(a_1=v(1+es^2)=\min(0,n+2w)\). There is no tie and \(a_1<w\). The two terms in the second bracket have valuations \(n+a_1\) and \(n+w\), so the total valuation is \(n+2a_1\), odd. Consequently, if a smooth projective cover \(\pi:B\to\mathbb P^1_t\) of degree \(d\) supplies a \(k(B)\)-point, every point above each \(t_i\) has even ramification index. In particular \(d\) is even. Each of the eight fibers contributes at least \(d/2\) to the ramification divisor. Riemann–Hurwitz gives \(2g(B)-2\ge-2d+8d/2=2d\), so \(g(B)\ge d+1\).

This is sharp. The squareclass of \(e\) is the class of the split eight-factor polynomial in \(t\): the other factors are squares and \(\kappa\) is a square in \(k\). Thus the degree-two cover \(B_2\) obtained by adjoining \(\sqrt e\) has exactly eight branch points and genus three. On this cover take \(s=1/\sqrt e\), \(Y=2(1+\sqrt e)\). Over \(k\) this is the unique degree-two cover of minimum genus that supplies a section: genus three leaves no other branch points, and the branch divisor determines the quadratic squareclass on \(\mathbb P^1_t\). Every even degree \(d\) is attained by following \(B_2\) with a connected étale cyclic cover of degree \(d/2\), obtained from a line bundle of exact order \(d/2\) on its Jacobian. Riemann–Hurwitz gives \(g=d+1\) again.

In particular no rational or genus-one cover of the frozen chart supplies a section. Adding independent rational-function parameters cannot help either, since a point over \(k(t)\) with such parameters could be specialized away from its denominators. In the arithmetic completeness argument the numerator and reference points are instead chosen after the prime packet. Their valuations at selected primes need not resemble those of the frozen chart. The genus bound does not decide whether those arithmetic choices realize \([-e]\).
