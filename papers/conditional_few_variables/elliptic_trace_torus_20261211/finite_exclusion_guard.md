# Finite exclusion guards without another root variable

Let \(P(T)\) be monic of positive degree \(n\), with coefficients polynomial in the existing coordinates. Let \(G\) be a polynomial in those coordinates, not involving \(T\). The condition
\[
 G\ne0 \quad\text{and}\quad P\text{ has a rational root}
\]
is equivalent to a single polynomial equation in one rational root variable \(S\), of unrestricted degree. For \(a=0,1\), set
\[
 Q_a(S)=(GS)^nP\bigl(a+1/(GS)\bigr)
\]
by polynomial expansion, and impose \(Q_0(S)Q_1(S)=0\). At \(GS=0\) both polynomials equal one by monicity. When \(GS\ne0\), a zero yields a rational root of \(P\). Conversely, any rational root differs from at least one of \(0,1\), and gives a rational \(S\) in the corresponding branch. This does not require the original formula to contain an inverse register.

If the monic coefficients are rational functions with common polynomial denominator \(D\), first replace \(P(T)\) by the monic polynomial \(D^nP(T/D)\), whose lower coefficients are polynomial. Use \(DG\) in place of \(G\) in the reciprocal construction. The transformed polynomial is equivalent to the original over \(D\ne0\), while at \(D=0\) the reciprocal equation still has no root. Further pivot inequations may be included in the product gate.

For instance, take \(G(X)=\prod_{a\in L}(X-a)\) for a finite set \(L\) of false rational inputs, disjoint from the true inputs. This excludes the entire finite list without increasing the number of rational coordinates. The argument does not assert that a given construction has only finitely many false inputs, and it does not preserve a fixed degree bound such as quartic degree.
