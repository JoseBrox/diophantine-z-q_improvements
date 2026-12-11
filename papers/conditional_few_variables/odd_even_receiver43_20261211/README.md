# A 43-variable quartic: odd/even paired receiver without a stored contact inverse

**Theorem (conditional on Alpöge's and the retained inputs).** Under the
arithmetic hypotheses of the [44-variable direct-product quartic](../ramified_counting44_20261210/README.md),
there is an integer polynomial of exact degree four in **43 total rational
variables** defining the literal integers. The same relative specified-anchor
recipe as in that proof applies. No numerical defining specialization is
evaluated here.

The improvement changes the carrier/comparison/pole core rather than the
contact geometry. It uses two linear reciprocal terms with different
valuation parity, and a fixed-good-prime squareclass obstruction to exclude
the zero-contact fiber. In particular it does not presume rational points
on a one-parameter pole slice.

## 1. Retained physical chart and contact

Use the parent [50-variable joint chart](../../../computation/linear_reciprocal50_20261127/README.md)
and the 44 proof with the same fixed two split quartics. Put
\(K=\mathbf Q(\rho),\rho^2=2\), \(a=1+\rho,\ b=4-2\rho\),
\(\delta=a-b^2,\ D=a\delta=11-6\rho\). Write
\(E:y^2=x^3-Dx\), \(R_0=(a,ab)\).
Retain exactly the reference and joint chart field coordinates
\(S,T,A,s,t,Y,Z,h,d\). With
\[
B_r=A+S+T,\quad E_r=-A-T-b,\quad V_r=S+A+b,\quad
p=h+s+t,\quad X_2=X^2
\]
the retained reference and joint rows are
\[
AB_r=a,\quad E_r V_r=\delta,\quad
Ad=pY,\quad B_rd=hZ,\quad
\delta(B_rY+AZ)=(s-t)h-t^2,\quad
X_2^2=d(s-t)-\delta YZ .
\]
They recover the parent's genuine points \(H,H-R_0,U,V\) for \(X\ne0\),
independently of every contact and detector coordinate.
Here \(s=XS_U,t=XS_V,S=S_H,T=S_{H-R_0}\) with \(S_Q=y(Q)/x(Q)\);
\(Y=AX^2/x(U),Z=B_rX^2/x(V)\). All four abscissae are nonzero.
The scaled trace of the difference point is \(2\operatorname{Re}(hp)\).
We use the same zero-input witness as the parent, not a purported
parametrization of all zero-input tuples.

Set
\[
C=s-S,\quad I=t-T,\quad
J=E_rY/D=X^2 f(H)f(U),\quad K'=E_rZ/D=X^2 f(H-R_0)f(V),
\quad f(Q)=1/x(Q).
\]
These expressions have coordinate degree at most two and are not additional
coordinates.

The contact block is exactly the five-coordinate direct-product block
of the 44 proof. It sets \(u=A_{\rm ct}(x)B_{\rm ct}(y)\), with the
same centre and height row. There is NO stored inverse \(c\); whenever
\(u\ne0\) the notation \(c=1/u\) is used only in the proof.
All fixed coefficient choices, moving-anchor geometry and height estimates
of the 44 proof remain unchanged, except enlarging the fixed bad-prime
set by 3. This changes their additive constants, not any strict leading
height margin. The 44 proof's coefficient-selection order therefore applies.

## 2. A new eight-coordinate field receiver

In place of the old field registers \(L,P,Q,W_s\), store four field
registers \(L,P,Q,W_s\) with the following DIFFERENT equations:
\[
 uP=C^2,\qquad uQ=\overline I^{\,2},\qquad
 L=J+P^2,\qquad
 uW_s=u^2+uL+3\overline{K'}+Q^2.                 \tag{1}
\]
Every displayed residual is quadratic in the actual field components and
the rational scalar \(u\); clear only fixed coefficient denominators.
There is no equation multiplying three stored coordinates.

**Zero-contact guard.** If \(X\ne0\), the retained joint chart is already
a genuine point chart. At the prime of \(K\) above 3 the curve has good
reduction, the extension is unramified, and every nonzero point
abscissa has even valuation: negative valuations are even by the
Weierstrass equation, and for positive valuations the \(-Dx\) term
has strictly smaller valuation than \(x^3\), since \(D\) is a unit.
Thus \(v_3(\overline{K'})\) is even (including the factor \(X^2\)).
If \(u=0\), the last row of (1) would require
\(Q^2=-3\overline{K'}\). The right side is nonzero and has odd valuation,
impossible in \(K\). Consequently \(u\ne0\) for every nonzero-input
rational solution, without an inverse register or an inequality.
This is the only use of 3 instead of a generic unit coefficient.
At every consumed prime 3 is excluded.

On this guarded domain define
\[
W=1+c^3C^4+c^4\overline I^{\,4}+cJ+3c^2\overline{K'},\qquad W_s=uW .
\tag{2}
\]
Equation (1) is precisely (2), and determines its four field witnesses
uniquely from the physical chart and nonzero contact.

## 3. Local soundness of the odd/even paired receiver

At a good consumed odd prime write \(v(c)=-\mu\) with \(\mu>0\) odd.
For a unit input \(X\), in any slot the four nonconstant terms of (2)
have valuations
\[
 -3\mu+4v(C),\quad -4\mu+4v(\bar I),\quad
 -\mu+v(J),\quad -2\mu+v(\overline{K'}).
\]
The first and third are odd, the second and fourth even.
Only two finite equalities are possible, each within its own pair.
A tie in the first pair implies \(v(J)\equiv2\pmod4\); a tie in the
second implies \(v(\overline{K'})\equiv2\pmod4\).
The parent unit-input elliptic lemma gives
\(4v(C)\le-|v(J)|-2\) in the first case, and
\(4v(\bar I)\le-|v(\overline{K'})|-2\) in the second.
In either case the slope term is STRICTLY smaller than the reciprocal
term (its exponent of \(c\) is larger by 2). Thus neither equality
can occur. Zero errors can be omitted. Every negative minimum is unique,
including in the sum with the constant 1.

A successful slot with \(v(W)>-\mu/2\) therefore satisfies
\[
v(C)>5\mu/8,\quad v(\bar I)>7\mu/8,\quad
v(J)>\mu/2,\quad v(\overline{K'})>3\mu/2 .
\tag{3}
\]
The parent lemma puts both points in each pair in the formal group,
at the same positive depth. The comparison errors have positive integral
valuation. Dividing by the formal slopes and using the parent
relative formal-logarithm estimate gives precision at least \(p^2\)
for each quotient. Multiply by the respective integer reference
labels and subtract, without division by an index divisible by \(p\),
as in the 50 proof. This gives
\(X-m\in p^2\mathbf Z_p\), where \(m\) is the integer free label of
\(U-V\). The opposite-slot reference formality excludes inert
consumed primes when the input is a unit. The height proof requires
no assertion at nonunit-input primes.

## 4. Quadratic pole with the inverse removed

Retain the scalar norm residual with \(D_s\):
\[
 D_s\operatorname{Tr}W_s=\operatorname{Nm}(W_s-u).
\tag{4}
\]
For \(u\ne0\), this is \(D_g\operatorname{Tr}W=\operatorname{Nm}(W-1)\)
with \(D_s=uD_g\); the trace cannot vanish because the norm is
a field norm and \(W=1\) has nonzero trace.

Replace the old scalar normalizer \(t_0\) by a single scalar \(T_p\)
and use the quadratic row
\[
 (T_p-u)(u+D_s)=u .                              \tag{5}
\]
For \(u\ne0\), this says exactly
\(T_p=ut_0,\ t_0=1+1/(u+D_s)=1+c/(1+D_g)\).
No division is used at \(u=0\), which is already excluded when
soundness is required for \(X\ne0\).

Keep the seven original projective pole coordinates
\(P_0,Q_0,p_0,q_0,L_0,U_0,V_0\), now with the inputs \(R=7u,T_p\):
\[
 p_0^2=7uP_0,\quad q_0^2=7uQ_0,\quad
 L_0=1-P_0Q_0,\quad U_0V_0=T_p^2-7u,\quad
 (L_0+P_0-Q_0)U_0=(L_0-P_0+Q_0)V_0.             \tag{6}
\]
This is the original projective pole from the 44 system, with
\(7u\) instead of \(7c\) and \(T_p\) instead of \(t_0\).
Every row remains quadratic. Here is a direct local check, including
the zero-scale case. At a consumed good prime, \(v(u)=\mu>0\) odd
and \(p\ne7\). Each \(P_0,Q_0\) is either zero or has odd valuation,
so each of \(1\pm P_0,1\pm Q_0\) is nonzero and its two sign variants
have equal valuation. Their total product
\[
 (L_0+P_0-Q_0)(L_0-P_0+Q_0)=(1-P_0^2)(1-Q_0^2)
\]
has even valuation. By the last two rows the product times
\(T_p^2-7u\) is a square. If \(v(T_p)>\mu/2\), including \(T_p=0\),
the latter factor has odd valuation \(\mu\), a contradiction.
Equality is impossible. Hence \(v(T_p)<\mu/2\).
Equation (5) gives \(v(u+D_s)=\mu-v(T_p)>\mu/2\),
so \(v(D_g)>-\mu/2\). The original norm argument in the
50 proof now provides a slot with \(v(W)>-\mu/2\):
if both slots were poles of valuation at most \(-\mu/2\),
the norm numerator would have their sum as valuation and the
trace denominator at least their minimum. The quotient would
have valuation at most their maximum, a contradiction.
This includes the repeated inert valuation.

The 44 proof's uniform contact lower bounds, finite exceptional-curve
treatment and comparison upper bound apply to (3). For sufficiently
large fixed coefficients any nonzero rational input is the integer \(m\).
The inverse deletion has not altered the height row or any geometric
exceptional family.

## 5. Ordered global rational witnesses

For a nonzero integer \(n\), use the parent's canonical points
\(U=[n]H,V=[n](H-R_0)\), and difference \([n]R_0\).
Use the same direct-product eight-prime packet, excluding 3 and the
fixed-for-\(n\) bad primes as permitted by the supplier. At selected
primes \(v(c)=-1\); the passing errors have depth at least 3 and
both passing reciprocal products depth at least 4. Every nonconstant
term of (2) has positive valuation there. Thus \(W=1\bmod p\)
in the passing slot. In the other slot the two reciprocal products
are units after the usual avoidance of the fixed nonzero points
\(R_0,[n]R_0\); the \(3c^2\bar K'\) term is a pole. Section 3
prevents cancellation of any negative minimum in that slot.
Hence the trace/norm quotient has \(v(D_g)>0\) and \(v(t_0)=-1\)
at each selected prime.

At the fixed prepared places and over the reals the raw point tests
stay bounded and \(c\to0\), so \(W\to1,D_g\to0,t_0\to1\).
All other good primes have even contact depth in the direct-product
prime packet. Therefore the physical scalar
\[
 b_{\rm pole}=7u/T_p^2=7c/t_0^2
\]
has the parent's square reduced denominator, real \(0<b_{\rm pole}<1\),
and deep dyadic class seven. The original rational BB pole theorem,
on this actual scalar, supplies the same projective witnesses at
inputs \(7c,t_0\); multiply \(p_0,q_0,U_0,V_0\) by \(u\), leave
\(P_0,Q_0,L_0\) unchanged, and (6) holds at inputs \(7u,T_p\).
This is an invertible rational scaling, not an assumed new rational
point on a slice. Equations (1),(4),(5) have their indicated
rational values. For zero input the canonical old point chart has
all four tests zero, so \(P=Q=L=0,W=1,D_g=0\), and the identical
prepared contact and pole argument applies.

## 6. Exact width and degree

Relative to the 44 circuit, keep the 18 rational point components,
input and input square, eight field-receiver components, one
normalizer, seven pole witnesses, one norm scalar, one contact
product, and five contact coordinates. Delete just the stored
inverse \(c\) and its unit row. No selector or new inverse is present:
\[
 1+18+1+8+1+7+1+1+5=43.
\]
There are 33 quadratic residuals. The only occurrence of the literal
input is \(X^2-X_2\), so the integral sum of squares has exact degree
four and content one. The coefficient selection and effectivity
qualification of the parent are inherited, not newly verified by
finite arithmetic. In particular the 43 bound is relative to all
of the 44 proof's retained inputs, with its dimension-five Vojta
budget unless the separate dimension-four transfer is independently
established.

The coefficient recipe and checker in this package retain the pinned
47-coordinate row table for the unchanged carrier and use the exact
direct-product height/contact rows of the 44 proof. The new row
table is obtained by the displayed field equations and fixed
coefficient clearing. This is a new complete conditional width
reduction, not a claim of 38, 36, or fewer than eleven unrestricted
variables.
