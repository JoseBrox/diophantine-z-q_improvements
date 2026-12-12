# Six plane lines for a cubic-row source

**12 December 2026.** This is the contact and source part of the [25-coordinate construction](README.md). Its hypotheses on the remaining comparison and terminal rows are stated explicitly below. It uses the two-surface and moving-graph arguments in [the smooth quartic proof](../smooth_trace38_20261212/README.md), including the [single-residue strengthening](../smooth_trace38_20261212/precision_one.md) and [effective procedure](../smooth_trace38_20261212/effective.md). We retain the isogenous carrier \(E_1\) and its difference label and trace \(m,t_*\) in §1 of the smooth proof. The [local proof](local.md) verifies the hypotheses on the remaining rows.

## 1. Contact chart

In the plane \([Z:T:U]\) use the six lines
\[
  H_{ij}=Z-\alpha_i T-\beta_{ij}U,\qquad
  (\alpha_i,\beta_{i1},\beta_{i2})=(0,1,2),(2,3,5),(3,13,19).
\]
Write \(\mathcal D\) for the reduced union, \(P_c=\prod_i H_{i1}\) and \(Q_c=\prod_i H_{i2}\). There are no triple points. Each parallel pair meets on \(U=0\). Outside the contact lines and \(U=0\), exactly 42 lines pass through two of the fifteen crossings, and none through three. The companion calculation checks the incidences by cross products.

Take
\[
 N=T-\lambda Z,\qquad G=U+\gamma N,\qquad
 P_*=[1:\lambda:0],\qquad \gamma\ne0.
\]
We choose \(\lambda,\gamma\) below before the Vojta calls, with \(P_*\) off the contacts and \(G=0\) avoiding all crossings. Set \(U=1\) in the literal rows. The three rational variables of this chart are \(Z,T,a\), with \(b=1+a\), and its two equations are
\[
              GF=N,\qquad a(Q_c-P_c)=P_c .
\]
They have degree at most three provided the supplied \(F\) is at most quadratic in the other variables, since \(Q_c-P_c\) has affine degree at most two. We require
\[
              F=B_0+w+\Lambda t_*X^2,\qquad w=p^k
\]
on the nonzero-input chart, with the same trace and signed-depth interpretation as in the smooth argument. The powers \(w\) are coefficients. There is no \(G=N=0\) point since \(U=1\). Common zeros of \(P_c,Q_c\) are crossings with fixed finite image under \(F=N/G\) and are excluded by \(F\ge B_0+w\) for large \(k\). The gate must exclude \(a b=0\) for nonzero input. Then \(a/b=P_c/Q_c\).

Count a comparison prime with logarithmic weight when the full original divisor \(\mathcal D\) is met to order one and \(G\) is a unit in the primitive frame. At good primes such a point has \(U\) a unit too, since an intersection of a contact with \(U=0\) is a double contact. Exactly one of \(P_c,Q_c\) has valuation one and the other is a unit, so
\[
                  (v(a),v(b))=(1,0)\quad\text{or}\quad (0,1).
\]
We require the comparison \(X\equiv m\bmod\ell\) at such primes with \(v_\ell(X)\ge0\), excluding the simultaneous poles of §4 of the smooth proof. In particular comparisons valid modulo \(\ell^2\) also suffice. Any exceptional zero branches of the reference or secant must either be excluded directly or ruled out at the first such prime. The positive mass below guarantees a first such prime independently of the comparison.

## 2. A degree bound for low-contact rational curves

The danger in the plane model is that projection from \(P_*\) can have very small degree on a curve of arbitrarily high plane degree. We give a finite algebraic test preventing this for curves of interest.

Write \(f=N/G,\ x=Z/G\) and
\[
         x_{ij}(f)=
         \frac{\beta_{ij}+(\alpha_i-\gamma\beta_{ij}) f}
              {1-\lambda\alpha_i}.
\]
Thus \(H_{ij}/G=(1-\lambda\alpha_i)(x-x_{ij}(f))\). In this section abbreviate the six indices by \(i'\), and denote the constant slopes \(dx_{i'}/df\) by \(y_{i'}\).

Use polynomials \(\Phi(f,\mathsf X,\mathsf Y)\) in the 42 monomials \(\mathsf X^i\mathsf Y^j\) with \(i+2j\le11\). At each of the six points \((x_{i'}(f),y_{i'})\) require all Taylor coefficients at powers \((p',q')\) with \(2p'+q'<4\) to vanish. These are 36 linear equations over the field of rational functions in \(f\). Require that at \(f=0\) the matrix have rank 36, that the kernel polynomials have no common nonconstant factor, and that at least one have weighted degree exactly 11. The tests hold at \(\lambda=\gamma=0\) by exact calculation in the companion script. They therefore hold for generic \(\lambda,\gamma\), including \(\gamma\ne0\). For clarity about openness, homogenize to weighted degree 11 with one extra variable of weight one. The degree condition rules out a common factor equal to that variable, and the absence of a common homogeneous factor is open by the projective multiplication maps for the finitely many possible factor degrees. Use a fixed invertible minor near the sample to take a regular kernel basis. The same conditions then hold over \(\overline{\mathbf Q}(f)\) by specialization at \(f=0\). Taking the six minor solutions yields polynomials whose coefficients in \(f\) have degree at most \(36\cdot11=396\).

Let \(C\) be an integral rational plane curve over the algebraic closure, distinct from the contact lines, with plane degree \(e\), nonconstant \(f\) of degree \(d\) and \(s_0\) points of total contact order one on its normalization. We claim
\[
                      e\le\max(2s_0+478d,3961d).                 \tag{1}
\]
On the normalization \(\mathbf P^1\), use homogeneous forms \([Z:N:G]\) of degree \(e\) without common zeros, and put \(y=dx/df\) in the function field. If every minor solution vanishes at \((x,y)\), choose two linear combinations with nonzero resultant in \(\mathsf Y\) over \(\overline{\mathbf Q}(f,\mathsf X)\). This is possible by the gcd property, taking one combination with positive \(\mathsf Y\)-degree and avoiding its finitely many factors in the second. Positive degree occurs since polynomials only in \(\mathsf X\) meeting the six double-zero conditions would require degree at least twelve. Alternatively a nonzero combination in \(\mathsf X\) alone immediately gives the desired relation. The resultant has degree at most \(10\cdot396\) in \(f\) because both \(\mathsf Y\)-degrees are at most five. Thus \(x\) has degree at most \(3960d\) on the line. Indeed if \(x\) is nonconstant use the irreducible equation of the pair \((f,x)\), whose degree in \(f\) bounds the projection degree to \(x\), then multiply by the degree to the image, at most \(d\). Since the poles of \(x,f\) together cover the entire pulled-back \(G=0\) with maximum order equal to its multiplicity at each point, \(e\le\deg(x)+d\). This proves the second bound.

Otherwise take a nonzero evaluated minor polynomial. At a point of the normalization let \(g\) be the order of the form \(G\), \(v\) the pole order of \(f\) (zero away from poles) and \(r=\max(0,\operatorname{ord}(df))\). The sums of \(g,v,r\) are respectively \(e,d,\le2d-2\). The local order of the evaluation is at least
\[
                             -11g-396v-11r .
\]
Indeed \(x\) has pole order at most \(g\), and \(y\) at most \(2g+r\), including when \(g=0\).

If a contact line has local order \(j\ge2\), this bound improves by \(2j\). To see it, \(x-x_{i'}(f)\) has order \(j-g\) and \(y-y_{i'}\) has order at least \(j-g-1-r\), by differentiation. In the Taylor expansion a term of exponents \((p',q')\) has \(2p'+q'\ge4\), so
\[
              p'j+q'(j-1)\ge2j .
\]
Translation by \(x_{i'}(f)\) increases the coefficient degree in \(f\) by at most \(11-p'-2q'\). More precisely the pole loss from these translations is at most \((11-p'-2q')v\). Since \(v\le g\), this is paid by the unused part of \(11g\) in the monomial estimate, proving the improvement.

At a crossing keep the larger order if at least two, otherwise keep neither. For each of the fifteen crossing images, the total discarded order is at most \(2d\). Indeed the smaller order is at most the local degree of \(f\) above the image of the crossing, by writing its fibre line as a linear combination of the two lines through that point. Here \(G\) avoids crossings. When both orders are one, discarding both costs at most twice that local degree. The sum of kept orders over all points is therefore at least \(6e-s_0-30d\). Summing the local inequalities for the nonzero rational function gives
\[
                 0\ge2(6e-s_0-30d)-11e-396d-22d ,
\]
which proves (1).

## 3. Generic choices and finite local exclusions

For rational curves of fixed degree \(e\), the families with \(s_0\le3\) are finite and those with \(s_0=4\) have dimension at most one. The proof is the marked deformation argument of §3 of the smooth proof with the normal determinant bundle of degree \(3e-2\). The contacts have total order \(6e\) at at most \(3e+s_0/2\) marked points. The mandatory zeros of the determinant, of order at least \(j-1\) at a point of total order \(j\), leave degree at most \(s_0/2-2\). This uses only transversality at the crossings and the birational parametrization of the image, and applies to singular curves on their normalization.

Take all these conditions for \(1\le e\le31688=3961\cdot8\). The bound suffices by (1) whenever \(d\le8\) and \(s_0\le4\). Exclude \(U=0\), which is already absent. For \(s_0\le3\) choose \(G\) transverse at smooth points of the curves, off contacts, with \(P_*\) missing them. These are generic conditions because the curves are finite in number and \(P_*\) varies on \(U=0\). For \(s_0=4\) require that any intersection of \(G\) at a simple contact be transverse on the normalization. At each such marked point there is just one tangent line, since order one implies immersion. Thus the bad line locus has dimension at most one. All these conditions are finite algebraic tests by parametrization and elimination as in the smooth effective procedure. We may choose \(G\) generically since \(G=U+\gamma(T-\lambda Z)\) ranges over an open subset of the dual plane. Also impose
\[
            \sum_i\frac{\beta_{i1}-\beta_{i2}}{1-\lambda\alpha_i}
                       \ne0 ,
\]
which holds at \(\lambda=0\).

We exclude two small exceptional types by fixed good prime locks. Choose distinct sufficiently large primes \(q\equiv5\bmod8,\ q\equiv1\bmod7\) and require \(v_q(B_0)=-1\) at all of them. Take \(B_0=B+1/Q_*\) for the product \(Q_*\) of the primes. Exclude these primes when choosing \(p,\Lambda\). The parity of the trace in §4 of the smooth proof forces \(F\) to have a pole at each such prime, hence \(G\) vanishes in the primitive reduction.

* For each of the finitely many geometrically integral \(\mathbf Q\)-defined conics with \(s_0\le1\), prescribe at its own prime \(q\) that the reduced \(G\) miss the entire conic over \(\mathbf F_q\). The conic is smooth at good reduction. There are \(q(q-1)/2\) external lines by the elementary secant and tangent counts on a smooth conic. They cannot all lie outside the open of the dual parametrization for sufficiently large \(q\). This excludes those conics. Non-rational geometric components meet their distinct conjugates only in finite sets, which supply at most finitely many finite values of \(F\) on the chart.
* The other 42 lines through two crossings have \(s_0=2\). Assign each one its own prime \(q\), and write \(Q_{\rm line}\) for the product of **these 42 primes only**. Prescribe \(G\) so its intersection with that line modulo \(q\) has \(U,P_c,Q_c,Q_c-P_c\) all nonzero and \(-P_c/Q_c\) a nonsquare. These are possible congruences. On the line, modulo a rational-function square, \(-P_c/Q_c\) is a nonzero scalar times a degree-one fractional linear function, because all but the two simple contacts occur in pairs. Thus about half the rational points have the desired nonsquare value. The extra exclusions remove only a bounded number. Indeed \(Q_c-P_c\) cannot be identically zero there by the same nontrivial squareclass. Choose an allowed intersection and then a line \(G\) through it in the parametrized open, distinct from the locked line. For every tuple on that line, \(a,b\) are units at \(q\) with \(-a/b\) nonsquare. The local gate condition in §4 below excludes it.

All these congruences are compatible with the earlier open conditions by the Chinese remainder theorem and Zariski density. The only other line with \(s_0<4\) outside the contacts is \(U=0\), already excluded.

## 4. Local requirement at the 42 line primes

Use pole coefficient \(7/Q_{\rm line}\) instead of \(7\), hence score
\[
                        \frac{7L^2}{Q_{\rm line} a b}.
\]
It suffices that the gate force \(v_q(L)\le0\) at the unit pairs prescribed in §3. The negative odd valuation of this score is impossible by the pole block. The prime locks on conics require no gate condition. The local calculation for a gate of the form
\[
  a R W=a+b Z_r^2,\qquad
  ab B_0'=bR^2+a C_0^2,\qquad
  ab L=b(B_0')^2+a(B_1')^2
\]
is as follows. Here \(W=\operatorname{Tr}(V_r)\) and \(Z_r=\operatorname{Tr}(V_r+B_r)+\kappa\) with \(\kappa\) integral at the chosen primes. The row defining \(B_1'\) is immaterial. Since \(-a/b\) is a nonsquare unit, the first numerator has order \(\min(0,2v_q(Z_r))\) and never vanishes. Thus \(W\ne0\); the reference cubic then gives its nondegenerate chart. If \(W\) is integral we obtain \(v_q(R)\le0\). Otherwise \(V_r\) is polar in the inert completion. The reference equation gives either \(B_r=V_r+O(1)\) or \(B_r\) integral. Thus \(Z_r\) equals either \(2W\) or \(W\) up to an integral error, and \(v_q(Z_r)=v_q(W)\), again giving \(v_q(R)\le0\). The same nonsquare condition in the other two rows gives \(v_q(L)\le2v_q(B_0')\le4v_q(R)\le0\), as needed.

## 5. Uniform geometry and the single-residue comparison

Here are the changes to the proof of the smooth quartic and its single-residue note. Use the same height notation, except that \(H_s\) is the projective plane height. With \(\mathcal H\) the line class, blow up \(P_*\) and denote the exceptional divisor by \(E\). The divisor \(\mathcal D+G\) has simple normal crossings. Its reduced total transform equals its full pullback since only the smooth component \(G\) passes through \(P_*\). We have
\[
 2K_{\mathrm{Bl}_{P_*}\mathbf P^2}+\pi^*(\mathcal D+G)
          \sim \pi^*\mathcal H+2E,\qquad H_s=H+h_E+O(1).
\]
The second equality follows because the pencil has simple base ideal the maximal ideal at the single point \(P_*\). The trace-zero components \(Z_1,Z_2\) and their formal and height estimates are unchanged, with all new fixed bad places added to the constants. Use the same \(L_{\rm loss}\) as in the single-residue note.

In the first joint product and separate surface calls, §5 of the smooth proof, twice Vojta minus the height of the full original boundary gives exactly (5) with \(E_P=E\). An isolated positive \(G\)-hit with \(N\) a unit costs at most \(R_{\rm sim}\) in total. Indeed \(F\) then has pole depth one and \(v_\ell(t_*)\) is odd, so a positive trace order is a second hit and a negative odd order requires simultaneous poles. Hits with \(N\) also vanishing cost at most \(h_E+O(1)\). As in §2 of the single-residue note the isolated trace-zero hits cost at most \(h_Z-L_{\rm loss}+O(1)\). We obtain
\[
                     \mathcal R\ge .9H+L_{\rm loss}-O(1)
\]
away from the proper exceptions, using \(H_s=H+h_E+O(1)\) to absorb the small error uniformly. In the separate call for any fixed carrier, enlarge the constants by its fixed trace support. These proper sets are independent of \(B_0,p,\Lambda\).

For each remaining moving threefold in the joint exception dominating both surfaces, use the resolution mapping to this blown-up plane and the carrier. The graph inequality (6) of the smooth proof applies unchanged, adjoining the proof coordinate \(w\). Use inequality (14) of the single-residue note, with the two invariant differentials killing the tangent directions of the two elliptic graphs. It gives the lower bound
\[
                     H_s+2h_E+H+h_{T_d}+h_{B_{\rm sh}}
\]
before the small errors. The isolated \(G\)-charge, shared-component gain, graph hits and \(T_d\)-charge are exactly those of §3 there. In particular every prime in \(L_{\rm loss}\) pays one extra unit either by an unused \(G\)-charge or by \(B_{\rm sh}\). This leaves the same lower bound with coefficient .9 off the new proper exceptions. A geometric component not defined over \(\mathbf Q\) can be replaced, for rational points, by the lower-dimensional intersections with its distinct conjugates as before.

For a fixed contact curve take the same marks on its normalization, the \(o\) odd poles of \(f\) and the \(s_g\) simple contacts off \(G\). A constant value, point or singularity on the original curve contributes at most finitely many finite \(F\)-values. The proof of (9) in the smooth argument and the single-residue gain give the leading expression
\[
            \frac{4g_C-4+d+o+s_g}{d}H+L_{\rm loss}.
\]
Indeed every prime contributing to \(L_{\rm loss}\) hits a marked odd pole, since \(v_\ell(F)=1-2j\) for \(j\ge1\). It therefore does not contribute to the charge for isolated \(T_d\)-hits. The same calls on the fixed curves alone treat any fixed carrier, by enlarging the constants after that carrier is known.

The displayed fraction is at least \(5/9\). Only rational curves with \(d\le8\) require discussion. For \(s_0\ge5\), an omitted simple contact occurs on \(G\) off the base point, and either supplies an odd pole or costs at least two in the polar degree. Thus \(o+s_g\ge s_0-\lfloor d/2\rfloor\), which suffices. For \(s_0\le4\) the finite bound (1) applies. For \(s_0=4\), the genericity condition on \(G\) gives \(o+s_g\ge4\). For \(s_0\le3\), \(d=e,\ o=d,\ s_g=s_0\) by §3. This suffices for \(d\ge3\), and also for \(d=2,\ s_0\ge2\). The remaining lines and conics have already been excluded. The error choices now yield in every branch
\[
                      \mathcal R\ge .53H+L_{\rm loss}-O(1).        \tag{2}
\]

Choose \(B_0\) in its required congruence form after the first exceptions and all the vertical models just described. It can meet the graph transversality conditions by the same generic smoothness argument of §6 of the smooth proof. All final product exceptions project into dimension at most three in the original product with \(w\). The separate fixed-carrier calls have their same finite lists independent of the actual fixed label. Thus §8 of the smooth proof, including the fixed-carrier squareclass exclusions and the independent choices of \(p,\Lambda\), applies verbatim with this plane, its projection \(f=N/G\) and the new fixed prime exclusions. This costs Vojta through dimension four over fixed number fields. In the explicit reading use the effective procedure of that proof. The additional tests of §§2–3 are bounded-degree parametrization, finite incidence, kernel, gcd and residue tests; in particular there is no enumeration over an unbounded set of curve degrees.

For the last height contradiction use (11)–(13) of the single-residue note. They depend on the trace, the source, the simple-prime comparison and the uniform lower bound (2), and remain unchanged. The large prime exponent \(k\) is selected after all fixed data. In particular for large \(k\) at least one usable comparison prime remains, since the total losses to an input denominator and simultaneous poles are \(o(H)\) in the required small-error sense. This supplies a prime for any local zero-branch exclusion preceding the actual comparison, provided the carrier and trace have already been recovered independently of that branch.

## 6. Ordered shifts

For a fixed integer input and the prescribed carrier lift, assume as usual that \(F\) is fixed before the reference label and is at least \(B_0+w\), including at zero. Exclude the value \(1/\gamma\) and the finitely many finite images of contact crossings by taking \(k\) large. The affine pencil member has
\[
                 T=\lambda Z+\frac{F}{1-\gamma F}.
\]
Take \(Z=v\). Each \(H_{ij}\) becomes a linear function of \(v\) with leading coefficient \(1-\lambda\alpha_i\), and all six roots are rational and distinct. The cubics \(P_c,Q_c\) have the same nonzero leading coefficient. Their difference has degree exactly two by the condition at the end of §3. Its roots are disjoint from all six contact roots. Therefore \(a,b\) both grow linearly as \(v\) tends to infinity at the prepared places, and \(a/b\to1\).

Use the six rational shifts, clearing denominators by a common square, and pad with a zero shift if needed to ensure numerator units at all prepared primes. The ordered Sun packet in §9 of the smooth proof gives \(v=N_0/(D_c w_0)^2\) with the six distinct shifted prime numerators \(\ell_{ij}\equiv1\bmod8\), avoiding the fixed and input-specific supports and all required resultants. At these primes the two valuation patterns in §1 occur. The exact squareclass of \(7a/(Q_{\rm line} b)\) is
\[
                   7 Q_{\rm line}\prod_{i,j}\ell_{ij},
\]
positive and seven modulo eight because there are 42 line primes each five modulo eight. This is also the squareclass of the score in §4 whenever \(L\ne0\). At all foreign primes the score has even valuation. At prepared places, any gate lift with bounded nonzero \(L\) or \(L=O(1/v)\) and globally \(L\ne0\) makes the score have arbitrarily large positive depth and makes it real strictly between zero and one for sufficiently strong preparation. At the six selected primes \(v_{\ell_{ij}}(L)\ge1\) suffices for positive depth. The actual reference, zero and gate lifts and the BB witnesses are separate algebraic requirements.


## 7. Finite checks

The two scripts here use Python 3.12 and SymPy 1.14. Run them with both files in the same directory.

* `python -B jet25_20261212.py` verifies the incidence count, the rank, gcd and weight tests at the sample and a second specialization, the small-degree margins and illustrative congruences at 42 line and six conic primes. Its [receipt](jet25_receipt.txt) includes a digest of the 48 triples \((q,\gamma,\lambda)\).
* `python -B lowconics25_20261212.py` checks the optional degree-two enumeration. Use the graph whose six vertices are the lines and whose edges represent their crossings lying on the conic. Every vertex has degree at most two. A vertex of degree zero requires a tangent, and every vertex of degree one also requires a tangent at the indicated crossing except for at most one vertex contributing the single simple point. Two intersecting lines cannot both be tangent there. The script enumerates those possibilities. In the primal equation, lying on the conic and having a specified tangent there are linear constraints in its symmetric matrix, while tangency at an unspecified point is quadratic using the adjugate. In the dual equation a tangent gives a linear incidence and each prescribed crossing on a tangent gives a second linear equation. Other crossings are quadratic by the adjugate. The script uses the smaller kernel dimension and solves for rational points in all its projective charts by elimination. It finds [six smooth conics](lowconics25_receipt.txt). The general proof needs only the independent finite-type elimination of §3 in degree two.

Neither computation evaluates the large-degree genericity search, the explicit Vojta data or the final polynomial coefficients.
