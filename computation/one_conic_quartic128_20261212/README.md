# A quartic family in 128 rational variables

For each sufficiently large **fixed even** \(N\), set \(C=193^N\).
Add the squares of the 109 [stored rows](system.json). The resulting
integer polynomial has degree four and 128 rational variables, including
the literal first input \(X\). Its projection is exactly \(\mathbb Z\),
under the arithmetic inputs of the
[129-variable family](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206/README.md).
The threshold remains ineffective. The [expanded member](expanded-fixture.txt)
at \(N=20\) is a coefficient fixture, with no claim that 20 exceeds the
threshold. The changes require no additional conjecture.

The Astra 6.3 source agent developed this reparametrization. The lead checked the projection against the two pinned one-conic papers and the parent table. The [independent audit](audit.md) also checks the exceptional reference points at both places over 193. The underlying elliptic, trace-height, modular, Gaussian prime-pattern and native-pole inputs remain external.

## Quadratic changes

Use the [pinned 129-coordinate input table](../sextic_family94_20261212/parent-system.json). Keep its
positive rational \(F\), \(J=1/F\), common cover coordinate \(w\),
two roots \(d_0,d_1\), shift and scalar selector
\[
 F(t_1-t_0+17)=-6(A+F+J)^2,\qquad
 F(1-\ell)=(d_0+d_1)^2 .
\]
Write \(a=25/16,\ b=9/16\). Replace the old register for \(w^2\)
by the raw weight \(c\), paired with its existing reciprocal \(u\).
Repurpose the previous separator register Hsel for \(M_0=Fw(w-1)\).
Here \(M_0\) denotes a field-independent scalar, unrelated to an ordinary
contact radical. Put \(L=w-b-M_0\), an affine expression. Divide
\[
 (w-a)^2(w-b)=q(w)w(w-1)+r(w),\qquad \deg q,\deg r\le 1.
\]
Use the rows
\[
 cu=1,\quad JM_0=w(w-1),\quad cM_0=q(w)M_0+Fr(w),
 \qquad uc_o=L^2,\quad uc_s=\ell^2 .
\]
The guard on \(c_o\) stays. Since \(F\ne0\), the two equations with
\(M_0\) imply \(c w(w-1)=(w-a)^2(w-b)\). Thus \(w\ne0,1\), and
\(w\ne a,b\) since \(c\ne0\). In particular
\[
 c=\frac{(w-a)^2(w-b)}{w(w-1)},\qquad
 L=(w-b)(1-H_o),\quad H_o=\frac{Fw(w-1)}{w-b}.
\]
The inherited fact that \(v_{193}(F)\) is odd at every rational input
gives \(\ell\ne0\) even if either contact is exact. Consequently
\(c_s=c\ell^2\ne0\) and its inverse register can be omitted.

Use the physical quantities
\[
 f=1/x(H),\quad V=C^{-2} x(H)/x(Q_z),\quad
 T=337^2 x(Q_z)/x(Q_m).
\]
For \(i=m,z\) let \(h_i,s_i,t_i\) denote the three secant parameters
of the point chart, with \(x(Q_i)=h_i(h_i+s_i+t_i)\). Store
\[
 P_m=x(Q_m),\quad P_z=x(Q_z)/\ell,\quad
 V'=\ell V,\quad T'=c\ell T
\]
in the pairs pT, pZ, Zratio, Tscaled, respectively. Their field
equations are
\[
 P_m=h_m(h_m+s_m+t_m),\quad
 \ell P_z=h_z(h_z+s_z+t_z),\quad
 C^2P_z V'=x(H),\quad P_m T'=337^2 c_s P_z.
\]
Here \(x(H)=S_H^2+(11-6\sqrt2)f\) is a quadratic expression. These
rows successively force \(P_z,P_m\ne0\) on the recovered reference
chart. In the aggregate \(A\) use \(\ell P_z\) in place of its previous
abscissa. This leaves the physical aggregate unchanged.

Let \(O\) be the original three ordinary field factors multiplied
together, evaluated at \(c_o\). Keep the stored pair \(O/c_o^2\).
Use Sshort and Psi for the two field values \(D_s,\Psi\) defined by
\[
 D_s=cf^2+(V')^2+(T')^2,\qquad
 u\Psi=(O/c_o^2)(u+D_s).
\]
The square \(f^2\) is already stored. These are quadratic rows, and
\[
 \Psi=OS/c_o^2,\qquad
 S=1+c^2 f^2+c\ell^2 V^2+c^3\ell^2 T^2.
\]
The first squared term uses the raw weight, and the two quotient terms contain the selector. The norm, trace and native pole equations
remain unchanged. The two reciprocals and the quadratic polynomial
division together allow deleting one rational coordinate. Precisely
98 rows remain unchanged, 12 old rows are replaced by 11, and
\(129-2+1=128\) coordinates remain.

## Arbitrary rational solutions

We use the
[one-conic arithmetic and valuation proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic_20261206/README.md)
with the 129-variable shift and selector. In particular at any
consumed prime, including the anchor 193, \(\delta=v_p(u)>0\) is odd.
This depends only on the two conic equations, the shift, the exclusion
of contact collisions and the parity of \(v_p(F)\). These were preserved,
including the exact-contact cases. At an ordinary prime \(w\) belongs
to a disk about 0 or 1 or has an odd-order pole. Hence \(v_p(w-b)\le0\).
The old proof gives \(v_p(1-H_o)\le0\), including at overlaps with
a scalar prime. Therefore \(v_p(c_o)\le-\delta\) still holds.
At scalar primes the two distinct valuation parities of \(F\) and
\((d_0+d_1)^2\) give \(h=v_p(\ell)\le0\).

At a good unramified prime of either odd sign of \(\delta\), all the
finite nonzero elliptic abscissae have even valuation. In either
slot the nonconstant terms of \(S\) have valuation classes
\[
       -2\delta,\qquad -\delta+2h,\qquad -3\delta+2h
           \pmod 4.
\]
These are the three different nonzero classes for **every** integer
\(h\). This gives \(v(S)\le0\) and a unit always reduces to one. The
ordinary factors retain these same two conclusions from their original
residue argument, since \(v(c_o)\) has the parity of \(v(c)\). Thus
the product cannot vanish at 193. The same reference-chart recovery
applies here as in the parent. On the finitely many exceptional reference
strata the reference reciprocal is a 193-unit at both slots, so the
strict positive depth deduced below excludes them before the reference
index is used.

The norm link gives \(s=u+\Theta\) for
\(\Theta=\operatorname{Tr}(1/(OS))\). The unchanged native pole
equations force \(2v_p(s)<\delta\) at each consumed prime. Thus some
slot has \(v(OS)>-\delta/2\), and all terms of all four factors satisfy
that bound there. The ordinary estimate is at least as strong as at
the old effective threshold, so the same formal comparison gives
\(p^4\mid\Delta\) and \(p^2\mid\operatorname{num}(\gamma-n)\).
At scalar places the three new inequalities in that slot are
\[
 v(f)>3\delta/4,\qquad v(V)>\delta/4-h,\qquad
 v(T)>5\delta/4-h .
\]
Since \(h\le0\), they give all the original scalar inequalities.
In particular \(H,Q_z\) are in the formal group and \(Q_m\) is deeper.
If \(M\) is the exterior scalar radical, the same formal logarithm
and \(C^{-2}\) in \(V\) give
\(0\ne z,\ 193^{N+1} M\mid z,\ t/z\equiv1\bmod p\) at \(p\mid193M\).
The ordinary modular height estimates, aggregate abscissa bound, scalar
height estimate and Pell descent in the 129-variable argument now
give \(\gamma=n\) for nonzero input and sufficiently large fixed even
\(N\). Integrality reflection gives \(X\in\mathbb Z\). Input zero
already belongs to the target.

## Integer witnesses

Use the same order of choices as in the 129-variable construction,
including the preliminary reference disks, Pell powers, local slope
targets at the scalar places, prescribed Gaussian prime patterns,
final reference CRT and common conic approximation. The following
checks verify the changed open conditions.

* At each prime of odd positive \(v_p(F)=\mu\) the old scalar target
  has \(v_p(c)=-\mu,\ v_p(w-b)=-\mu,\ \ell\) a unit. Near the root
  \(H_o=1\), the value \(L\) can be made arbitrarily small and nonzero,
  since the factor \(w-b\) has fixed finite valuation there. Thus the
  ordinary product reduces to one in both slots. As \(\ell\) is a unit,
  the scalar depths agree term by term with the old preparation, giving
  \(S\equiv1\) at both slots. These conditions persist on sufficiently
  narrow neighborhoods.
* At a selected ordinary prime of list \(j\), the conic target has
  \(v_p(w-j)=1\) and \(F\) a unit. Therefore \(w-b,L\) are units,
  \(v_p(c_o)=v_p(c)=-1\), and \(O\equiv1\) in the designated slot by
  the inherited reference CRT. In this slot \(v(f)\ge2\), so
  \(c^2 f^2\) has strictly positive depth. The old Hensel choice
  \(d_0+d_1\to\sqrt F\) makes \(\ell\) as small and nonzero as needed
  after the points are fixed. It makes both remaining nonconstant
  terms of \(S\) have positive depth. Thus \(S\equiv1\) in this slot.
  The other slot's reciprocal product is integral and reduces to zero
  or one. Consequently \(\Theta\) is a unit.
* At \(2,3,5,7\) and the real place let \(w\to a\) in the old boxes.
  Both \(L,\ell\) stay bounded and \(c\to0\), so \(OS\to1\) and
  \(\Theta\to2\) as before. Avoid the finitely many zeros of \(L\)
  in the real box. Rational \(\ell=0\) is impossible by 193-parity.
  The guards and the canonical chart exclusions are therefore respected.
* At the other fixed places the old even-depth boxes suffice. At
  unprepared good primes of positive odd \(v_p(c)\) the same residue
  check gives integral \(\Theta\), hence \(1+c\Theta\) is a unit.
  All negative odd depths away from the core were already covered
  by the conic squareclasses. The pole \(7c/[9(1+c\Theta)^2]\) thus
  retains its square denominator, dyadic class and depth, and real
  interval. Its original native lift supplies the last seven witnesses.

This works also for zero and both signs of integer input.

## Reproduction

Run these commands in this directory with Python and SymPy.

~~~sh
python -B build.py
python -B check.py
python -B independent.py
~~~

The compiler pins the parent bytes and checks the regenerated table,
census and fixture. The second program checks the field and gauge
identities, all 98 preserved rows, the expanded coefficients and bounded
valuation profiles. The residue and approximation arguments above
apply without a finite valuation cutoff.

The independent verifier uses the shared sparse expansion and quadratic-field helpers. With Python 3.12 and SymPy 1.14 it reproduces the [census](census.json), checks 40 modular evaluations, and tests twelve exceptional residues.
