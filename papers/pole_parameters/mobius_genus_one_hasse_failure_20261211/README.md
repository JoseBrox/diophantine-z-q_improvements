# An exact Hasse failure for the square-coordinate Möbius BB tether

Set \(e=112/841=7(4/29)^2\), which satisfies every BB preparation: \(0<e<1\), square reduced denominator, \(v_2(e)=4\), real squarefree class 7. Its only negative-depth prime is 29, where \(e\) is a square in \(\mathbb Q_{29}\) (6²≡7 mod29), so it satisfies the extra negative-depth squareclass condition used by the safe normalizer. Nevertheless the natural one-parameter tether
\[
  (2-e)(s^2-t^2)+e^2s^2t^2=1                                    \tag{1}
\]
is everywhere locally soluble and has no rational point. This does not show the actual detector takes this value of \(e\).

Write \(a=2-e\), \(r=e/a=56/785\). The smooth projective curve of (1) is the quartic double cover of the \(s\)-line with radicand \((a s^2-1)(a-e^2s^2)\). The relation \(t^2=(a s^2-1)/(a-e^2s^2)\) has no rational indeterminacy at a solution, since simultaneous zeros would require \(a^2=e^2\). Its exact elliptic isogeny target is
\[
 E_r: Y^2=x(x+1)(x+r^2),\qquad [x]=[-a].
\]
Indeed \(X=a s^2,\ x=-r^2X,\ Y=\pm r^2 a st(1-r^2X)\). Conversely recover \(s,t\) from a non-branch point with the indicated squareclass. Points with \(s=0\) would require \(-1/a\) square, impossible over \(\mathbb R\). Points with \(t=0\) would require \(a=1570/841\) square, impossible over \(\mathbb Q\). Points over a pole of \(t\) above finite \(s\) require \(s^2=a/e^2\), hence \(a\) square. The points over \(s=\infty\) likewise require \(-a\) square. Hence no exceptional rational point is omitted by the class criterion.

At the real place use \(s=1,\ t^2=(e+2)^{-1}\). At 2 take \(s=1/4\); \(t^2=(a/16-1)/(a-e^2/16)\) has valuation -4 and normalized unit 1 mod8. At 3, \(e\equiv1\bmod3\), so use \(s=t=e^{-1/2}\). At 5 and 157, \(e\equiv2\), choose \(s=1\) and \(t^2=(e+2)^{-1}\) unit square; at 7 the same works since \(1/2\equiv4\bmod7\). At 29 take \(s=0\), as \(-1/a\) has depth 2 and its normalized unit is a square (112 is a square mod29). All other primes give good reduction of the quartic: its roots are simple when \(2,e,1-e,2-e\) are units, and these bad supports are already listed. Hasse on the smooth genus-one reduction gives a smooth local point; one may move off the finite forbidden points in the p-adic smooth neighbourhood.

Over \(\mathbb Q\), \(E_r\) is the integral curve
\[
 \mathcal E:\quad y^2=x(x+56^2)(x+785^2).
\]
Its odd bad primes are \(3,5,7,29,157\), since \(785^2-56^2=3^6\cdot29^2\) and \(785=5\cdot157\). They are all multiplicative (minimal \(c_4\) unit at each); split at every one besides 3. At 2 use \(x=4X,y=8Y+4X\); the new equation has \(a_1=1,a_2=(56^2+785^2-1)/4,a_4=56^2\,785^2/16\), integral and both latter coefficients even. Its minimal reduction is split nodal with discriminant valuation 4. Thus conductor \(N=956130\), global sign \(+1\) (split at \(2,5,7,29,157\), nonsplit at 3 and archimedean sign -1). Modularity plus the central functional equation gives
\[
 L(\mathcal E,1)=2\sum_{n\ge1}\frac{a_n}{n}\exp(-2\pi n/\sqrt N).
\]
Below is an exact BigInt interval for the first 1800 terms. The root-distance interval for \(x_0=\exp(-2\pi/\sqrt N)\) follows from the indicated rational intervals for \(\sqrt N,\pi\) and alternating Taylor bounds through orders 6,7. Since \(|a_n|\le d(n)\sqrt n\le2n\), the absolute tail is at most \(4x_0^{1801}/(1-x_0)\).

The verified output with scale \(10^{20}\) is truncated lower \(131439851107142114930\), upper \(131439852569871849992\), tail \(588259085698043437\), so \(L(\mathcal E,1)>1.3085\). Modularity and [Kolyvagin’s theorem](https://www.mathnet.ru/eng/im1191) now give rank zero. The good reductions at \(11\) and \(47\) have orders \(16\) and \(40\), bounding the rational torsion by eight. There are already eight points: the full two-torsion and its four distinct halves of \((0,0)\), with \(x=\pm r\). Thus the rational torsion is \(\mathbb Z/4\times\mathbb Z/2\). Torsion x-classes are \(1,-1,\pm r\) (ignore 0 and O); none equals \([-a]\), since \(a\) and \(e\) are nonsquare and \(a>0\). Therefore (1) has no rational point.

The [exact integer checker](check.mjs) performs this calculation. Run it with Node.js. The bracket for (pi) follows from Machin’s identity and consecutive alternating partial sums through terms 12 and 13 for each arctangent.

This counterexample satisfies the numerical preparation and the favorable foreign-prime squareclass condition. It is not asserted to lie in the image of a fixed contact detector or to disprove other one-parameter terminals.
