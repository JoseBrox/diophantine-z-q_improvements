# A seven-witness quadratic pole block for a factored scale

Let \(a,b,T\) be supplied rational values, with \(b\ne0\), and set \(R=ab\). Suppose \(a,b,T\) are affine expressions in the available coordinates. The usual projective square-denominator test can use the scale \(R\) without storing the product \(ab\) as another coordinate.

The usual block has seven witnesses \(P,Q,p,q,L,U,V\):
\[
 p^2=RP,\quad q^2=RQ,\quad L=1-PQ,\quad
 UV=T^2-R,\quad (L+P-Q)U=(L-P+Q)V.
\]
If one inserts \(R=ab\) directly, the first two equations are cubic. Instead use the seven witnesses \(P',Q',p,q,K,U,V\), with five quadratic equations
\[
\begin{aligned}
 p^2&=aP',& q^2&=aQ',& UV&=T^2-ab,\\
 (b+P')U&=(b+Q')K,&
 (b-P')V&=(b-Q')K .
\end{aligned}
\]
This needs no stored product and uses the same witness count and equation count.

**Exact equivalence.** Set \(P=P'/b,\ Q=Q'/b\). The first three equations of the new block give the corresponding usual equations. Eliminating \(K\) from the last two gives
\[
 (b+P')(b-Q')U=(b-P')(b+Q')V .
\]
After dividing by \(b^2\), the two factors are \((1+P)(1-Q)=L+P-Q\) and \((1-P)(1+Q)=L-P+Q\), with \(L=1-PQ\). Conversely, given any solution of the usual block, set \(P'=bP,\ Q'=bQ\). At least one of \(b+Q'\) and \(b-Q'\) is nonzero. Determine \(K\) from the corresponding equation; the displayed cross relation supplies the other equation, including the case where its coefficient of \(K\) is zero. No restriction on \(T\), or on the squareclass or nonvanishing of \(R\), is needed for this equivalence. The hypothesis \(b\ne0\) is essential for the coordinate change and must be enforced by the source or a separate guard.

**Odd-depth soundness.** If the block has a rational solution and \(v_\ell(R)\) is odd at a prime \(\ell\), every nonzero \(P,Q\) has odd valuation, so \(1\pm P\) and \(1\pm Q\) are nonzero and the product
\[
 (L+P-Q)(L-P+Q)=(1-P^2)(1-Q^2)
\]
has even valuation. The cross relation and \(UV=T^2-R\) force this product times \(T^2-R\) to be a square. Thus \(v_\ell(T)<v_\ell(R)/2\); otherwise \(T^2-R\) would have odd valuation. In particular \(T=0\) is excluded at such places, and \(R/T^2\) cannot have a negative odd valuation. The argument applies at both signs of \(v_\ell(R)\).

For completeness on prepared \(R/T^2\) with \(T\ne0\), the usual [Bhargava–Burungale criterion, §2](https://arxiv.org/html/2611.16130v2#S2) provides the old witnesses under its hypotheses, hence the new ones. To see the projective form directly, put \(e=R/T^2\) and \(P=s^2/e,\ Q=t^2/e\) in the usual affine criterion: its square equation says \((1-e)(1-P^2)(1-Q^2)\) is square. The projective relation is the same square test after multiplying by \(T^2\); when both linear factors are nonzero, solve it together with \(UV=T^2-R\) using that square. On BB-prepared scores with nontrivial positive squareclass the linear factors do not vanish, because \(p^2=RP\), \(q^2=RQ\) prohibit either of \(P,Q\) being \(\pm1\). This note gives a quadratic compiler for changing the physical scale, not a result about preparing it or a new variable count for an integer definition.
