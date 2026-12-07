# Repaired 84-variable mixed comparison base

**Partial construction, not a defining polynomial for \(\mathbb Z\).**
Carbon's 86-variable proposal at
[6ad90e72](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/6ad90e72ac7103cfc2079ddb9ec186fee9c8f418/computation/laurent_audit_and_mixed_base_20261207)
introduced a promising mixed-carrier architecture: only one quadratic-field
label pair, a six-coordinate reference chart, and two rational carrier
points. We retain Carbon's architecture and ordinary gate. We correct
a scalar parity error and remove two registers. The result leaves **23
rational variables of headroom to 107**, before adding a growth certificate.

This is a research continuation under the inherited arithmetic inputs of
[129](../one_conic_quartic129_20261206/README.md),
[130](../one_conic_quartic_20261206/README.md), and the
[mixed-carrier height argument](../../papers/elliptic_divisibility/mixed_carrier_all_depth_20261204/README.md).
The global reduced-index growth certificate remains missing.

## 1. Scalar parity failure in Carbon's original base

The original scalar is
\[
 1+c_s(C^{-2}z_c/z_j)^2+c_s^3/g_j^2+c_s^2/g_c^4,
\]
where \(z_i=-x(W_i)/y(W_i)\) and \(g_i^2=x(W_i)\).
The two odd terms need not have distinct residues modulo four: the
valuation of the formal-parameter ratio need not be even, and neither
need the valuation of \(g_j\).

In fact take \(C=193^{20}\), \(p=29\),
\(W_c=W_j=[17](9/4,-21/8)\) on \(y^2=x^3-2x\), and take the
positive rational square root \(g=g_c=g_j\) of the abscissa.
Then \(v_{29}(g)=-1\). With \(i=10133\), \(v_{29}(1+i^2)=3\).
Put \(c_s=i g C^{-2}\). The three nonconstant terms have valuations
\(-1,-1,2\), but their sum has valuation 2. Thus the original scalar
factor is a unit with residue 1 even though \(c=j\).
This is a counterexample to its claimed **local extraction**, not a
claim that the full 86-coordinate system has a specified false-input zero.
The independent Fraction script [check_parity.py](check_parity.py)
reproduces it by actual elliptic group arithmetic.

## 2. Replacement and register count

Use \(x_i=g_i^2\) and \(\eta_i^2=x_i^2-2\). These equations force
\(g_i,\eta_i\ne0\) over \(\mathbb Q\), and
\((x_i,g_i\eta_i)\) is a point in the nonidentity doubled subgroup
of the rational carrier, by the known Mordell--Weil group and
squareclass map used in the mixed-carrier source.
Write \(W_c=[c]P_r,W_j=[j]P_r\), with nonzero integer indices
\(c,j\) and \(P_r=(9/4,-21/8)\). The indices are not quantified registers.

Delete the formal-parameter coordinates \(z_c,z_j\), the inverse
of \(c_s\), and Carbon's five scalar helpers. Replace them by six:
\[
 a_2=c_s^2,\quad a_4=a_2^2,\quad x_j T_j=c_s,\quad
 C^2 x_c Z=a_4 x_j,\quad Z_2=Z^2,\quad S=1+T_j^2+c_s Z_2 .
\]
Then use the two quadratic multiplication equations
\(\Psi=\mathrm{Word}\,S\) in the two field components. In the actual
system the six names are cs2, cs4, T_j_new, Z_ab, Z_ab2, S_scalar.
Their physical factor is
\[
 S=1+\frac{c_s^2}{x_j^2}+c_s^9(C^{-2}x_j/x_c)^2.
\]
There are 84 registers and 71 residual quadrics. The inverse of
\(c_s\) is unnecessary: the retained masks force \(c_s\ne0\)
(the raw inverse weight is nonzero and \(L_s=0\) would make \(F\) a
rational square, contrary to its odd valuation at 193).
All divisions in the displayed physical formulas are justified.

## 3. Local extraction

Write \(K_0=\mathbb Q(\sqrt2)\), \(D_E=11-6\sqrt2\), and retain
Carbon's v40 reference chart \(A_r B_r=a_P,\ E_r V_r=D_E/a_P\),
where \(B_r=A_r+S_H+T_H,\ E_r=-A_r-T_H-b_P,\ V_r=S_H+A_r+b_P\).
The constants \(a_P,b_P\) are the fixed point's abscissa and slope.
All four factors are nonzero. The
reference recovery in [Carbon's pinned submission](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/6ad90e72ac7103cfc2079ddb9ec186fee9c8f418/computation/laurent_audit_and_mixed_base_20261207)
is equivalently \(x(H)=B_rV_r,\ x(H-P)=A_rV_r\).
(The identities and proof in Carbon's pinned submission are sufficient
for this use.) Reciprocals are \(A_rE_r/D_E,B_rE_r/D_E\).
The translated-secant equations in Carbon's ordinary block are unchanged,
with weights \(u_o=1/c_o\), \(nG=u_oG_n\), \(nd=u_od_n\).
They recover the same two finite points, their difference \(Q_n\),
and the integer label \(n\) of the 129-variable proof. In particular
\(F_n,G_n\ne0\). The error rows are the usual \(E_0,N_{\rm in}\)
with \(\gamma\) from the 130-variable input construction.

The ordinary factor is
\[
 O=(1+c_o^5 E_0^4-c_o^7 N_{\rm in}^4+c_o^2\overline{G_n}^2)
       (1+c_o f(H))(1+c_o F_n)(1+c_o\overline{f(H-P)}).
\]
Here \(F_n=1/x(U_n),G_n=1/x(V_n)\) are the physical reciprocals
of the label-pair points. In fact solving the two H0 quadrics gives
\(H_{0+}=E_0^2+N_{\rm in}^2/u_o\) and
\(H_{0-}=E_0^2/u_o-N_{\rm in}^2/u_o^2\);
the row Werr is \(u_o^2\) times the first parenthesis.
The remaining multiplication rows give
\(\mathrm{Word}=u_o^2 O\).

At odd ordinary-weight valuation the first parenthesis has three
distinct nonconstant valuation classes \(1,3,2\pmod4\) in each
unramified good slot; the three other parentheses have nonconstant
terms of odd valuation. Thus each factor has nonpositive valuation,
and any unit factor has residue 1. For the new scalar, the two
nonconstant terms have valuation \(2\pmod4\) and odd valuation
respectively, since both rational abscissas are squares.
They cannot tie with each other or the constant. This works at
both positive and negative odd depths.

Use the 129-variable scalar, conic, and masks without alteration.
In the following write \(c_{\rm raw}\) for its raw weight (not the
elliptic index \(c\)), \(M\) for the exterior scalar radical, and
\(M_0,M_1\) for the two ordinary radicals, with all the fixed
exclusions of 129. At every consumed prime, including the anchor
193, the inherited mask argument gives \(v(c_{\rm raw})=-\delta\)
with \(\delta>0\) odd. The unchanged native pole, now on
\(\Psi=u_o^2OS\), forces a slot with \(v(OS)>-\delta/2\).
There is no vanishing-factor exception, by the distinct classes above.
At ordinary places \(v(c_o)=-e_o\le-\delta\); each ordinary term
therefore has valuation greater than \(-\delta/2\). In particular all
four physical reciprocals have positive valuation and the two
ordinary errors have valuation at least 2. Applying just the \(n\)
comparison of the parent (with the other labels absent) gives
\[
 M_i^2\mid I,\qquad I=|\operatorname{num}(\gamma-n)|,\quad i=0,1.
\]
The scalar/Pell conditions on the omitted labels are not used in
this local comparison.

At scalar places \(v(c_s)=-e\le-\delta\). The two terms of \(S\) give
\[
 v(1/x_j)>e-\delta/4>0,\qquad
 v(x_j/x_c)>2v(C)+(9e-\delta/2)/2\ge 2v(C)+17e/4 .
\]
Both points are formal, and the abscissa ratio has even valuation,
at least \(2v(C)+6\). The formal logarithm cancels the shared
entry depth, so
\[
 v_p(c)-v_p(j)=\tfrac12 v_p(x_j/x_c)\ge v_p(C)+3 .
\]
Thus, for \(R=|c|/\gcd(|c|,|j|)\),
\[
                 193^{N+3} M^3\mid R .
\]
This extraction requires no conjectural denominator mass.

## 4. A precise remaining growth task

The aggregate row is
\(A=\tfrac14\operatorname{Tr}x(Q_n)+x(W_c)+x(W_j)\).
For \(B=\max(1,|n|,|c|,|j|)\) the mixed-carrier height estimate
\(B^2\ll1+h(A)\) applies with these fixed positive weights.
If the quadratic-field label point is a fixed torsion translate,
the independence of the three carrier generators modulo torsion
still precludes cross-block common poles in the several-block height
proof: a coincidence gives the same endomorphism relation modulo
torsion. Each quadratic-field block is a single coordinate.
The two rational-carrier coordinates are genuine cyclic multiples
with positive weights. For the finitely many torsion label points
remove their constant contributions. This is the same ineffective
height input, not a new effective bound for arbitrary elliptic curves.

The unchanged shift
\(F(t_1-t_0+17)=-6(A+F+J)^2\) gives
\[
 B^2\ll1+h(t_0)+h(t_1)+h(F).
\]
For \(I\ne0\), the modular bounds and scalar estimate give
\[
 h(t_i)\ll1+M_i^{7/3}\ll1+I^{7/6},\qquad
 h(F)+h(\gamma)\ll1+M\log(2M).
\]
Since \(B\ge R\ge193^{N+3}M^3\), absorb the latter scalar-height
contribution uniformly for sufficiently large even \(N\).
Using \(I\ll B\exp h(\gamma)\) now yields
\[
 \log B\ll 1+h(\gamma)\ll1+R^{1/3}\log(2R)
 \qquad (I\ne0),
\]
with constants independent of \(N\).
In particular, an additional rational quadratic certificate
with at most **23 variables**, forcing
\(\log B\ge K R^\eta\) for some \(K>0,\eta>1/3\), uniformly on
large \(R\), and admitting compatible canonical integer witnesses,
would complete this route to at most 107 variables.
Such a certificate has not been constructed.
An arithmetic condition written only on the integer labels is not yet a
rational polynomial certificate.

## 5. Integer preparation for the base

For an integer input set \(n=\gamma\), choose the canonical \(Q_n\),
and prepare \(W_j\) in a sufficiently deep formal neighborhood at
all odd-depth scalar primes and fixed preparation places.
Choose \(W_c=[m]W_j\) with \(m\) sufficiently divisible there.
These choices make both the reciprocal of \(x_j\) and \(x_j/x_c\)
as small as required locally, and make the \(W_c\) abscissa dominate
the fixed contributions to \(A+F+J\) at the scalar places and at 7.
They precede the choice of ordinary slopes and primes.
In particular \(v_p(A+F+J)\le-v_p(F)\) at odd-depth scalar primes.
At a scalar local target of the 129-variable proof
\(v_p(c_s)=-v_p(F)\); the new \(S\) is then 1 modulo \(p\),
by taking the two depths sufficiently large, including the factor \(C^{-2}\).
Over the reals the shift is at most \(-17\).
Thus the same 129-variable slope neighborhoods and restricted
Gaussian supplier can be used, with these fixed rational points in
place of the Pell points.

Choose the reference neighborhood before the supplier as in 129,
avoiding the exceptional points of the reference chart, and use
its final CRT for the single label pair. At the selected ordinary
primes, in the designated slot the reciprocals have depth at least
2 and the ordinary errors have depth at least 2.
At ordinary weight depth \(-1\) this makes \(O\equiv1\).
The same conic masks suppress the unused scalar factor there,
and the unused ordinary factor at scalar primes. The fixed and
real local boxes suppress both factors as their weights tend to
zero. The native realization and the foreign-prime parity check
are unchanged. This argument transports the parent integer
preparation; it does not assert an independent proof of the
Gaussian prime-pattern or native-realization theorem.

This only establishes the comparison-base task. Any appended
growth certificate must preserve the order of the integer choices
and their local neighborhoods; independent existential feasibility
on an unrelated set of witnesses is insufficient.

## Verification

Run the standard-library builder:
node computation/mixed_base84_20261207/build.mjs
and python3 computation/mixed_base84_20261207/check_parity.py.

The reviewing session independently expanded all squared residuals
at \(N=20\), checked full support and the input fourth-power
coefficient 1, and reproduced Carbon's parent counts before the repair.
The repaired fixture has 921 monomials and maximum coefficient
bit length 608. These are circuit checks, not a verified
107-variable definition or a full repository CI run.
The [original snapshot](carbon86-snapshot.json) is preserved solely
as the credited, uncorrected Carbon input to the transformation.
