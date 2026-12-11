# An addition-and-divisibility guard cannot bound the quotient polynomially

Suppose a comparison has already forced \(h\mid u\) for two integer indices and needs an upper bound for \(k=u/h\). The following unconditional obstruction applies to any guard built existentially from integer addition, order and divisibility alone.

**Theorem.** For no fixed \(C>0\) and integer \(d\ge0\) is there an existential addition-and-divisibility formula \(\Phi(h,u)\) with both properties:
1. For every integer \(x\ge1\), \(\Phi(h,xh)\) holds for arbitrarily large positive integers \(h\).
2. On admitted pairs with \(h>0,\ h\mid u\), one has \(|u/h|\le C h^d\).

The guard may use arbitrary auxiliary integer variables and fixed numerical parameters. In particular it need not hold on every anchor for any input. The obstruction is to this restricted language, not to an arithmetic guard on elliptic points.

**Proof.** Choose \(r>d\) and distinct positive integers \(a_1,\ldots,a_r\). The numbers \(a_i h+1\) have pairwise greatest common divisors bounded by \(|a_i-a_j|\): eliminate \(h\) by the corresponding fixed linear combination. Their least common multiple is therefore at least
\[
  \frac{\prod_i(a_i h+1)}{\prod_{i<j}|a_i-a_j|}
                      \ \gg h^r .
\]
For \(h\) above a fixed bound and \(h>x\), this exceeds \(C h^d+x\).

We give an existential formula defining \(z=x^2\) for every \(x\ge1\). Require \(z\ge0\), find positive integers \(h,w\) and an integer \(u\), and impose
\[
\begin{gathered}
  h>x,\quad h>z,\quad h\text{ above the fixed bound},\quad
  \Phi(h,u),\quad h\mid u,\\
  0<w\le h,\quad x\mid w,\quad (x+1)\mid w,\\
  (a_i h+1)\mid(a_i u+x)\quad (1\le i\le r),
  \qquad (h+x)\mid(u+z).
\end{gathered}
\]
All displayed expressions in the formula are linear in the variables. If they hold, write \(u=kh\) in the proof. The first group of fixed-index congruences gives \(k\equiv x\pmod{a_i h+1}\) for every \(i\). By the height cap and the least-common-multiple inequality, \(k=x\). The witness \(w\) gives \(h\ge x(x+1)>x^2\) since \(x\) and \(x+1\) are coprime. The last congruence now says \(z\equiv x^2\pmod{h+x}\); both numbers are nonnegative and below \(h\), so they coincide.

Conversely, if \(z=x^2\), use property 1 to choose \(h\) arbitrarily large with \(\Phi(h,xh)\). Set \(u=xh,\ w=x(x+1)\). Every condition holds. Thus squaring is existentially definable in addition and divisibility. By \(2xy=(x+y)^2-x^2-y^2\), multiplication on positive integers is then existentially definable in the same language. This would give an algorithm for Hilbert's tenth problem over the natural numbers via the decidability of existential addition and divisibility, contradicting Matiyasevich's theorem.

For the language conventions, order can be represented by addition and a positive slack variable. Integer signs can be split into finitely many cases and negated divisibility into a nonzero Euclidean remainder, reducing to the natural-number addition-and-divisibility theorem. The needed decidability is [Lipshitz, *The Diophantine problem for addition and divisibility*](https://doi.org/10.1090/S0002-9947-1978-0469886-1). The argument leaves open bounds using extra field-valued data, canonical heights, or formulas outside that decidable fragment.
