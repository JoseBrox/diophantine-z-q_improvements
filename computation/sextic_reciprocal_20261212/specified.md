# A specified sextic in 98 variables

The [integer polynomial](expanded-specified.txt) defines the integers in the rationals, with the input included in the 98 coordinates. It has degree six, 5,588 terms, content one and maximum absolute coefficient of 361 bits. All parameters are fixed. Use the [99-variable proof](../sextic_specified99_20261212/README.md) with its scalar comparison, tower, endpoint, provenance and retained arithmetic inputs. This is the lead’s specified transfer of the Astra 6.3 carrier agent's [corrected first factor](README.md#the-modified-first-factor-and-the-reciprocal-trace). The argument uses no added abc, OM or WM.

## Modified first ordinary factor

Write \(y=1/c\). Use the same first ordinary factor \(V_0\) as in the [93-variable family](README.md) and the correction
\[
 V_0=1+c^5(E_0^{\rm ph})^4-c^7(E_1^{\rm ph})^4+
                   c^2\overline{b_t}^{\,2}+c^4a_n^2,\qquad
 \widetilde V_0=V_0+y/V_0 .
\]
Here \(a_n,b_t\) are the physical first and second reciprocal abscissae in the respective secants. The new physical \(a_n=y\,nF\) gives \(y^2 c^4 a_n^2=nF^2\), so exsq0 is unnecessary. Keep the second and third physical factors \(V_1,V_2\), with the balanced reference tag in \(V_2\). Put \(V_0=\alpha+\beta\sqrt2,\ k=2\alpha\). Introduce the rational entry \(q_*\) with
\[
 k q_*=y-\operatorname{Nm}(V_0).
\]
The independently established scalar endpoint and the height bound ensure at least one consumed ordinary prime. At that prime \(v(y)>0\) is odd by the cover, so \(y=-2\beta^2\) is impossible. This excludes \(k=0\) before the ordinary trace is used. It also excludes \(V_0=0\).

Since \(V_0^2+y=k(V_0+q_*)\), use
\[
 y^2 J=(V_0+q_*)VG1\,VG2,\qquad
 (s'-k)\operatorname{Nm}(J)=y\operatorname{Tr}(V_0\overline J).
\]
Here \(J=x_{150}+\sqrt2 x_{151}\), \(VG1=y^2V_1,\ VG2=y^2V_2\). At every consumed ordinary prime and either slot,
\[
 v(\widetilde V_0)=\min\{v(V_0),\,v(y)-v(V_0)\}\le v(y)/2
\]
is finite since the two valuations differ. The other factors have finite nonpositive valuation by their original distinct classes. Thus \(J\ne0\), and the last row gives \(s'=ks\), where \(s=1+c\operatorname{Tr}(1/(\widetilde V_0V_1V_2))\). In the five-coordinate native pole with \(D_o=7c/9\), multiply the five coordinates by \(k\). Then the product row is \(V'W'=(s')^2-D_o k^2\), and the two differences of squares still have coefficient \(D_o\). This transformation is reversible, so the physical inequality on \(s\) holds unchanged.

For \(v(y)=e>0\) odd the inequality gives one slot with \(v(\widetilde V_0V_1V_2)>-e/2\). Since \(v(V_1),v(V_2)\le0\), that slot has \(v(V_0)\ge v(\widetilde V_0)>-e/2\), and \(v(V_1),v(V_2)>-e\). Exactly as in the [93-variable family](README.md), the only possible minimum tie within \(V_0\) is at zero. The first factor gives both of its cleared errors of valuation greater than \(e\) and its reciprocals of positive valuation. The second and third factors give all remaining errors of valuation greater than \(e\) and all remaining reciprocals of positive valuation. The balanced tag is a unit at every ordinary prime. Thus the original fourth-power and second-power comparisons follow, with the same treatment of the deleted \(gS\) entry.

For integer realization, choose the local targets at selected primes in the original order of the two conics, retaining their prescribed squareclasses and depths. Their leading units for \(c\) can be fixed in the open boxes before the final reference CRT, since the local targets use only the already fixed lists. At synchronized depth \(d\), the altered summand of \(V_0\) has valuation \(4d-4\). If \(d=1\), keep the CRT residue of the reference index \(h\) outside \(0,1\) and the at most four roots of \(1+\lambda h^4=0\) as in the [93-variable preparation](README.md#canonical-integer-choices-and-all-other-places). The same coefficient is obtained because \(H=[h]P,\ U_n=[n/4]H\) and the fixed nonzero \(n/4\) is a unit at the selected primes. The selected primes are large and prime to the simultaneous reduction orders. Thus \(V_0,\widetilde V_0\) are units at the good slot. At the opposite slot \(H\) reduces to \(P\) and \(f(H)\) is a unit, so \(v(V_2)\le-4\), whereas \(v(\widetilde V_0)\le1/2\). Hence the inverse trace is a unit and the pole argument has depth one.

At every positive odd \(v(c)\) outside the fixed places the bound \(v(\widetilde V_0)\le-v(c)/2<0\) makes the inverse product integral and \(s\) a unit. The original approximation argument rules out further negative odd depths. At the real and fixed places \(c\) is a sufficiently small square and \(V_0,V_1,V_2\to1\), so \(\widetilde V_0/y\to1\) and \(s\to1\). This retains the real interval, dyadic class seven and adequate depth, and the 7-adic box. At all remaining even depths away from 7 the pole valuation is even, giving the square reduced denominator.


## Complete compilation and projection

The [builder](build98.py) starts at the byte-pinned 99-coordinate table. The physical first secant reciprocal was \(c\,nF\) and becomes \(y\,nF\). Thus substitute \(y^2 nF\) for the old pair in 27, 28, 31–34, dividing rows 33 and 34 by \(y^2\). Keep the guard \(cy=1\). Delete rows 77 and 78, substitute the new \(nF\) for exsq0 only in the first factor, and use row 77 for the one new rational correction. The only other changes are rows 95–96 for the field product, row 20 for the trace and row 21 for the rescaled pole. In particular every step establishing the scalar endpoint and the existence of an active ordinary prime in the [parent argument](../sextic_specified99_20261212/README.md#scalar-comparison-and-endpoint) precedes any division in this new ordinary block. The separation estimates above restore exactly the same ordinary divisibilities. The original height and Pell contradictions therefore give integrality. The modified ordered choices give completeness, including zero, with the same input-dependent finite disks for the scalar comparison.

The [table](system98.json) lists all 98 coordinates. Every term gives the one-based indices of its variables with multiplicity and the coefficient. All parameter powers are zero. Add the squares of the 88 residuals, 69 cubic and 19 quadratic. The [census](census98.json) records the exact expansion. From this directory run

~~~sh
python3 -B build98.py
python3 -B replay.py
~~~

Both the direct expansion and a separate multiplication of signed term lists agree with every coefficient. These calculations verify the polynomial identities and size. They do not prove the inherited external arithmetic theorems.
