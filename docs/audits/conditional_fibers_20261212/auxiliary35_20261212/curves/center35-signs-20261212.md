# A single positive sign for the 39-prime exclusion

Use the assignments and notation in the [ruling calculation](rulings.md).

The lexicographically first valid sign vector has every entry
negative except for the entry at \(q=3571\), in position 26.
A positive entry among the first 26 is necessary. For index 1,
positive sign of F, \(\tau=O\) and \(n=1\), the value
\(t(R_{\rm ell})=\operatorname{Nm}(b)=8\) is nonsquare at every
prime in the list. At the smaller index of an assigned pair the
target \(-(1+r_j)/(q(1-r_j))\) reduces to \(-1/2\), square
since \(q\equiv3\bmod8\). Thus this state survives the 26
necessary sign conditions if those entries are all negative,
regardless of the remaining entries.

The companion checker proves the single change at 3571 suffices.
For \(\tau=O\), it calculates the character of
\(\operatorname{Nm}(f_c)\) by
\[
           (x([n]R_{\rm ell})/\theta)^{(q^2-1)/4}
                \quad\text{in }\mathbf F_{q^2}.
\]
It multiplies by the character of the norm of the leading slope
of \([n]R_{\rm ell}\). At a reduction to \(T_\pm\) this slope
has leading direction \(d\,z([e_q]R_{\rm ell})\), up to a
rational factor, using \(z=-x/y\) and the formal logarithm as
above. The derivative of S at this translate in z is \(\pm2d\).
The reciprocal chord slope from \([e_q-1]R_{\rm ell}\) to
\(R_{\rm ell}\) has precisely the leading term of
\(z([e_q]R_{\rm ell})\), by the addition law. Arithmetic modulo
\(q^3\) suffices for all the listed cases. For the other torsion
choice the character is multiplied by \((7/q)\), by the two
norm formulas and \(S(C+T_0)=-S(C)\). Each symbol table on odd
residues repeats with period \(e_q\). The check intersects the
resulting sets of residues separately for each index, sign and
torsion choice. No states remain after the first 35 primes.
