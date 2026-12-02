# Two-operand shared pole under ordinary rational abc (2 December 2026)

**Theorem.** Under ordinary rational abc and the inherited rank-one, trace-height, compatible prime-pattern/recurrence and BB-native-pole inputs of the preceding constructions, the identity model of the integers has strict ambient quartic width at most **103**, improving the two-copy bound 105. The defining coefficients are fixed for every sufficiently large positive integer shift \(B\). This is an existence result with an ineffective cutoff.

The new step combines the [52-coordinate denominator-sensitive contacts](../../computation/denominator_radical52_20261125/README.md), the [shared Boolean gate](quartic.md), and the [v126 positive-power height tree](../../undecidability/abc_paired_height_v126/README.md). Unlike the twelve-input selective comparison, there is no need to allocate separate primes to separate operands: at every consumed prime both operands are compared to their own integer labels in the same slot. We prove soundness and completeness for this new combination, including foreign primes.

## 1. Point chart, inputs and height scalar

Use the notation of the general quartic manuscript: \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a_0=3-\rho\), \(D=a_0^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\), \(P=2R\). Write \(X_1,X_2,X_3\) for the three free rational coordinates of the identity-model graph. In addition to its arithmetic row \(X_3=X_1+X_2\) or \(X_3=X_1X_2\), store two scalars
\[
 Y_i=X_i^2+1\quad(i=1,2).
\]
Thus \(Y_i\) is nonzero and positive at every rational solution. If \(Y_i\in\mathbb Z\), reduced-fraction denominators show \(X_i\in\mathbb Z\).

Use three copies of the finite-pair chart in [quartic.md, §1](quartic.md), with one reference pair of difference \(P\) (using the affine elimination of its \(\eta\)) and two arbitrary finite-difference pairs with difference points \(A_i\). There are \(10+2\cdot12=34\) rational coordinates. The difference labels \(m_i=2\nu(A_i)\) are integers; no coset constraint is imposed. All finite torsion strata are allowed by the chart. Denote the reference slopes by \(S,T_0\) and the other slopes by \(s_i,t_i\).

Store the one scalar
\[
 T=20+\operatorname{Tr}_{K/\mathbb Q}\sum_{i=1}^2\bigl(\eta_i(\eta_i+s_i+t_i)+a_0\bigr).
\]
This is a quadratic row, since the finite-pair chart gives the expression for \(x(A_i)\) directly. Each real abscissa is at least \(-a_0\) in its own embedding, so \(T\ge20\). The unweighted finite-point trace bound used in [v131 §4](../../undecidability/shared_comparison_v131/README.md) gives
\[
 \max_i |m_i|^2\ll 1+h(T).
\]
The bound also covers the zero half-index (finite torsion); translations by the fixed constant in \(T\) affect its height by \(O(1)\).

Store the six scalar registers \(Y_1^{(2)},Y_2^{(2)},L,L^{(2)},T^{(2)},M\) with the quadratic equations
\[
 Y_i^{(2)}=Y_i^2,\quad L=(Y_1^{(2)})^2+(Y_2^{(2)})^2,\quad
 L^{(2)}=L^2,\quad T^{(2)}=T^2,\quad
 M=B+2((L^{(2)})^2+(T^{(2)})^2).
\]
In particular \(M\ge B\). The projective positive-power estimate of [v58](../../papers/elliptic_heights/signed_mixed_power_height_20261117_v58.tex), in the exact fourth-power form used by v126, says that for nonnegative rational \(f,g\) and \(\gamma=1001/997\),
\[
 h(1:f:g)\le\gamma h(f^4+g^4)+O(1).
\]
Use it first for \(L,T\) and then for \(Y_1,Y_2\). The positive-root shift bound \(h((M-B)/2)\le h(M)+\log 2\) is uniform in the positive integer \(B\): before reducing, the numerator of \(M=B+2r\) for \(r\ge0\) is at least twice the nonnegative numerator of \(r\), and the only possible cancellation divides 2. Thus, writing \(H=h(M)\),
\[
 h(Y_i)\le\gamma^2 H+O(1),\qquad h(T)\le\gamma H+O(1),\qquad
 |m_i|^2\ll 1+H.
\]
Every constant here is independent of \(B\).

## 2. A single contact scalar

Use exactly the seven-coordinate contact chart of the 52-variable source, with center \(a=M+16\), slope \(z\), \(x=a-z,\ y=a+z\), \(u=1/c\). Keep both \(c,u\) and the row \(uc=1\). With
\[
 G(t)=Q(t^2),\qquad Q(r)=r^4-130r^3+5073r^2-55120r+50176,
\]
the seven registers are \(z,r_x,r_y,s_x,s_y,F,H_y\). Impose
\[
 r_x=x^2,\ r_y=y^2,\ s_x=r_x^2,\ s_y=r_y^2,
 \quad uF=q(r_x,s_x),\quad H_y s_y=q(r_y,s_y),\quad FH_y=H_y^2+3uF,
\]
where \(q(r,s)=s^2-130rs+5073s-55120r+50176\). These equations recover exactly \(c=H_y/G(x)+3/H_y\) and \(H_y=G(y)/y^4\): \(y=0\) is impossible because \(Q(0)\ne0\); a vanishing \(F\) or \(H_y\) would force both contact arguments to be roots, impossible since \(x+y=2(M+16)>32\).

Enlarge the fixed exceptional set \(S_0\) to include all contact/good-reduction exceptions and primes at most 12. Let \(R_u\) be the logarithm of the product of primes outside \(S_0\) at which \(v_p(u)>0\) is odd. The estimate in §§2–3 of the 52-coordinate source, *before* using its special denominator-depth inequality, gives
\[
 R_u\ge (5/2-3\epsilon/2)H-\tfrac32\log\operatorname{rad}\operatorname{den}(M)-O(1)
       \ge (1-3\epsilon/2)H-O(1).
\]
Indeed the source proof of this estimate uses only the seven contact rows and the height inequality for \(x+y=2(M+16)\), not any particular expression for \(M\). Enlarging the exceptional set costs a fixed constant. With \(\epsilon=1/100\) we obtain \(R_u\ge197H/200-O(1)\).

## 3. Shared Boolean tests and one native pole

For each of the three pairs, with reciprocal abscissas \(F_j,G_j\), store two field fractions satisfying
\[
 J_{F_j}(u+F_j)=F_j,\qquad J_{G_j}(u+\overline G_j)=\overline G_j .
\]
This uses six fields (12 rational coordinates). For each \(i=1,2\), store the two comparison fields
\[
 C_i=Y_i s_i-2S,\qquad E_i=Y_i\overline{t_i}-2\overline{T_0}.
\]
For each of these four fields \(C\), store \(B_C=C^2\) and \(J_C(u+B_C)=B_C\). The four comparison blocks use 12 fields in all (24 rational coordinates). Let \(W\) be the affine sum of all ten field fractions.

Store five rational scalars \(N,\alpha,\tau,\tau_2,d\):
\[
 N=\operatorname{Nm}(W),\quad \alpha=u+N^2,\quad (1+\alpha)\tau=\alpha,\quad
 \tau_2=\tau^2,\quad ud=7\tau_2.
\]
Adjoin the seven-coordinate native pole of [v104](../../undecidability/quadratic_reduction_v104/bb_native_combined.tex), exactly as in the general quartic manuscript. All equations are quadratic.

At a consumed prime \(p\), write \(v_p(u)=\mu>0\) odd. The unequal parities of \(u,N^2\) force \(\alpha\ne0\). The equation for \(\tau\) forces \(\alpha\ne-1\) and \(\tau\ne0\). Since \(d=7\tau^2/u\), the native obstruction rules out negative odd valuation, and hence \(v_p(\tau)>\mu/2\). For \(\tau=\alpha/(1+\alpha)\) to have positive valuation, \(\alpha\) must have that same positive valuation. Unequal parities in \(\alpha=u+N^2\) now imply \(v_p(N)>0\).

At the unramified good slots all reciprocal abscissas have even valuation, and so do all nonzero square comparison fields. The fractions are integral with residues 0 or 1, exactly as in the general Boolean proof. Since \(v_p(\operatorname{Nm}W)>0\), at least one slot has \(W\equiv0\pmod p\). Since \(p>10\), every individual fraction vanishes in that slot. In particular every intended point is formal, and both cleared comparison errors \(C_i,E_i\) have valuation at least one. The formal slopes have valuation at most \(-1\), so division by them gives
\[
 Y_i\equiv2S/s_i\equiv 2\overline{T_0/t_i}\pmod{p^2}.
\]
These congruences mean that the differences have valuation at least two; no prior integrality of \(Y_i\) is assumed. The relative formal logarithm congruences of [v131 §3](../../undecidability/shared_comparison_v131/README.md) then give, after multiplication by the reference half-indices \(h,h-1\), respectively,
\[
 hY_i\equiv2\nu(U_i),\qquad (h-1)Y_i\equiv2\nu(V_i)\pmod{p^2}.
\]
Subtracting yields \(Y_i\equiv m_i\pmod{p^2}\). In particular \(Y_i\) is integral at each consumed prime. For \(Y_i-m_i\ne0\) its reduced numerator is therefore divisible by the square of the consumed radical. The reduced numerator has size at most \(2\exp(h(Y_i))\max(1,|m_i|)\). It follows that
\[
 (197/100-\gamma^2)H\le \log\max(1,|m_i|)+O(1).
\]
The coefficient is strictly positive, and the index estimate makes the right side \(O(\log(2+H))\). This bounds \(H\) independently of \(B\), a contradiction for sufficiently large fixed \(B\) since \(M\ge B\). Both \(Y_i=m_i\) are integers. The output equation proves that all three coordinates belong to the intended arithmetic graph.

## 4. Canonical completeness

Fix integer operands, put \(m_i=Y_i=X_i^2+1>0\), and take \(A_i=[m_i]R\). Fix the height data and contact center **before** choosing the sixteen selected primes of the 52-coordinate source. Prepare bounded point neighborhoods at all required fixed places, including the dyadic place and infinity, avoiding zeros and poles of the point functions and slopes. Use the same half-generator compatible prime supply and simultaneous recurrence as in the general quartic proof. Set \(H_{\rm ref}=[h]P,\ U_i=[hm_i]R,\ V_i=[(h-1)m_i]R\). Synchronize the intended reference formal depths, avoiding prime divisors of the nonzero \(m_i\). The two raw comparisons have positive valuation in the successful slot by the order-four relative-log estimate and depth synchronization.

At every selected prime \(v_p(u)=1\) by the contact proof of the 52-coordinate source. All ten fractions are integral, and in the successful slot each is zero modulo \(p\). Thus \(v_p(N)\ge1,\ v_p(\alpha)=v_p(\tau)=1,\ v_p(d)=1\). The exact full-factor prime-pattern argument of that source shows there are no other positive odd valuations of \(u\) outside the prepared places. At a foreign prime with negative odd valuation of \(u\), the two summands of \(\alpha=u+N^2\) have different parity and hence \(v_p(\alpha)<0\), so \(\tau\) is a unit and \(v_p(d)>0\). At even valuations of \(u\), the valuation of \(d=7\tau^2/u\) is even outside 7. These arguments require no assumption on denominators of the new comparison functions at foreign primes.

At each prepared place take the slope sufficiently large with the inherited fixed-place and real preparation. The 52-coordinate contact asymptotic is \(c\sim4z^{-4}\), so \(u\) tends to infinity. The bounded raw point functions give all ten fractions tending to zero, \(N\to0,\ \alpha\sim u,\ \tau\to1\), and \(d\sim28z^{-4}\). This yields \(0<d<1\) really, nonnegative valuation at every fixed prepared prime, dyadic class seven and dyadic depth at least four. In particular all denominators used in the displayed formulas are nonzero: at the prepared places the limiting regimes avoid vanishing, and the selected-prime check also ensures \(u,\alpha,\tau,d\ne0\). The preceding foreign-prime checks prove square reduced denominator of \(d\). The BB-native prepared existence theorem gives the seven remaining rational witnesses. Fill the output coordinate by the indicated operation. This proves completeness for both graphs.

## 5. Exact ledger

| Block | Total rational coordinates |
|:--|--:|
| Free identity operands and output | 3 |
| Three finite-pair charts with reference elimination | 34 |
| Two shifted-square input registers | 2 |
| Aggregate trace | 1 |
| Fourth-power height tree | 6 |
| Contact chart plus inverse pair | 9 |
| Reciprocal Boolean fractions | 12 |
| Four comparison Boolean blocks | 24 |
| Norm and pole gate | 5 |
| Native pole | 7 |
| **Total** | **103** |

The equations above (90 rational rows) are a complete specification: expand in the fixed field basis \(1,\rho\), clear constant rational denominators row by row, and sum squares. The [exact compiler](verify_abc_two_operand.py) was executed for both operations, confirming 103 coordinates, 90 nonzero quadratic rows and full support over the coefficient ring. It verifies the split contact polynomial and the strict rational height margin. The degree is four, and the count includes all three free coordinates (100 auxiliary coordinates). The domain is still supplied by the existing 52-variable integer definition; ambient equality takes at most 53 variables. Thus the largest graph width is 103, not 105. The theorem supplies an interpretation with coordinate equality as well as an injective identity model. We do not claim a new noninjective abc quartic quotient at this width.

Specializing one operand to a constant in this new proof does not improve the 52-variable integer-definition frontier; the saving arises only from sharing the contact and pole certificates across two inputs. The arithmetic inputs are exactly the cited source inputs, with ordinary abc and the ineffective trace-height bound. No numerical defining specialization of \(B\) or independent reproof of the external arithmetic inputs is claimed.
