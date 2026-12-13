# An unscaled 36-variable quartic with Vojta only on surfaces

**Theorem, 13 December 2026, conditional on Alpöge's.**
Under fixed-field Vojta in dimension at most two and the retained
rank-one, ordered prime-packet and rational-terminal inputs of the
[alternate centered construction](../alternate_carrier_20261213/README.md),
there is an integer polynomial of exact degree four in **36 rational
variables including the input** whose first-coordinate projection is
exactly Z. The coefficient selection has a terminating relative
prescription under the explicit assumptions. No sufficient numerical
defining specialization is evaluated.

This removes one coordinate from
[Powered Center 37](../powered_center37_20261213/README.md), and
improves the preceding 39-variable bound in the surface-Vojta
regime. The four-dimensional 35-variable construction is still
smaller in absolute width. The new ingredients are a norm with
odd poles as well as odd zeros, and a two-row correction allowing
a rational zero-input witness in an unscaled chart.

## 1. Literal carrier, contact and gate

Use K=Q(rho), rho^2=2, d=7-4rho, Gamma=3d^2, theta=-1,
b=12-7rho. Write
\[
 E:y^2=x^3-\Gamma x,\quad E_1:y^2=x^3+4\Gamma x,\quad
 R=(\theta,\theta b),\quad R_1=\phi R .
\]
Retain the group and packet calculations of
[Alternate Deck](../alternate_carrier_20261213/gamma_minus_deck_20261212.md).
In particular E(K)=Z R+{O,T_0}, E_1(K)=Z R_1+{O,T_1},
where T_0,T_1 are the rational points (0,0) on the two curves,
and phi E(K)=Z R_1. The proof uses the unscaled carrier of
[Gamma 19](../../../docs/audits/conditional_fibers_20261212/quartic_routes_20261213/gamma19_20261212.md).

Write W=X, the literal input. Store nine field entries
r,e,w,f,g,Z,s,t,L and abbreviate D=w+r/2. Impose
\[
\begin{aligned}
 re&=2\Gamma W^2,&4w^2&=r^2+e^2/\Gamma,\\
 fg&=-1-4(\theta+\Gamma/\theta)Z,&
 (f+g)^2&=16b^2 Z(1+4\theta Z),\\
 \theta s^2&=L(L+r),&
 \theta t^2&=L(L+2D)+rD .
\end{aligned}                                                    \tag{1}
\]
For W nonzero, the first two equations force r,e,D nonzero
and recover the nonidentity point
\[
 x_C=rD/W^2,\quad S_C=r/W,\quad C=(x_C,x_CS_C)=[m]R+\tau,
 \qquad S_C=y(C)/x(C),\quad m\ne0,\quad \tau=O,T_0 .
\]
Indeed D(D-r)=e^2/(4Gamma) gives x_C(x_C-S_C^2)=Gamma.
The point is not torsion, since its ordinate is nonzero.
The inverse formulas are
\[
 r=W S_C,\quad e=2\Gamma W/S_C,\quad
 w=W(x_C+\Gamma/x_C)/(2S_C),\quad D=W x_C/S_C.
\]
The remaining equations recover reference H=[h]R_1+tau_H
and moving U=[i]R_1+tau_U, Vmov=[j]R_1+tau_V with
U-Vmov=phi C, i-j=m, tau_U=tau_V. In the signed-root notation,
\[
 f=F_0(H),\quad g=F_-(H),\quad u=s+t=W F_0(U),\quad
 v=s-t=W F_0(Vmov).
\]
The chord identities, including tangencies and the two finite
reference extensions, are those of Gamma 19 and Alternate Deck.
They are independent of every later coefficient and register.

Store the five rational contact entries A,P,B,Q,F. For fixed
positive inert prime Lambda and split auxiliary prime q, put
\[
 Q=\operatorname{Nm}D,\quad \Lambda F=Q^2,\quad
 4AP=1-F^2,\quad BN_3=\kappa_B N_1N_2,\qquad
 N_i=\alpha_i A+P/\alpha_i+1,
\]
\[
 (\alpha_1,\alpha_2,\alpha_3)=(1,3,7),\quad
 \chi=q/\Lambda,\quad \kappa_B=7\chi/3,\quad
 \mu=(q\Lambda)^{-1},\quad
 \gamma=\frac{7^{10}}{1+120\cdot7^{10}} .                         \tag{2}
\]
In the nonzero-input branch the source is
\[
       a(C)=\operatorname{Nm}_{K/\mathbf Q}(S_C/x_C),\qquad
       Q=W^2/a(C),\qquad F=W^4/(\Lambda a(C)^2).                 \tag{3}
\]
The proof function a(C) is NOT a stored variable.

Put S_0=gamma A and use the linear traces
\[
 J=\operatorname{Tr}(\theta(u-f)),\quad
 M=\operatorname{Tr}(\rho\theta(u+f)),\quad
 K_c=\operatorname{Tr}(\theta(v-g)),\quad
 N=\operatorname{Tr}(\theta(g+1)).
\]
Choose an integral element r_* = r_{*,0}+rho r_{*,1} in K and
a positive integer c_* as in Section 3, and define the quadratic
polynomial
\[
 H_c=(r_0-r_{*,0})^2+c_*(r_1-r_{*,1})^2,\qquad r=r_0+\rho r_1 .
\]
Here H_c is a correction, not an elliptic point. Define
\[
 \Phi=\mu A(B+T_g)+\mu^3 H_c,\quad
 c_i=\alpha_i+1+1/(4\alpha_i),\quad
 B_*=\kappa_B c_1c_2/c_3,\quad T_*=\gamma^2/B_*,
\]
\[
 C_1=-4-\mu(B_*+T_*),\qquad C_2=-4-2\mu(B_*+T_*) .
\]
Store the five matrix entries T_g,R_g,V_g,G,Y_g and impose
\[
 BT_g=S_0^2,\quad A G+B Y_g=R_g^2,\quad
 T_g G+A Y_g=V_g^2,\quad
 M R_g=J^2+\Phi+C_1,\quad
 N V_g=K_c^2+2\Phi+\mu^3 W^2+C_2 .                            \tag{4}
\]
Use the unchanged seven-witness terminal of
[Alternate Transfer](../alternate_carrier_20261213/transfer.md):
\[
\begin{aligned}
 (p')^2&=B P',&(q')^2&=B Q',\\
 U'V'&=\mathscr H=(A-S_0)^2-2R_gV_g+G Y_g,\\
 (A+P')U'&=(A+Q')K',&
 (A-P')V'&=(A-Q')K'.
\end{aligned}                                                    \tag{5}
\]
The slots are 19 carrier, 5 contact, 5 matrix, 7 terminal:
**36** including W. There are 12+4+5+5=26 rational quadrics,
after splitting field rows in the basis 1,rho. Clear each
residual's denominators, take their squared sum, and divide
by its integer content. The sum has exact degree four:
the first field equation has a nonzero quadratic term in W,
and there is no cancellation of degree-four leading squares.
All 36 slots occur. The exact compiler below checks these facts.

At W=0 the following is an actual rational solution:
\[
 r=r_*,\ e=0,\ w=-r_*/2,\ D=0,\quad f=1,\ g=-1,\ Z=s=t=L=0,
 \quad Q=F=0,\quad A=1,\ P=1/4,\ B=B_*,\ T_g=T_* .
\]
Then H_c=0, J=2,K_c=-2,M=N=0; the two constants make
both comparison right sides zero. Set R_g,V_g,G,Y_g=0,
P',Q',p',q'=0 and K',U',V'=1-gamma. All rows hold exactly.
There is no assertion that W=0 forces the carrier to lie on
the nonzero point chart.

For W nonzero, F has odd order at Lambda. Avoiding the fixed
supports of the shifts and collision values, this rules out
F=+/-1 and every collision F=+/-(alpha_i-alpha_j)/(alpha_i+alpha_j).
Thus AP is nonzero, B is nonzero by the matrix scale row,
and N_i cannot vanish: the contact identities
\[
     4\alpha_i A N_i=(2\alpha_i A+1)^2-F^2                    \tag{6}
\]
would force a collision if one N_i vanished. This supplies every
nonvanishing needed below. In particular with
\[
 \delta=\prod_{i,\sigma=\pm1}(1+2\alpha_i A+\sigma F)
\]
we have the rational squareclass identity AB~chi delta.

## 2. Pressure at any odd determinant order

Let p be a good rational prime with gamma and gamma+/-1 units.
For AB nonzero and s_A=v_p(A), e_B=v_p(B)-s_A odd,
the terminal equations force v_p(Hscr) even or infinite.
Indeed their product gives
\[
 \mathscr H(A^2-(P')^2)=(K')^2(A^2-(Q')^2).
\]
Both P'/A and Q'/A have odd or infinite order, so the two
differences of squares have finite even order. This applies
whether the outputs are zero or nonzero. The inverse matrix
in [Center Locks](../center35_20261212/locks.md) therefore gives
\[
 v_p(R_g)>s_A+e_B/4,\qquad v_p(V_g)>s_A-e_B/4.                  \tag{7}
\]
For clarity, let Rv=v(R_g), Vv=v(V_g), and Delta=A^2-S_0^2.
If at least one output is nonzero, the inverse formulas yield
\[
 v_p(GY_g)=\min(4Rv-e_B,4Vv+e_B)+2s_A-2v_p(\Delta).
\]
The minimum is odd, by the distinct parities. If
m_0=min(Rv-s_A-e_B/4,Vv-s_A+e_B/4) is negative, this is at
most 2s_A+4m_0, strictly below 2s_A and Rv+Vv.
The terminal value then has odd order, a contradiction.
m_0=0 is impossible since e_B is odd. If both outputs are zero,
the claimed bounds are immediate. In particular both output
orders exceed L_p=s_A-|e_B|/4.

## 3. Two auxiliary locks using an inaccessible leading direction

The new correction in (4) is specifically designed to admit the
zero branch of Section 1 without allowing false nonzero inputs
near it. Fix an odd good auxiliary prime p at which the two
slots (if split), or the single inert slot, have reduced
generator of even order whose last nonzero double is T_0.
These are exactly the local conditions supplied by
[Alternate Locks §§2 and 4](../alternate_carrier_20261213/gamma_minus_locks_20261212.md).
We choose q split completely in a prescribed fixed finite
Galois field, and Lambda from the inert Chebotarev class there.

### An avoided residue for r

Every genuine nonzero C=[m]R+tau has no reduction at either
of the other geometric two-torsion points: its reduction is
in the cyclic subgroup generated by R, since tau is 0 or T_0,
and that subgroup has T_0 as its only order-two point.
Hence S_C has no zero at p, and at a pole C reduces to O or T_0.
Let L_p^* be an even positive integer divisible by the reduced
orders at all slots; fixed throughout this local argument.
The formal logarithm ell_i of [L_p^*]R in each local field is
nonzero. A nonidentity formal translate C_i' of C_i is obtained
by adding T_0 when C reduces to T_0. We have
\[
    L_p^* \log(C_i')=m\ell_i .
\]
This equality follows by multiplying by the fixed even L_p^*,
which kills the rational torsion. Formal logarithms at good
odd unramified primes are isometric, and their ratios with
z=-1/S agree with one modulo p. Translation by T_0 negates S.
Consequently at a polar S_C the leading unit of r=W S_C,
if it has order zero, is, up to sign, the leading unit of
\[
            (W/m)\,(-L_p^*/\ell_i).                            \tag{8}
\]
No requirement that L_p^* be a local unit is needed: the
logarithm identity holds in characteristic zero and division
takes place there.

At an inert p, choose r_* mod p as a nonzero element of
F_{p^2} not on the F_p-line of the normalized nonzero constant
-L_p^*/ell_1. For W having positive order, r cannot have
this residue: if S_C is integral, r reduces to zero; otherwise
an integral unit r has the leading direction (8). This
argument also handles r having negative order.

At a split p, choose r_* with both slots nonzero. If W has
positive order and both slots of r are units, then C reduces
to O or T_0 in both slots. If the two constants in (8) have
different valuations, simultaneous unit values are impossible.
If their valuations agree, the ratio of their leading
residues belongs to a set of at most two nonzero values,
because W/m is rational and the two signs are independent.
Choose the ratio of the two slot residues of r_* outside that
set. Such a choice exists for p>3. It follows that r cannot
be congruent to r_* in both slots when v_p(W)>0.
The two-component integral basis is invertible modulo these
good odd primes. Thus in either case, for W nonzero,
\[
 v_p(W)>0\quad\Longrightarrow\quad
   \min(v_p(r_0-r_{*,0}),v_p(r_1-r_{*,1}))\le0 .               \tag{9}
\]
All needed local leading units can be computed by fixed
elliptic group multiplication and the first coefficient of
the formal parameter (the logarithm is congruent relatively
to the parameter). Their definition does not depend on m.
The proof is valid at arbitrarily deep polar or unit inputs.

Choose the two residue vectors of r_* at q and Lambda by
this rule, then choose its integer coefficients by CRT.
Choose a positive integer c_* with -c_* a nonsquare unit
at both primes, also by CRT. This gives
\[
       v_p(H_c)=2\min(v_p(r_0-r_{*,0}),v_p(r_1-r_{*,1}))      \tag{10}
\]
at either prime, allowing H_c=0 with infinite valuation.
All newly chosen coefficients in H_c are integers; neither
their sizes nor numerator supports need to be removed at
ordinary good primes.

### The two-row argument

At p=q,Lambda the reference odd observations cannot be formal,
since the reduced R has even order. The moving unscaled odd
observations are likewise integral. With w_p=v_p(W) we therefore
have v_p(J),v_p(M),v_p(K_c),v_p(N)>=h_p=min(0,w_p).
At these primes v_p(mu)=-1, v_p(C_1),v_p(C_2)>=-2:
B_* has order 1 at q and -1 at Lambda, T_* has the opposite
order, and the zero constants are explicit.

Suppose that e_B in (7) were odd. The contact term
mu A(B+T_g) has exact even order
\[
             t_p=2s_A-|e_B|-1<2L_p ,
\]
where the two terms in B+T_g have different orders. Both
comparison left sides have order >h_p+L_p.

At least one of the two comparisons has a correction of
odd order <=2h_p-3:
* If w_p<=0 and v_p(H_c)<=2w_p, use the first row.
* If w_p<=0 and v_p(H_c)>2w_p, the second row has
  v_p(2H_c+W^2)=2w_p, so use the second.
* If w_p>0, (9)-(10) give v_p(H_c)<=0, and use the first.

In the chosen row the correction has strictly smaller
valuation than its squared projection (which has order
>=2h_p) and the corresponding constant (order >=-2).
Its odd order is distinct from the even order t_p of the
contact term (or twice that term, with 2 a unit). The right
side therefore has the exact minimum of those two orders,
strictly less than 2 min(h_p,L_p)<=h_p+L_p.
This contradiction proves
\[
                    v_p(AB)\equiv0\bmod2\quad(p=q,\Lambda)
                                                                    \tag{11}
\]
for every nonzero rational solution. There is deliberately
no such claim on the degenerate W=0 branch. That branch
takes r=r_*, a residue forbidden by (9) for positive-depth
nonzero inputs. This is how the correction avoids the earlier
zero-fiber perturbation obstruction.

## 4. Choosing q and Lambda by one fixed surface exception

Use precisely the fixed plane arrangement and twice-truncated
surface inequality of
[Powered Center 37, §§2–3](../powered_center37_20261213/README.md).
The affine plane coordinates are [A:F:1]. The six primary
lines, source lines F=0 and infinity, five triple points,
and the six final blowups at primary directions are independent
of both primes and of the correction coefficients. With H_s
the plane height, E_0 the sum of the last exceptional divisors,
and L_x the pullback of the strict x=0 line, we have
\[
 2K+D_s=H_{\rm pl}+L_x+2E_0,
\quad
 H_s+h_{L_x}+2h_{E_0}
 \le\sum_{p:\,v_p(D_s)=1}\log p+\epsilon H_s+C_\epsilon
                                                                    \tag{12}
\]
outside one fixed proper exceptional locus. The six auxiliary
exceptional hits cost at most h_{E_0}+O(1). Effective divisor
heights are bounded below off their supports, which all actual
nonzero tuples avoid. The other simple hits are source hits
of affine F order +/-1 or isolated ordinary primary hits
where x=A,F,G_0 are units on the affine chart.

Project the fixed proper exceptions to the plane. On each
geometric normalization of each curve of the resulting proper
closed list, adjoin the square roots of the leading coefficients
of F/G_0 at every odd order of the primary product delta and
even order of F/G_0. Include all fields of definition and
their Galois closure L, also containing K(i). Isolated points
and singular intersections off the forbidden lines have
delta a unit outside a fixed support. Choose q splitting
completely in L, with both reduction orders divisible by four
and last nonzero doubles T_0, avoiding this support and the
coefficient supports. Existence follows from the simultaneous
Kummer-translation argument in Alternate Locks §2.
For any point on that list with v_q(delta) odd and v_q(F) even,
the unique local hit has odd multiplicity at a divisor point
of odd delta order; the F order there must be even. Its leading
unit is a square by the chosen field. This is the complete
fixed-curve exclusion lemma, regardless of intersection depth.

Choose Lambda arbitrarily large from the inert Chebotarev
class of Alternate Locks §4, with (Lambda/q)=-1. The fixed
division field in that argument is unramified away from 2,3,17,
so its intersection with the q-cyclotomic field is trivial.
Thus the extra residue condition is compatible. Avoid the
fixed bad support and q, and choose r_*,c_* as in Section 3
after these choices.

By (11) and AB~chi delta, v_q(delta) and v_Lambda(delta)
are odd. At q, F=Q^2/Lambda has even order and nonsquare
leading unit, excluding the whole fixed plane list. At Lambda
its order is odd and the primary product order is odd.
As in Powered Center 37, there cannot be a simple marked
hit at Lambda: a simple source hit has even primary
multiplicity (zero on the strict source lines, two on the
exceptional divisors over the three points on F=0); an
exceptional divisor over (0,+/-1) has unit F. A simple
ordinary primary has unit F. Extra direction blowups are
over unit F as well. Hence Lambda contributes no isolated
positive count. At every other good prime F has even order,
so no isolated simple source marker occurs. The constants
in (12) can be chosen independently of Lambda. In particular
the denominators of the two zero constants are supported
only at q,Lambda and a fixed set, and the integer corrections
H_c do not add any discarded prime.

## 5. The odd-zero/odd-pole height budget

On E the function S(P)/x(P)=y(P)/x(P)^2 has divisor
\[
       (O)+(\sqrt{\Gamma},0)+(-\sqrt{\Gamma},0)-3(T_0).         \tag{13}
\]
Indeed at O its order is one from the pole orders 2,3 of x,y;
at T_0 the orders of x,y are 2,1, and at the other two
torsion points y has a simple zero and x is a unit.
Thus on the restriction-of-scalars abelian surface the
rational norm a(C) has divisor Z_c-3P_c, with Z_c the
reduced union of the three zero fibers in each direction and
P_c the one pole fiber in each direction. These unions are
SNC geometrically (disjoint fibers in each direction,
transverse at their intersections). The divisor Z_c is ample,
since the two independent elliptic directions both have
positive degree. Set S=h_{Z_c}(C), shifted by a fixed constant
to be nonnegative. By the height machine and canonical
height on the two finite torsion translates of the orbit,
\[
        1+n^2\ll S+1,\quad h_{P_c}=S/3+O(1),\quad
        h(a(C))\le S+O(1),                                  \tag{14}
\]
with n the signed free label. The last inequality follows
also by resolving the rational function: the height of its
positive divisor dominates the height of the function off
the base locus. Alternatively choose Weil presentations for
div(a) and use the pointwise upper bound for max(0,-v(a)).
All omitted algebraic values on the orbit give finitely
many labels.

Apply reduced-boundary truncated Vojta to Z_c+P_c on the
fixed abelian surface, whose canonical class is trivial.
The orbit and its torsion translates meet any proper
closed subset in only finitely many labels, by rational
simplicity and Mordell--Lang. If one uses a fixed field
splitting the geometric divisors, rational points on the
original surface are still fixed-field points and the
normalized local count is the same rational-prime count.
At good primes let j_p be the total local multiplicity of
Z_c+P_c. The difference between full and truncated counts
bounds both higher-order and simultaneous hits: each j_p>=2
pays at least one logarithm. More explicitly
\[
 \sum_{j_p\ge2}\log p\le\epsilon S+O_\epsilon(1),\qquad
 \sum_{j_p=1}\log p\ge(4/3-\epsilon)S-O_\epsilon(1),            \tag{15}
\]
after taking the initial Vojta error sufficiently small.
For the second inequality use h_{Z_c+P_c}=4S/3+O(1),
subtract the high-hit count from the truncated lower bound,
and relabel the arbitrarily small error. At fixed omitted
places the local heights of effective divisors are bounded
below, so they do not spoil the first inequality.
The finitely many exceptional labels are absorbed in the
additive constants. In particular the estimates are uniform
in Lambda; q can be omitted at fixed cost after its choice.

At an isolated simple hit of (15), v_p(a(C)) is 1 or -3,
both odd. Since a(C) is a norm, its order at the inert
Lambda is even, so Lambda is not such a hit. For all good
p counted in the simple sum (excluding the fixed support),
\[
            v_p(F)=4v_p(W)-2v_p(a(C))\equiv2\bmod4 .
\]
Thus every such prime contributes at least two logarithms
to the sum of absolute finite-prime orders of F. The
additional prime Lambda has odd order, and contributes at
least one. Put H=h(F)<=H_s and V=h(W). The rational height
bound for the sum of absolute finite-prime orders gives
\[
  2(4/3-\epsilon)S+\log\Lambda\le2H+O_\epsilon(1),\qquad
  H\ge\log\Lambda.                                           \tag{16}
\]
By (3),(14),
\[
\begin{aligned}
 4V&\le H+2h(a(C))+\log\Lambda+O(1)\\
    &\le 3H-(2/3-2\epsilon)S+O_\epsilon(1)
      \le3H+O_\epsilon(1)\qquad(\epsilon<1/3).
\end{aligned}                                                \tag{17}
\]
This is the advantage over both prior powered and single-register
sources: no isolated pole of the carrier has to be charged
at an ordinary primary with unit F.

Indeed at a simple ordinary primary off Lambda, F is a unit,
so v_p(a(C))=2v_p(W) is even. By (13) this prime cannot
be an isolated simple carrier hit. Discard only the higher
and simultaneous hits of (15), at cost epsilon S+O(1).
Every remaining prime avoids all the exceptional torsion
divisors on both slots, and W is a unit. The r,e,w,D
coordinates of (1) are integral there. The two moving
signals cannot be polar in the same slot, by the unscaled
chord identities, and the two reference signals cannot
both be polar because their underlying points differ by
the fixed nonformal [2]R (omit its fixed finite formal
support). The ordinary comparison of Gamma 19 and Center
Carrier applies verbatim with the unscaled reference:
the common contact marker in (4) has negative odd order
-|e_B|, the other terms are integral. The bounds (7)
give paired equal-depth poles in the two different slots.
Explicitly, in a row Rg M=J^2+marker+integral,
the right-hand order is min(2v(J),-|e_B|). If v(J)<=v(M),
the output is at most min(v(J),-|e_B|-v(J))<=-|e_B|/2,
contradicting (7). Thus the denominator is polar and the
projection has strictly higher order. The corresponding
statement for the second row gives two poles for each
pair; there are at most four poles by the slot exclusions.
The second denominator forces a g pole and therefore
matching v pole; the rho-weighted first denominator excludes
opposite-slot f,u poles. Each pair has equal depths,
and the linear projection has better leading order.
The signed-root/formal-logarithm identity then gives
W(2h+1)=sigma(2i+1) mod p and
W(2h-1)=sigma(2j+1) mod p with one fixed sign, since
tau_U=tau_V. Subtraction gives W congruent to n=sigma m
mod p. No quotient by a residue label is needed.

Let R_cmp be the logarithmic mass of these distinct primes.
Using (12), the charge of E_0, no simple source hits, no
isolated charge at Lambda, and (15), we obtain
\[
        R_{\rm cmp}\ge(1-\epsilon)H_s-\epsilon S-O_\epsilon(1).
                                                                    \tag{18}
\]
For a false nonzero W not equal to n, the primes divide
the numerator of W-n, so
\[
        R_{\rm cmp}\le V+\log(1+|n|)+O(1).                    \tag{19}
\]
Take epsilon=1/100 after adjusting each separate call.
Then (16) gives S<=0.76H+O(1), and (17) gives V<=0.75H+O(1).
The logarithmic label term is <=0.01H_s+O(1) by (14).
Consequently (18)-(19) imply
\[
              (0.98-0.0076-0.75)H_s\le O(1),
              \qquad 0.2224H_s\le O(1).                      \tag{20}
\]
The constants are independent of Lambda and of r_*,c_*.
Sufficiently large eligible Lambda, chosen as in Section 4,
is impossible for any false nonzero input by H>=log Lambda.
Thus W=n is integral. This proof uses only the plane and
carrier surfaces and their fixed-field Vojta inequalities,
not a moving-family or product-of-surfaces conjecture.

## 6. Ordered rational realization for every integer

For nonzero integer W use C=[W]R, tau=O and choose the
unscaled reference and moving points with equal moving
torsion signs and difference [W]R_1. Fix C, hence r,e,w,D,
Q,F and H_c, before choosing a prime packet. The roots
r_{i,+/-}=(-1+/-F)/(2alpha_i) are distinct and nonzero.
Choose a numerator root r_0 of N_1 and take the same
five-position substitution as in
[Alternate Locks §6](../alternate_carrier_20261213/gamma_minus_locks_20261212.md):
\[
       A=r_0+\frac{7}{\chi\prod_{j\ne0}(r_0-r_j)}
                      \frac{w_0^2}{N_0}.
\]
After the usual square denominator dilation, the five
linear forms in N_0,w_0^2 give the retained ordered Sun
packet. This yields AB squareclass 7 times five distinct
positive primes p_i, all 1 mod8 with the required odd
annihilators. All input-specific supports can be avoided,
including all coordinates of the center and the new
coefficients. The exact identity (6) and the pivot
calculation are unchanged. At these selected primes A
is a unit and B has order +1 or -1.

The signed index congruences of the alternate integer-lift
proof apply with the reference scale equal to 1:
choose the two odd annihilator orientations, the reference
index with the appropriate deeper slot, and
2i+1 congruent to W(2h+1) at the requisite odd moduli.
Then 2(i-W)+1 has the corresponding second congruence.
These make J,K_c integral and the two denominator orders
equal to minus the two formal depths, giving the original
output orders and terminal square unit at each selected prime.
Every additional term in (4) is integral at these places.
The integer lifts in the cited proof work for both signs
and parities of W; no half-integer label is imposed.

At 2,7,infinity the packet makes A tend to its fixed nonzero
pivot root and B tend to zero. The new correction terms
are fixed for this input and independent of the reference
and moving labels. The leading comparison terms are
therefore mu A T_g and 2 mu A T_g, with the same asymptotic
as in Alternate Locks §6. The unscaled N=Tr(theta(g+1))
has the same simple zero at the reference identity in the
real component, and the first two 7-adic Taylor coefficient
vectors are independent because the two logarithm depths
of [4]R_1 are 1 and 2. Taking lambda=1 in that prepared
argument leaves every nonzero denominator choice and
relative asymptotic unchanged. Consequently the required
open choices of reference and moving labels exist
simultaneously by the packet and real density. They make
Hscr positive, a nonzero square at 2 and 7, and square
units at the five selected primes. The exact matrix norm
identity of Center 35,
\[
 (A-S_0)^2\mathscr H=
 ((A-S_0)^2-R_g V_g)^2-AB(Y_g+S_0G/B)^2 ,
\]
then gives the reciprocal local conditions. The retained
Bhargava--Burungale v2 Theorem 2.3 gives the two rational
terminal parameters and the other five rational entries
exactly as in Center 35 §4. This is a genuine global
rational lift, not a local-global assertion for a smaller
unverified fiber. The rational tuple in Section 1 gives
zero without using that theorem. All integers are covered.

## 7. Specified coefficient procedure and scope

As in Powered Center 37 §6 use the supplied explicit
fixed-field Vojta statement, whose theorem body is sorry,
with the effective atlas and metric operations in
[Compact audit](../../../docs/audits/compact_quartics_20261212/effective.md).
All geometry and height calculations in (12)-(20) are on
fixed surfaces before either prime is chosen. If a carrier
exception is not geometrically rationally defined, rational
points lie in its finite intersections with conjugates.
A rationally defined curve on the rationally simple abelian
surface has normalization of genus >=2 (no rational curves,
and a genus-one map would give a rational elliptic subvariety).
Thus explicit curve Vojta bounds the rational points of
each fixed proper carrier exception by an effective finite
list, by bounded-height enumeration and finite exceptional
schemes. This computes uniform additive constants after
choosing the tolerances in (20); no effective Mordell--Lang
oracle is required. The height comparison of (14) is
computable from fixed divisors and the positive canonical
height of the generator, using the prior procedures.

Determine the splitting field of the plane exceptions, then
find the first eligible q by finite tests. Add its fixed
logarithmic charge. Compute a rational upper bound for
the right side of (20), hence for H_s of false solutions.
Choose the first eligible inert Lambda with the prescribed
nonsquare character at q above an integer exponential of
that cutoff. Termination follows from Chebotarev and the
disjoint ramification argument. Finally compute r_* by the
local leading-direction tests and CRT, and choose c_* by
CRT. Neither choice changes any earlier height constants
since both are integral and create no new bad support.
Use the coefficient formulas (2),(4), clear row denominators,
square and add, and divide content. This specifies a
defining polynomial conditional on the explicit assumptions,
without numerical execution of the large-prime threshold.

The proof uses the independent Astra 6.3 unscaled gamma
carrier, the Conics agent's group, packet and local real
preparation, the previous fixed-curve leading-unit lemma,
and the powered surface argument. The new contributions
are (13)-(17) and the two-row avoided-leading-direction
correction (8)-(11) with its explicit zero branch. Independent
mathematical review is requested. The source and terminal
arithmetic theorems remain retained inputs; the exact compiler
and finite profiles do not establish those theorems or the
conjectural Vojta assertions. No lower bound on possible
variable counts is implied, nor a saving on the unrestricted
or sextic record.
