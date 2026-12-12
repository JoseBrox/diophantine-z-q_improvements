# Both one-parameter pole tests can fail globally

Take
\[
 e=\frac{624}{14641}=39\left(\frac4{121}\right)^2.
\]
It lies in \((0,1)\), has square denominator, \(v_2(e)=4\), and its positive squarefree part is \(39\equiv7\bmod8\). Both [one-parameter quartics](README.md) consequently have points over every completion. **Neither has a rational point**, even on its two-point chart at infinity.

By the descent criterion, one needs the squareclass \(d=39\) in the \(x\)-image on one of the curves \(E_N:y^2=x^3-N^2x\), where the positive squarefree parameters are
\[
 N_-=39\cdot107\cdot131=546663,\qquad
 N_+=39\cdot5\cdot43\cdot71=595335.
\]
Indeed \(1-e=14017/14641\), \(1+e=15265/14641\), and these parameters represent \(e(1-e)\) and \(e(1+e)\). The calculation below excludes the required class on both curves without a rank computation or a conjecture on the Tate–Shafarevich group.

## Necessary conditions at the odd primes of \(N\)

A point with \(x\)-class \(d\) has finite \(x>N\), since \(d\) is positive and is neither \(1\) nor the class of \(N\), and the boundary classes from \(O,(0,0),(\pm N,0)\) are \(1,-1,\pm N\). Let \(b\) denote the positive squarefree part of \(x-N\); then \(x+N\) has squareclass \(db\). At any prime outside \(2N\) the valuation of \(x-N\) is even: at a negative depth all three factors have the same even valuation, and at nonnegative depth at most one factor of \(x(x-N)(x+N)\) can have positive valuation. Therefore \(b\) is a positive divisor of \(2N\).

For an odd prime \(p\mid N\) put \(n=N/p\). Every expression in the following table is a \(p\)-adic unit; each indicated residue must be a square modulo \(p\).
\[
\begin{array}{c|c|c}
 p\mid d & p\mid b & \text{necessary square residues}\\ \hline
 \text{yes}&\text{yes}& -n/(d/p),\quad -2n/(b/p)\\
 \text{yes}&\text{no} & n/(d/p),\quad 2n/((d/p)b)\\
 \text{no}&\text{yes}& -n/(b/p),\quad n/(d(b/p))\\
 \text{no}&\text{no} & d,\quad b
\end{array}
\]

To prove the first two rows, \(p\mid d\) forces \(v_p(x)=1\): a pole has even valuation, and positive valuation greater than one would give \(v_p(x-N)=v_p(x+N)=1\), making their product with \(x\) of odd valuation. Thus \(x/p\equiv\pm n\bmod p\) since otherwise all three factors have depth one. If \(p\mid b\) it is the minus choice, and \((x-N)/p\equiv-2n\); otherwise it is the plus choice and \((x+N)/p\equiv2n\). Comparing with the specified squareclasses gives the rows. For the third row, \(v_p(x)\) is even and a positive odd valuation of \(x-N\) is possible only if \(v_p(x)\ge2\). The residues of \((x\pm N)/p\) are then \(\pm n\). Finally, in the last row positive \(v_p(x)\) would be even and at least two, contradicting \(p\nmid b\). For \(v_p(x)\le0\) the quotients \((x\pm N)/x\) are squares in \(\mathbf Q_p\). The curve equation then forces \(x\), and hence \(x-N\), to be a local square. This gives both required symbols.

## Exact elimination

For \(N_-\) there are 32 positive divisors of \(2N_-\). Retaining only candidates passing the rows at \(3\) and \(13\) leaves
\[
 b\in\{2,26,28034,364442\}.
\]
Each of these fails at \(107\). For \(N_+\) there are 64 candidates. Retaining those passing \(3,5,13\) leaves
\[
 b\in\{26,65,86,215,71,710,39689,396890\}.
\]
Each fails at \(43\). The integer arithmetic is reproduced by [check.mjs](check.mjs). No global point can give the required class on either curve, proving the assertion.

This counterexample refutes a global converse for the two-choice menu on the whole prepared scalar domain. It does not show that the six-affine construction supplies this particular scalar for any integer input, nor that every possible one-parameter pole test must fail.
