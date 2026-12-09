# Ten quadratic helpers are necessary to reproduce the sextic polynomial itself

Let \(F_B\) be either of the supplied 35- and 37-coordinate sextics, with any specialization of its anchor. Suppose \(F_B(x)=H(x,q_1(x),\ldots,q_k(x))\) as a polynomial identity, where \(H\) has total degree at most four and all \(q_i\) have degree at most two. Then \(k\ge10\). This imposes total widths of at least 45 and 47 for this type of quartic representation, including over \(\mathbf C\). The [twelve-helper bound](twelve_helpers.md) applies to the stronger requirement that every individual residual be reproduced by a quadratic; the present argument permits arbitrary quartic expressions for the total polynomial.

Write \(Q_i=(q_i)_2\) for the homogeneous quadratic parts. In the degree-six contribution from any at-most-four-factor monomial of \(H\), at least two of the factors must contribute a quadratic part. Hence \(F_6\in(Q_1,\ldots,Q_k)^2\). Every first partial derivative of \(F_6\) therefore vanishes on the common quadratic zero set. We exhibit a ten-dimensional affine linear space on which \(F_6\) defines a smooth projective hypersurface in \(\mathbf P^9\). Fewer than ten homogeneous quadrics have a common projective zero there by the projective dimension theorem; at such a point the restricted hypersurface would be singular, by the chain rule and Euler's homogeneous identity.

Use the source's ten-plane with scalar parameters \(M,z,X,t_0,r,U\) and field pairs \(Y,P\). In its field-coordinate notation put \(S=P, T=Y-P,A=0,s=t=0,h=Y,G=0\). Put \(D_s=t_0,H=r\). Instead of identifying the first pole coordinate with the source scalar \(u\), set
\[
 u=\varepsilon^2 U,\qquad p_{\mathrm{pole}}=U/\varepsilon,
\]
for \(\varepsilon\ne0\). Other unused coordinates vanish as in the source. These are ten-dimensional linear spaces. The only leading cubic containing \(p_{\mathrm{pole}}\) is \(-7u p_{\mathrm{pole}}^2\), whose restriction is always \(-7U^3\). All other restricted leading cubics are polynomials in \(\varepsilon\), so their squares extend across \(\varepsilon=0\).

At \(\varepsilon=0\) the nonzero restricted leading cubics are
\[
 -(M-z)^3,\quad -(M+z)^3,\quad cX^3,\quad t_0^3,\quad r^3,\quad -7U^3,
 \qquad \operatorname{coord}(Y^3),\quad -98\operatorname{coord}(P^3),
\]
where \(c=-8,-1728\) for the two widths, respectively. Each \(\operatorname{coord}\) contributes two scalar cubic forms. The separate standard-library certificate `check_ambient.py` checks this exact list coefficient by coefficient against the sixteen other leading cubic entries and the exceptional pole entry in both authenticated sources.

Writing \(a_+,a_-\) for the two split coordinates of either field parameter, the sum of squares of the two rational coordinates of its cube is
\[
 ((a_+^3+a_-^3)/2)^2+((a_+^3-a_-^3)/(2\sqrt2))^2
 = (3a_+^6+2a_+^3a_-^3+3a_-^6)/8.
\]
The quadratic \(3T^2+2T+3\) has two distinct nonzero roots, so the binary sextic has six distinct projective zeros. Its two derivatives vanish simultaneously only at the affine origin. The limiting form is a sum on disjoint blocks of two such smooth binary forms and six nonzero pure sixth powers, using \(M-z,M+z\) as two linear coordinates. Its projective hypersurface is smooth. For an explicit smooth slice choose \(\varepsilon=5\). All restricted cubics are integral at 5 after the sole pole-coordinate cancellation, and they reduce to exactly the indicated limiting forms. Over \(\overline{\mathbf F}_5\) the two split coordinates remain invertible linear coordinates. The discriminant of \(3T^2+2T+3\) is \(-32\), nonzero modulo five, neither zero nor infinity is a root, and the cubic power map is unramified at its nonzero inverse images because the characteristic differs from three. The two constant multipliers of the field blocks and all six pure-power coefficients are nonzero modulo five. Since five does not divide six, the disjoint-block derivative argument proves the specialized projective hypersurface smooth. A geometric singular point in characteristic zero would be defined over a number field and, by properness of projective space, would specialize over a prime above five to a point of the projective singular locus. This contradiction proves smoothness of the explicit characteristic-zero slice. This proves the claimed helper lower bound. It concerns a literal polynomial identity with a simultaneous quadratic graph, not arbitrary quartics with the same rational projection.


In particular, the singular locus of the homogeneous leading sextic has codimension exactly ten. The smooth ten-plane gives the lower bound. The common zero set of the residual cubics is contained in the singular locus of their sum of squares and has [codimension ten](README.md), giving the upper bound. The [exact substitution checker](check_ambient.py) verifies the specialized cubic forms for both systems.
