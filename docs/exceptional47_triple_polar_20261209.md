# Triple polar degree on the finite étale exceptional covers

**Result (conditional height transfer).** Strengthen the geometric inequality of [the 47-variable theorem](exceptional47_etale_polar_degrees_20261208.md) from factor 2 to factor 3. On S=E_d x E_d' use the finite etale pullback r=r1+r2+6, with r_i the abscissa of [N]P_i+A_i and n=N^2 distinct double pole fibers in each direction. For every rational function f over the algebraic closure, g=f^4+f^2 r, let d_i and p_i denote the respective polar divisor fiber degrees. Then

    p_1+p_2 >= 3(d_1+d_2).                              (T)

This is a geometric inequality, independent of abc or Vojta. Combined with the existing CM canonical-height formula and effective resolved-pencil estimate, it improves the height contraction on etale covers from 0.51 to 0.34 and the corresponding strict absorption margin from 9659/125000 to 629823/1000000. The full 47-variable receiver is unchanged. The new global minimum of the three receiving margins is the strengthened off-exceptional margin 622071003/1196600000, rather than the old etale bottleneck.

## 1. Refined cancellation and local intersection constraints

Work over an algebraically closed characteristic-zero field. Constant f is immediate. At a pole of f of order a, g has pole order 4a unless it is a simple pole of f on a trace-pole fiber and its leading coefficient cancels f^2+r. At such a fiber use the pulled-back parameter u=-x/y; r_i=u^-2+O(u^2). Write

    f=A/u+a0+a1 u+a2 u^2+... .

Here A^2=-1, hence A is a constant. In direction i count e_i such leading cancellations; count a_i among them with a0=0; count b_i among those with pole order of g at most one; and c_i among those where g has no pole. (The fiber count a_i is separate from the Laurent coefficient a1.) They satisfy 0<=c_i<=b_i<=a_i<=e_i<=min(d_i,n). Call the a_i fibers strong, the b_i severe and the c_i full. At severe fibers a1=-(r_other+6)/(2A); at full fibers a2=0. These follow from ord(f^2+r)>=1 or >=2. If l_i counts the trace fibers where f is regular and generically nonzero, they contribute new double poles of g. All other components give no loss beyond the counted cancellations. Thus

    p_i >= 4d_i-e_i-a_i-b_i-c_i+2l_i.                    (1)

At intersecting leading-cancellation fibers u=0 (F) and v=0 (H), with residues A,B and A^2=B^2=-1, the local expression is

    f=A/u+B/v+h/w.

Here w is a local equation of the residual polar divisor after removing F and H, h is regular, w is divisible by neither u nor v. This follows by the divisorial criterion on the smooth surface, since subtracting the constant principal parts removes the two simple divisorial poles. We may work in the completed regular local ring over the algebraic closure. Put m=ord_v w(0,v), k=ord_u w(u,0). These measure the residual polar divisor's intersections with F,H, respectively. If F is strong, h(0,v)/w(0,v)=-B/v, so m>=1, and w(0,0)=0 gives k>=1.

If F is severe, let W_j(v),H_j(v) be the coefficients of u^j in w,h (no factorial). The Laurent identities give

    H0=-B W0/v,
    H1+B W1/v = a1 W0,
    H2+B W2/v = a1 W1+a2 W0,
    a1=A/(2v^2)+O(1).

In the last identity r_other=v^-2+O(v²), so the constant +6 does not affect the negative-order coefficients.

(i) If F is full and H merely leading, then m,k>=2. If m=1, the middle identity forces W1(0)=A w01/(2B)!=0, writing w01 for the nonzero leading coefficient of W0. The final identity (a2=0) then has pole order two on its right but at most one on its left, contradiction. If m>=2, the middle right side is regular, forcing W1(0)=0 and hence k>=2.

(ii) If F is severe and H strong, then m,k>=2. If m=1, the middle identity again gives w10=A w01/(2B)!=0, hence k=1. Strong H gives h(u,0)/w(u,0)=-A/u, so h00=-A w10=w01/(2B). Strong F instead gives h00=-B w01=w01/B, contradiction. The m>=2 case is as in (i).

(iii) If F,H are both severe and at least one is full, then m,k>=3. By (ii) both are at least two. Suppose m=2, with w02!=0. From both strong restrictions h01=-B w02, h10=-A w20 (the coefficient w20 is zero if k>2). Taking constant terms in the two severe derivative identities yields

    h10+B w11=(A/2)w02,   h01+A w11=(B/2)w20.

Multiply by A and B respectively and use their squares -1: w20=w02, so k=2, w11=3A w02/(2B). If F is full, compare coefficients of v^-1 in the third identity to get B w20=(A/2)w11=(3B/4)w02, impossible. If H is full use the symmetric argument. The same reasoning with factors reversed excludes k=2.

These are local pole-divisor constraints, not just a generic transversality assumption. In particular tangent and multiple residual polar components are included: m,k are intersection multiplicities of the actual divisor w=0. No reducedness of w is used.

## 2. Three global degree consequences

First, if a_1>0 and e_2>0 (here subscripts on counts refer to directions), take any fixed leading-cancellation H in direction two. Each strong F in direction one requires at least one residual intersection with H; each full F requires at least two by (i). The e_1 leading fibers themselves each contribute one to D_f.H=d_1. Distinct F give distinct intersections on H. Hence

    e_2>0 => d_1 >= e_1+a_1+c_1.                         (2)

The symmetric implication holds.

Second, if b_1>0, fix a severe F. The coefficient a1 has exactly n double poles along it at the trace-pole positions of the other factor. As in the original lemma, (u f-A)/u^2 is a section of O(D_f-F) on an open product containing F and restricts to a1. Thus the local intersection multiplicity of D_f-F with F at every one of these n positions is >=2. At a strong H in direction two, H contributes one and (ii) adds at least two residual intersections, giving >=3. At a full H, (iii) gives >=4. Summing yields the strengthened estimate

    b_1>0 => d_2 >= 2n+a_2+c_2.                          (3)

and its symmetric version. This is stronger than merely d_2>=2n, and is where the intersections with the opposite polar fibers are essential.

Third, if e_1>0, fix a leading F in direction one. A trace-pole fiber H in direction two on which f vanishes identically requires at least one residual pole intersection with F: otherwise the local f=A/u+regular restricted to H would have a pole. If k_2 counts the trace fibers which are poles of f and z_2 those where f vanishes identically, we get d_2>=k_2+z_2 (each polar fiber contributes at least one; each zero fiber contributes a distinct residual intersection). Since l_2=n-k_2-z_2,

    e_1>0 => d_2+2l_2 >= n.                              (4)

## 3. The one-direction severe case: three-slice interpolation

If b_1>0, we also have

    3(d_1-e_1) >= a_1+b_1+c_1
    or d_1-e_1 >= a_1.                                 (5)

To see this, take generic points Q_j on the second elliptic curve, j=1,2,3, with distinct r2(Q_j). Avoid the finitely many bad slices so the restrictions f_j=f(-,Q_j) have polar degrees d_1 and the expected Laurent coefficients at all the leading fibers. Choose nonzero coefficients lambda_j annihilating the constant vector and (r2(Q_j))_j. The leading residues A at all e_1 fibers cancel. At each strong fiber the resulting function has a zero of order at least one, at severe fibers order at least two (the linear r2 coefficient also cancels), and at full fibers order at least three. If the combination is not identically zero, its polar degree is at most 3(d_1-e_1), giving the first inequality.

If all such generic triples give zero, fix two generic Q_j and solve the two linear equations to obtain rational functions F0,F1 on the first elliptic curve with f(P,Q)=F0(P)+F1(P)r2(Q). This is a rational-function identity by density of generic slices. The varying severe Laurent coefficient forces F1 nonzero. At every leading fiber its pole cancels, and it vanishes at all strong fibers. For a generic r2 value, the pole divisor of F0+F1 r2 dominates the pole divisor of F1, since there are only finitely many cancellations of principal terms as the scalar varies. Hence F1 has polar degree <=d_1-e_1, proving the second inequality. These arguments need no rational point density on a curve over a number field: this geometric proof uses slices over the algebraic closure.

## 4. Proof of (T)

Subtract 3d_i in (1).

* If both b_i>0, (3) gives d_i-e_i-a_i-b_i-c_i >=2n-e_i-b_i>=0 in each direction.
* If b_1>0,b_2=0 and e_2>0, (2) bounds the first deficit by -b_1>=-n, and (3) bounds the second surplus by 2n-e_2>=n.
* If b_1>0,e_2=0, (5) bounds the first deficit by -2(a_1+b_1+c_1)/3>=-2n, or by -b_1-c_1>=-2n. By (3) the other surplus is at least 2n. Reverse factors for the symmetric case.
* If neither severe count is positive and both e_i>0, (2) gives no deficit. If only e_1>0, the first deficit is at most -a_1>=-n and (4) gives the compensating surplus in the second direction. If both e_i=0 the result is immediate.

This exhausts the profiles, including zero degrees. It proves (T).

## 5. Effective height consequence and limitations

Use the same finite etale isogeny pullback functions f,g and CM height identities of a60f52b. For d=d_1+d_2>0, h(f([k]G))<=kappa d k²+O(|k|+1), and the one-pencil Vojta argument on g now gives h(g([k]G))>=(3 kappa d-delta)k²-O(|k|+1). Take gamma=17/50 and delta=kappa_lo d/100. The quadratic gap gamma*(3-1/100)-1=83/5000>0. All the previous effective constant algorithms remain valid. Thus h(X)<=0.34 h(s)+O(1), and the unchanged t comparison yields h(t)<=(1+4gamma)H+O(1) with H=h(M). The receiving eight-contact and denominator bound gives the exact margin

    347/200-(13/4)gamma-(3/4)(1/10000)(1+4gamma)
      = 629823/1000000.

The strengthened off-exceptional margin 622071003/1196600000 and finite-trace margin 369/400 are unchanged. The min is now the off-exceptional one. The new contraction does not prove a stronger off-exceptional bound, a six-register quartic contact estimate, or a smaller quartic. In particular the 8-by-4 contact budget still needs improvement and the one-parameter Kummer realization remains open.

The accompanying checker verifies exact rational margins, symbolic leading coefficient contradictions by evaluating the finite sign choices in Q(i), and a finite profile relaxation of the proof. The algebraic proof above establishes the universal inequalities; finite tests alone do not. Full algebraic implementation, CI and independent audit are outstanding.
