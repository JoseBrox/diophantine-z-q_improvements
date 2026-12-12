# Inert locks for fixed graphs

**12 December 2026.** This note uses the chart and gate of the
[main proof](README.md). Its fixed auxiliary primes exclude the
exceptional graphs of the [cover reduction](exceptional-covers.md)
and [rational curve sieve](first-curve-sieve.md). Write R for
\(R_g\) in the following gate rows.
\[
  (L_r+\kappa)R=J^2+a(\Delta+\delta_0),\quad
  EU=K_c^2+P+JL_r,\qquad
  V=C^2+PU+aB+\varepsilon R^2+\zeta RT+\chi_M M^2 .
\]
Here \(E=(57w\Lambda)^{-1}+\xi a+\operatorname{Tr}(\gamma(\nu^2x_0-\mu^2x_1))\).
The constants can be chosen together with the other local conditions
in the [coefficient prescription](coefficients.md).

Suppose that, for a finite set of rational maps defined *before* the
auxiliary multiplier w is selected, all remaining exceptional tuples
lie on one of the graphs
\[
 [M:N:G]=\varphi(v),\qquad
       v=57w\Lambda m^2 t_*([2m]R_{\rm ell}),\qquad
       F=N/G .
\]
Here \(R_{\rm ell}\) is the generator on the original elliptic curve. We assume
the image is contained in none of the seven marked lines or L, and the
pullback of F has an odd order at 0. Rational maps over a fixed number
field are allowed. A map which is not rational over the rationals
takes rational values at only finitely many rational arguments, by
intersection with a distinct conjugate. Such fixed arguments arising
in the height argument are separately excluded. This note treats
only maps over the rationals.

We can simultaneously rule out every graph. Three new primes suffice.
At a prime used for one graph, no conditions on the tuple at either
other new prime are needed. Consequently a graph need only be
classified once by its value at 0.

## 1. Common choices

Choose fresh sufficiently large primes q with
\[
        q\equiv3\pmod8,\qquad (q/7)=1.
\]
These exist by the prime number theorem in arithmetic progressions.
They are inert in K. We have \((7/q)=-1,(-14/q)=-1\).
Choose them off the bad reduction and coefficient supports of all the
graphs, all the line incidences, and the fixed elliptic data. Only
finitely many primes are excluded. Use a power \(q^n\) in w, with n
positive, even and sufficiently large. These factors are rational squares, so multiplying w by
them preserves every prescribed squareclass. The other prime factors
of w need not be squares. At q the valuation of the coefficient of
\(t_*X^2\) in F is n. The distinct prime \(\Lambda\) is a unit.

Both E and \(E_1\) over the residue field of order \(q^2\) have
Frobenius equal to \([q]\). In fact \(y^2=x^3-x\) has trace zero over
the field of order q by pairing x with \(-x\) and using that \(-1\)
is nonsquare there. Frobenius squared is therefore \([-q]\).
The twist by \(d_0\) reverses this sign since its norm 7 is nonsquare,
and the isogeny over the same residue field gives the identity on the
other curve. Hence the groups have exponent dividing \(q-1\). In
particular \([2]R_{\rm ell}\) has odd reduction order and its nontrivial
multiples cannot reduce to a nonzero two-torsion point. At each m the
valuation of the trace equals that of the slot abscissa of
\([2m]R_{\rm ell}\). Indeed that abscissa is a square. A leading
nonzero residue with zero weighted trace would be a rational residue
times \(\rho d_0\), of nonsquare norm up to squares. Thus the
valuation is even and nonpositive. If this point is formal, the
formal logarithm gives abscissa order
\(-2c_q-2v_q(m)\), with \(c_q\) the fixed depth of the point
corresponding to its exact reduction order. It follows that
\[
       z=v_q(v)\ge n-2c_q,\qquad z\equiv0\pmod2 .
\]
Choose \(n>10c_q+100\). Good reduction of all leading coefficients
at zero ensures that every required order of a rational function of
v is exactly its order at 0 times z. In particular
\(\sigma=\min(v_q F,0)\) and all orders of the normalized plane
forms are even. This assertion includes poles.

Write \(b=-v_q(G_{\rm prim})\le\sigma\) in a primitive frame along
the graph. Thus b is even. Each affine plane form obtained by
dividing by G has order at least b, with equality unless its line
contains \(\varphi(0)\). In particular at the pencil origin all the
other marked lines and L have order b. Use \(\kappa_L\) a unit.
The fixed line \(S=cB+\lambda M\) avoids all crossings of the
seven marked lines and its intersections with L avoid N and G.
These are generic conditions independent of the exceptional graphs.
Take the fresh primes after fixing these lines, at good reduction
for the incidences. Then \(v_q(S)=b\) except at graph values at
0 on S, treated separately in Section 5.

Use the notation
\[
 b_B=v_q B,\quad A=v_q a,\quad p=v_q P=2b-A,
 \quad r=v_q R,\quad s=v_q V,\quad j=v_q J,
 \quad c_0=v_q C,\quad k=v_q K_c .
\]
The letter d denotes the greatest reference depth, as in the [main proof](README.md).
All valuations at zero are infinite. Require
\(\xi,\chi_M,\zeta,\varepsilon\) to be units at q with
\(-\varepsilon\) nonsquare. In the applications below A is odd.
When \(b_B=b\), put \(D=A-b\). The determinant identity of the [main proof](README.md)
gives
\[
            r>b+D/4,\qquad s>b-D/4.                         \tag{1}
\]
When \(b_B>b\), both \(B\pm S\) have order b and
\(v_q(S/a)\) is odd. The same norm identity gives instead
\[
 2\min(2b,r+s) <
        A+b_B-2b+2\min(2s,2r+b-A)                            \tag{2}
\]
unless both R and V vanish. This follows by the opposite parities
and the odd valuation of \(aB\), exactly as in the [main proof](README.md).

Choose the reference and moving coefficients as follows. There is
a fixed direction \(w_q\) for nonzero leading formal slopes on the
global subgroup, by the logarithm argument in the [main proof](README.md). Take
\(\nu=i\mu\) modulo q, where \(i^2=-1\) in the quadratic residue
field. Choose \(\mu\) so that both traces of
\(\mu w_q,\nu w_q\), and the trace of \((\mu w_q)^2\), are
nonzero. This is possible for large q by avoiding finitely many
proper linear or quadratic conditions. Also take the trace
coefficient of \(L_r\) nonzero on the direction \(w_q\).
Then \(v_q(\Delta+\delta_0)=-2d\) and
\(v_q(L_r+\kappa)=-d\) for \(d>0\) and integral shifts.

For \(d=0\), both trace expressions can be kept units by fixed
integral shifts. In the subgroup generated by \(R_1\) and the
two-torsion generator, the involution \(H\mapsto R_1-H\)
preserves W. The subgroup has size at most \(2(q-1)\). If the
order of \(R_1\) is even the involution has no fixed points,
by writing out the label in the cyclic group with or without the
independent element of order two. If the order is odd the subgroup
has size at most \(q-1\). Thus there are strictly fewer than q
possible finite W values. The slope at coincident points is
understood by the tangent formula, and only the excluded origin
and step have a pole. Since \(\nu^2=-\mu^2\) and
\(x_0+x_1=W^2-a_0\), the residue of \(\Delta\) is a function of W
alone. Choose \(\delta_0,\kappa\) avoiding the corresponding
residue lists. In every case
\[
              r=\min(2j,A-2d)+d,                            \tag{3}
\]
which is finite, by parity. For the weighted trace in E take the
same \(\gamma\) as in the [main proof](README.md). Its order is exactly \(-2d\) when
\(d>0\) by the anisotropy there, and at least zero otherwise.

Finally the dual-isogeny depth estimates and the even valuation of
the trace give
\[
 v_q(a_s),v_q(z_s)\ge b-n,\quad v_q(r_s)\ge (b-n)/2,
 \quad v_q(X)\ge (b-n)/2 .
\]
Indeed the scaled signed half-depth formula gives both bounds from
the known valuation of \(t_*\) and \(F=57w\Lambda t_* X^2\).
The moving projection of the [main proof](README.md) therefore gives
\[
             c_0,k\ge\min((b-n)/2,-d,j).                    \tag{4}
\]
If \(d>(n-b)/2\) and \(j>-d\), at least one of \(c_0,k\)
equals \(-d\). Otherwise the moving slope agrees with W to better
order than \(-d\), forcing an exact polar term of order \(-d\)
in J, by the fixed leading direction just chosen.

## 2. Values off the primary lines, L and S

Use one new prime to handle every such graph. Allow \(\varphi(0)\)
on M or at the pencil origin. Take the valuation of \(\kappa_a\)
to be \(-2n-1\). Then \(b_B=b,\ D\le-2n-1\), and
\(v_q(T)\ge b\). The upper bound \(r\le A-d\) in (3) is
strictly below the lower bound in (1), a contradiction.

## 3. Values on a primary line

Use another new prime for these graphs with
\(v_q(\kappa_a)=2n+1\). Now \(b_B=b,\ D>2n\),
\(v_q T\ge b\), \(v_q M=b\). Equations (1) and (3) imply
\[
 d<3D/4,\qquad 2j>b-D/2>p .
\]
If \(2d<-p\), (4) gives \(2c_0,2k>p\).
The U numerator has exact order p since also \(j-d>p\).
Thus E is nonzero. Its order e is greater than p because
\(-n,A,-2d>p\), and it is not \(-2D\) because
\(-n,-2d>-2D\) while A is odd. It follows that
\[
           v_q(PU)=2p-e<p,\qquad 2p-e\ne2b .
\]
All the other terms of V, apart from the square, have order
strictly above \(2b\), except \(\chi_M M^2\) which has order
exactly \(2b\). Their minimum with PU is strictly below p and
is unique. This contradicts (1).

If \(2d>-p\), then \(b>-D/2\), \(v_q E=-2d\),
and \(j>p/2>-d\). Now (4) bounds both compared coordinates
below by \(-d\) in valuation, with equality for at least one.
The numerator for U has order at least \(-2d\), with equality
if \(k=-d\). If \(c_0=-d\), its square of order below p
dominates in V. Otherwise \(v_q(PU)=p\), odd, cannot cancel the
square. Indeed every added term and \(aB\) then has order above
p, since \(2b>p\). This contradicts (1). The equality case
\(2d=-p\) is excluded by parity.

## 4. Values on L

Use the last new prime with \(v_q(\kappa_a)=-2n-1\).
The value at 0 lies off all five contact lines by genericity.
For a positive even t one has
\[
 b_B=b+t,\quad v_q T=b-t,\qquad A=b-2t-2n-1,
 \quad p=b+2t+2n+1.
\]
Here \(e=v_q E=\min(A,-2d)\) by parity and \(A<-n\).
By (3), \(r\le A-d<b-t\) and also \(2r\le2j+A\)
by averaging the two upper bounds in (3).
In particular
\[
   2r<\min(b-n,-2d,2j,p) .
\]
By (4) and \(j-d\ge\min(2j,-2d)\), every term of the U
numerator has order above \(2r\), hence so does PU as \(p>e\).
In V all of \(aB,\zeta RT,\chi_M M^2\) have order above
\(2r\). The nonsquare \(-\varepsilon\) now gives
\(s=\min(2c_0,2r)\le2r\). Consequently (2) implies
\[
            2(r-s)<A+b_B-2b=-t-2n-1,
\]
contradicting \(r-s\ge-r>0\).

## 5. Values on S

The same new prime as in Section 4 suffices in this case too. Use
\(A=b-2n-1\), \(b_B=b\), \(v_q T=b\) and
\(v_q S=b+t\) with t positive even or infinite. The valuation of P in this
case is \(p=b+2t+2n+1\). Equation (3) and the inequalities of
Section 4 still give \(r\le A-d<b\),
\(v_q(PU)>2r\) and \(s\le 2r\), since the RT term has order
\(r+b>2r\). In place of (2) both \(B\pm S\) have order b
and the determinant norm gives
\[
 2\min(2b,r+s)< A-b+2\min(2s,2r+t+b-A).
\]
If S vanishes identically, then P vanishes, and the same inequality
applies because V was just shown to be nonzero. This would imply \(2(r-s)<A-b<0\), again impossible.

The added prime factors, including their valuations and all the
coefficient choices, are fixed before the variable prime \(\Lambda\).
These square factors leave all earlier squareclasses unchanged.
The [main proof](README.md) keeps the same number of variables and
the same degrees.
