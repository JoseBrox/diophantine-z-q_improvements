# A specified sextic in 94 rational variables

The [expanded integer polynomial](expanded-specified.txt) has projection precisely \(\mathbb Z\) onto its first variable in rational solutions. It has degree six, 7,032 terms, content one and 361-bit maximum absolute coefficient. All coefficients are fixed. The [system](system94.json) lists 94 rational coordinates including the input and 86 residuals, ten quadratic and 76 cubic. The polynomial is their sum of squares. Each stored term is its integer coefficient times the product of the one-based coordinates on its list, with repetition for powers.

The lead adapted the Astra 6.3 carrier agent's [four-entry secants](README.md#four-entries-for-each-secant) to the [specified 98-variable polynomial](../sextic_reciprocal_20261212/specified.md). Use its arithmetic inputs, including the [effective scalar bound](../sextic_specified99_20261212/scalar.md), [fixed height endpoint, three-label construction and specified balancing](../sextic_specified99_20261212/README.md). The argument uses no added abc, OM or WM. Below we prove equivalence with the specified source, including the fibers of the new equations at zero.

## Field coordinates

Throughout, \(c=x_{155},y=x_{156},cy=1\) in source labels, and \(S,T\) are the reference slopes. The pure and mixed terms of each field equation are taken in \(1,\sqrt2\). Use the four entries \(s,a,b,q\) of each secant in place of its first and second slopes, secant parameter and physical reciprocals, with \(P=(q-s)^2+D(a+b)\), \(D=11-6\sqrt2\). Store the physical unscaled reciprocals under the labels ending in F,G. Thus when recovering the 98-coordinate table the old \(nF\) equals \(c a_n\), the old \(tF,tG,zG\) equal \(a_t,b_t,b_z\), respectively. The old joint entry is \(J_2=\overline{b_n}+c a_z\).

In the original 98 coordinates the first and third secants together stored nine field entries including the joint entry. The second secant stored five. They now use twelve altogether, saving four rational coordinates. Rows 27–38 are the three pairs of field equations
\[
 Da^2+s^2a=1,\qquad aq^2=bP.
\]
Use the first comparison of the family proof in rows 59–64 for every secant and its second comparison only for \(n\), in rows 39 and 40. In rows 55–58 and 114–115 replace \(h(h+s+t')\) by \(P\), where \(t'\) is the old second slope. Only the product occurs there. The generator evaluates those old subexpressions at \(h=1,t'=P-1-s\) for this polynomial substitution.

## Recovering the secants before using the index equations

The unchanged reference cubics recover a finite point with nonzero abscissa. The scalar denominator guard of the [99-variable proof](../sextic_specified99_20261212/README.md) is unchanged. Therefore the two quotient equations force \(P_z,P_t\ne0\) in order. With \(q\ne0\), the family proof recovers \(h=P/q\), \(t'=q-s-h\) and the original cleared comparison, using the first comparison alone. At \(q=0,\ b\ne0\), \(P=0\) so only the \(n\) case occurs. Its second comparison recovers the missing identity at \(h=0,t'=-s\).

At \(q=b=0\), the first comparison forces \(S=0\), and \(P=1/a\) is the abscissa of \((1/a,s/a)\) on the elliptic curve. Thus in every case any nonzero \(P_z,P_t\) entering the scalar test is an elliptic abscissa, even before recovering the intended labels. At 193 their valuations in both slots are even. The [scalar argument at 193](../sextic_specified99_20261212/scalar.md#scalar-soundness) only uses these parities, the actual reference, the fixed input factor of depth 17 and the scalar native pole. It forces \(v(1/x(H))>35\) in one slot. Then \(S^2=x(H)-D/x(H)\) has negative valuation, contradicting \(S=0\). This removes the last exceptional fiber without using the ordinary pole or assuming a priori that the reference is nontorsion.

## Ordinary weights and pole

In the 98 table write \(V_0,V_1,V_2\) for the physical factors and \(t_0\) for the rational correction. The stored entries \(VG0,VG1,VG2\) were \(V_0,y^2V_1,y^2V_2\). Now use \(yV_0,yV_1,y^2V_2\) and correction \(y t_0\). The field entry \(J=x_{150}+\sqrt2 x_{151}\) is unchanged. Make the following substitutions in the [98 table](../sextic_reciprocal_20261212/system98.json).

* Row 77 is the old correction equation multiplied by \(y^2\), with right-hand parameter \(y^3\).
* Put \(M_0=yE_0^2-E_1^2\) as in rows 75–76. Rows 79–80 are
  \[
       y^2 VG0=y^3+M_0^2+2M_0 E_1^2+y\overline{b_t}^{\,2}+c a_n^2.
  \]
  Multiply the old rows by \(y\) and use \(2yM_0 E_0^2-M_0^2=M_0^2+2M_0 E_1^2\). In rows 85–86 replace the old \(VG1\) by \(yVG1\).
* Rows 89–90 use \(yJ_2^2=y\overline{b_n}^{\,2}+2\overline{b_n}a_z+c a_z^2\) directly. The specified scaling of the reference square in 91–92 is unchanged.
* In rows 95–96 the scaling of \(VG0+t_0\) as a whole cancels that of \(VG1\), leaving the product and \(J\) unchanged. In rows 20–23 multiply all five ordinary pole coordinates and the stored trace score by \(y\) relative to their 98-coordinate values. The equations retain the same form since row 20 scales by \(y\), and rows 21–23 by \(y^2\).

All scalings are invertible. This yields a solution of all 98-coordinate equations from every rational solution of the new rows. Conversely every integer has the canonical witnesses of that construction, including zero. Set \(q=h+s+t'\) and use the physical reciprocals for each, then perform the indicated changes of weight. The forward secant identities hold even at zero slopes and tangencies. No new choices or local approximation are needed.

## Reproduction

Run the following inside this folder with Python 3.12 and SymPy 1.14.

~~~sh
python3 -B build94.py
python3 -B check_secant.py
python3 -B replay.py
~~~

The [generator](build94.py) pins the old system by SHA-256, computes the new rows, compares two exact expansions and verifies the stored files. The [symbolic checks](check_secant.py) cover the forward and inverse identities, the exceptional values and the weights. The [independent expansion](replay.py) rechecks the [census](census94.json) and every coefficient. These checks cover the reduction and its arithmetic guards. The cited underlying arithmetic results remain external.
