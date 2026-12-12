# A fixed sextic in 99 rational variables

The [integer polynomial](expanded-specified.txt) has 99 variables, including its first coordinate, 5,559 monomials, degree six, content one and maximum absolute coefficient of 361 bits. Its projection over the rationals is exactly the integers, relative to the retained arithmetic inputs of the [balanced 138-variable quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/f4705766b5ff5336440221dc1be428cc641a98fa/computation/three_label_specified138_balanced_20261207/README.md). All coefficients are specified. The inherited exponent is eight. This construction needs no added abc, OM or WM. The [94-coordinate family](../sextic_family94_20261212/README.md) shares several algebraic steps but its ineffective height threshold plays no role here.

The lead developed this reduction with the Astra 6.3 carrier agent. It builds on Carbon's six-channel balancing, the earlier linear cover and effective endpoint credited in the [lead review](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/computation/three_label_specified138_linear_20261207/README.md), and the [three-label arithmetic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/three_label_abscissa_20261206/README.md). It retains their elliptic group and formal comparisons, effective modular and abscissa-sum estimates, ordered Gaussian prime supply, Châtelet and conic approximation inputs and native-pole existence theorem. See also the [arithmetic inventory](../../docs/arithmetic_inputs.md). The present verification concerns the changes to that argument.

## Coordinate and row ledger

The [complete table](system.json) lists the coordinates in order, followed by the residuals. In each term the first entry is a list of one-based coordinate indices, with repetition for powers, and the second entry is the signed integer coefficient. An empty index list denotes the constant monomial. Sum the squares of all 89 residuals. Over the rationals the sum vanishes exactly when all 19 quadratic and 70 cubic equations hold. The index list starts with the literal input \(X=x_1\). A nonzero leading form in any variable cannot disappear from a sum of real squares. The [independent expansion](../sextic_family94_20261212/replay.py) checks full support and degree six directly.

The [source rows](system138.json) are unaltered and numbered from zero in [the compiler](build.py). All field pairs are in the basis \(1,\sqrt2\) unless a factor of two is shown. The following savings use disjoint entries.

| Change | Net reduction |
|---|---:|
| Input and inverse squares, two norms | 4 |
| Three list partials and two cover weights | 5 |
| Two seven-coordinate poles replaced by five-coordinate poles | 4 |
| Scalar weight recovered from its reciprocal, scalar trace replaced by an affine expression | 2 |
| Three field secant denominators and two field abscissae | 10 |
| Three field sum or difference registers and one field product | 8 |
| Cleared Pell comparison and shared secant pair | 4 |
| Four-field translated reference in place of five | 2 |
| Total | 39 |

## Reference, ordinary gates and secants

Apply the [four-entry reference proof](../sextic_family94_20261212/README.md#a-four-entry-translated-reference), using its [exact cubic certificate](../sextic_family94_20261212/reference.py). Replace rows 1, 2 and 5–10 by rows 200–217. The two unscaled squares are \(F_2=x_{50}+2\sqrt2 x_{51}=1/x(H)^2\) and \(B_2=x_{19}+2\sqrt2 x_{20}=1/x(H-P)^2\) at this stage. In particular use the certified cubic for \(x(H)\) in the two quotient rows. The old coordinates 50 and 51 in the balanced equations were divided by \(193^{15}\). Preserve that factor in the third ordinary test. The scalar test below instead uses the physical square. Both reference points are finite with nonzero abscissa, so the two unchanged quotient equations successively force the abscissae of \(Q_z,Q_m\) to be nonzero. All canonical lifts satisfy this reference chart.

Keep \(c=x_{155}, y=x_{156}, cy=1\). The [secant and product calculation](../sextic_family94_20261212/README.md#ordinary-products-and-secants) works before any use of the common pole of that other family. Here the ordinary and scalar poles remain separate. Substitute the graph rows for the input square, \(y^2\), ordinary norm, \(p_T,p_Z\), the three secant denominators, \(H0P,H1M,H2P\) and the product in rows 93–94. In the first secant use the graph from rows 27–28, and in the second use 37–38. The third uses 45–46. Their coefficients are invertible because \(cy=1\). The resulting secant equations are exactly the originals, including tangencies and the zero difference abscissa wherever permitted. No division by a slope is made in them.

In the parent coordinates let \(B_i=[h_i(s_i-t_i)-t_i^2]/(11-6\sqrt2)\), with the second slopes denoted by \(t_i\). Eliminate \(nG=yB_n-nF\) and \(zF=B_z-c\,zG\) by their sum equations. Outside the secants only \(J=\overline{nG}+zF\) occurs. Introduce precisely that pair under the label joint. Remove the comparison pair \(G_*=gS\) by multiplying its dependent equation by \(s_n\) and subtracting \(4L(s_nG_*-4S^2)\), where \(L=Lt\) and \(S\) is the reference slope. Recover this equation at successful ordinary slots as explained below.

For the two unscaled square terms, subtract \(c H1P\) times the field equation at 83 from that at 85, and add \(c H2M\) times the equation at 89 to that at 91. Each field operation uses both components. The old coordinates for \(E_0,E_1,E_2,H,\mathrm{exsq0},\mathrm{inputerror},tF,tG,zG,J\) now equal \(y\) times the new ones, and the old \(VG0\) equals \(y^2\) times the new one. All other coordinates are unchanged at this step. On each row other than the guard multiply by the power of \(y\) recorded as shift, replacing negative powers by powers of \(c\). The compiler checks the identities as Laurent polynomials up to nonzero rational factors. This proves reversibility throughout the guarded locus.

## Cover, including the new branches

Use the original three slopes, their squares, and roots \(d_i\). Put \(a=25/16\), \(w=\mathrm{cover}\), \(W=\mathrm{outer\_cover}\), and \(S_c=1+(w-9/16)(W-1)\). Let \(G(t)\) be the product of the six terms \(32t-b\) for \(b=-77,23,21,-75,51,77\). The three new cubic list equations in the stored squares give
\[
 w d_0^2=G(t_0),\qquad (w-1)d_1^2=G(t_1),\qquad (W-1)d_2^2=G(t_2).
\]
They are obtained by eliminating the partials. Whenever a list product is nonzero, its root is nonzero and the partial is recovered by division. A zero product is an exact marked value. Give this slope ordinary radical one and its fixed height bound. The parent comparison uses only nonzero products on the active lists, so these extra exact values are harmless.

The remaining cover rows with \(r_0=\mathrm{inner\_scaled\_root}\) are
\[
 (w-a)r_0^2=w(w-1)W,\qquad (W-a)S_c^2=cW(W-1)
\]
together with the displayed graph for \(S_c\). The second equation excludes \(W=a\) by \(c\ne0\) and excludes \(W=1\) since then \(S_c=1\). If \(w=a\), the first equation gives \(W=0\). Conversely \(W=0\) gives \(S_c=0\), hence \(w=a\). Here the three list multipliers are \((5/4)^2,(3/4)^2,-1\). Thus every nonzero list product has even valuation at every ordinary prime. All three ordinary radicals are one. This case is excluded by the fixed height argument below. Everywhere else the omitted weights are exactly \(w(w-1)/(w-a)\) and \(W(W-1)/(W-a)\), including the cases \(w=0,1\). The [original local implication and ordered construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/computation/three_label_specified138_linear_20261207/README.md#1-linear-inner-and-outer-cover) therefore apply, also for overlapping supports.

## Scalar comparison and endpoint

Delete \(x_{86}\) using \(1/x_{86}=193^2\,\mathrm{rinv}\) in the intermediate coordinates. In row 4 multiply through by that reciprocal. It cannot vanish, since at zero the new row would require \(A-388947/A=0\) with \(A=10569646080X^2+230807\) and \(x_{76}=1/A\) by row 3. This contradicts the real lower bound on \(A\). Thus \(R=193x_{86}\) is recovered on every branch.

Use the [new scalar comparison and its preparation](scalar.md), proved separately because deleting the constant of the scalar factor changes the arithmetic at the prepared primes. Its inverse pair is stored as ScW. Both poles use the [five-variable equations and their lift](../sextic_family94_20261212/README.md#five-coordinates-for-the-native-pole). Their parameters are \(7c/9\) with the old ordinary score and \(7/(9\cdot193^{16} R)\) with the new scalar score. Dividing the scalar pole variables \(U,V,W\) and the old scalar score by \(x_{86}\) scales the pole parameter by \(1/x_{86}^2\). The score then used is exactly the affine expression of the scalar proof. As a final invertible coefficient adjustment, the intermediate rinv equals 193 times its stored coordinate, the two unscaled square coordinates 50 and 51 equal \(193^7\) times their stored values, and the inverse pair ScW equals \(193^4\) times its stored pair. Clear each equation primitively.

The resulting scalar lower bound and congruences are those of the [fixed endpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/computation/three_label_specified138_linear_20261207/README.md#3-exact-endpoint), with \(L_*=193^{37}, A_0=26 L_*\) and \(B_{\max}\ge (193^7+1)A_0/2\). They hold before using any ordinary comparison. If all three radicals are one, then the original bounds \(B_{\max}^2<100\sum_i h(t_i)+5000\) and \(h(t_i)<2^{306}\) contradict this lower bound. Thus an ordinary comparison prime exists. The physical ordinary factors and the ordinary trace and pole implication are unchanged. The valuation comparison first forces a successful slot with all reciprocal abscissae of positive depth. This step works for arbitrary values of the cleared Pell error. Only now recover \(G_*=4S^2/s_n\), since \(s_n\) has negative valuation and cannot vanish. At every ordinary prime the same comparisons yield
\[
 M_i^4\mid\Delta,\qquad M_i^2\mid\operatorname{num}(\gamma_*-n).
\]
The cited fixed endpoint forces \(\Delta=0\) and then \(\gamma_*=n\) for nonzero input. Integrality reflection gives \(X\in\mathbf Z\), and zero already belongs to that set.

Conversely, for each integer including zero, take the preliminary reference disks, then the Pell powers, as in [the scalar proof](scalar.md). Keep these disks through the original three-list prime construction and final reference CRT. Use the original two conic choices with the prescribed finite and real boxes, then the ordinary and new scalar pole lifts. The canonical slopes avoid the exact marks and all chart exclusions can be avoided on the same progression. The changes above give a rational zero. This proves the claimed projection for the specified polynomial.

## Reproduction

From the repository root with Python 3.12 and SymPy 1.14.0 run

~~~sh
python -B computation/sextic_specified99_20261212/scalar.py
python -B computation/sextic_specified99_20261212/build.py
python -B computation/sextic_family94_20261212/replay.py
~~~

The compiler pins the parent bytes and compares the output table, polynomial and [census](census.json) byte for byte. The independent re-expansion and modular tests check the coefficient arithmetic. The arithmetic deductions above are separate from the finite checks.
