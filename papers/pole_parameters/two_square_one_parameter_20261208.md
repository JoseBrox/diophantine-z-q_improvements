# Two finite square roots: a new one-parameter pole criterion

**Status: local theorem and complete ten-coordinate census conditional on an additional actual-fiber rational-point assertion.** Retain the [ordinary-abc eleven-variable receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/papers/conditional_few_variables/six_test_sum_20261125/linear_slope_anchor_20261208.md), including its arithmetic group, paired formal comparison, Gaussian prime supplier and height premises. Replace only the terminal BB two-parameter pole by the simultaneous square test below. No use of the supplied Alpöge conjectures is needed for the local theorem. They have not yet supplied the missing global rational point.

## 1. Universal negative odd obstruction with one ordinary coordinate

At a rational nonzero pole input b consider

    Y²=1+b(s²−1),    Z²=1+b(s²−4).                   (1)

Here s is an ordinary rational coordinate; Y,Z are two finite quadratic roots, not ordinary parameters. If v_p(b)<0 is odd at p!=3 then no rational solution exists. If v_p(s)<0, both right sides have the same finite odd negative valuation v_p(b)+2v_p(s). Otherwise s is integral and at least one of s²−1,s²−4 is a unit (their difference is 3). The corresponding right side has finite odd negative valuation. This proves the obstruction even when s,Y,Z vanish. The proof works at two; 3 is in the receiving fixed excluded set.

The generic fiber is a genus-one curve, not a rational conic. Over an algebraic closure, if b!=0,1,1/4, the two quadratic polynomials in s have simple disjoint roots, and their squareclasses in the function field are independent. The degree-four cover of P¹ has four branch points, each with inertia order two, and Riemann–Hurwitz gives 2g−2=−8+8=0. Thus the previous universal genus-zero obstruction does not rule it out.

## 2. Everywhere-local realization on the *actual* prepared pole inputs

Let 0<b<1/4, b have square reduced denominator, v2(b)>=4, and v_p(b)>0 at every odd p<=37. This is a legitimate strengthening of the previous canonical preparation, NOT a new hypothesis on arbitrary rational witnesses. In the 11-variable source, enlarge the finite preparation places before selecting the Gaussian primes; at those places c tends to zero and t0 tends to one, so b=7c/t0² has arbitrarily large positive depth. The unchanged real preparation gives b arbitrarily small. The old BB preparation still holds, including class seven at two.

Then (1) has a point over every completion Q_p and over R, with YZ!=0.
- Real: s=0 works since 0<b<1/4.
- At two: s=0 gives 1−b and 1−4b in 1+8 Z_2, hence nonzero squares.
- At any odd p with v_p(b)>0, s=0 gives two units congruent to one.
- At a good p>37 with v_p(b)=0 and b mod p in {1,1/4}, b is a square unit, so choose s with sufficiently negative valuation; both right sides are b s² times a principal unit, hence nonzero squares.
- At p>37 with v_p(b)=0 in the other residue classes, the reduced double-square cover is smooth projective genus one. Its defining quadratic polynomials have disjoint simple roots over the algebraic closure. Hasse's bound p+1−2 sqrt(p)>20 gives a rational point not over their four roots or infinity (at most four points over each of those five positions). Its two square roots are nonzero and the affine equations have independent derivatives in Y,Z. Hensel lifts at the same chosen integral s.
- If v_p(b)=-2k<0 is even, multiply both square equations by p^(2k) and write b=p^(-2k)b0. Modulo p the two quadratics become b0(s²−1), b0(s²−4), with simple disjoint roots. Apply the same genus-one Hasse and Hensel argument and scale the roots back.

Thus the actual integer source preparation reaches everywhere locally soluble fibers, including foreign primes of arbitrary even negative depth. No rational-point conclusion follows merely from this. In particular a Selmer class may have no rational point, and the previous BB density theorem for its two-parameter surface does not give a point on (1).

## 3. Equivalent Kummer-class problem

Subtract the equations to obtain Y²−Z²=3b. For b!=0 put k=Y+Z!=0. Then

    Y=(k+3b/k)/2, Z=(k−3b/k)/2,
    T=2 b k s,
    T²=b(k⁴+(10b−4)k²+9b²).

Conversely any rational solution of the last equation with k!=0 yields the original equations by the displayed formulas. The quartic maps to

    E_b: y²=x³+b(10b−4)x²+9b⁴x,
    x=b k², y=b k T.

Its 2-isogeny discriminant factor is 16b²(4b−1)(b−1), nonzero on the prepared interval. The inverse formulas k²=x/b, T=y/(b k) show exactly that rational realization is existence of a finite nonzero point of E_b(Q) with abscissa in b Q^{×2}. The positive class-seven prepared b makes the class nontrivial. Positive rank without this particular Kummer class does not suffice.

This is a different actual-fiber arithmetic target from the congruent-curve family in genus_one_sound_criterion_20261120_v82.tex. The two-square local proof avoids a prescribed quartic factor, but the Jacobian is not generally CM. Neither the supplied height/count statements nor BB's simultaneous congruent-twist theorem have been shown to give its required rational point.

## 4. Ten-coordinate finite algebra, including the t0=0 boundary

Use the notation of the 11 parent: c=P_c/Q_c, t0=K0/(Q_c J'), b=7P_c Q_c J'^2/K0². Replace the single terminal root by two monic generators

    q_1²=K0²+7P_c Q_c J'^2(s²−1),
    q_2²=K0²+7P_c Q_c J'^2(s²−4).                 (2)

The pre-contact scalar guards, independently existing consumed prime, and the paired-detector argument that J'!=0 are unchanged. At a consumed prime outside 3, if K0=0 then the scalar 7P_c Q_c J'^2 has finite odd valuation. If s has negative valuation both factors have finite even valuation, otherwise at least one is a unit. Thus at least one radicand in (2) is nonzero of odd valuation, impossible. K0!=0 follows arithmetically, and (2) gives the actual squares (1). The local parity obstruction proves the exact same soundness implication as BB, hence all nonzero input solutions are integers for sufficiently large fixed B under ordinary abc.

### A selector that also handles zero terminal roots

No new whole-character nonvanishing guard is needed for either terminal radicand. The following trace-rank encoder replaces the usual etale-only power-basis determinant. It applies to the rank-256 monic algebra even when some terminal roots vanish or even when both equations are identically q_i²=0 at another character.

Let e_1,...,e_N be the monic tower basis, N=256, and T be its trace-pairing matrix T_ab=Tr(Mult(e_a e_b)). For an N-by-N rational matrix A define S_k(A) to be the sum of squares of all k-by-k minors (S_{N+1}=0). At a rational base tuple S_k(A)>0 iff rank A>=k.

For Omega_j=sum_{i=1}^8 j^(i-1)b_i, where b_i are the six point generators and the two terminal roots, form the Hankel matrix H_j with entries Tr(Mult(Omega_j^(a+b))) for a,b=0,...,N-1. Let r be the number of geometric characters. Over an algebraic closure, a finite algebra decomposes into Artinian local factors of positive multiplicities m_chi. Its trace form is the sum of m_chi chi(e_a)chi(e_b); the evaluation map onto all geometric characters is surjective, so rank T=r. Similarly H_j is V diag(m_lambda) V^t over the distinct values lambda of Omega_j, with positive integer m_lambda equal to the sum of corresponding local lengths and V the Vandermonde matrix. Full column rank of V implies rank H_j equals the number of distinct values, even over the algebraic closure (V has a left inverse, and V^t a right inverse). Consequently equality of these two ranks is exactly character separation. This argument covers nilpotents, repeated roots and all zero terminal strata.

Write G0 for the parent's polynomial guard, including P_c Q_c. For each 1<=r<=N and 1<=j<=228481 define

    c_rj = G0 S_r(T) S_r(H_j),
    F_rj = det(c_rj (Y_sel I-Mult(Omega_j))-I)^2 + S_(r+1)(T).

At a rational zero c_rj!=0 (otherwise its determinant is +/-1). The squared sum gives rank T<=r, while c_rj gives rank T>=r and rank H_j>=r, hence Omega_j separates every geometric character. A rational eigenvalue Y_sel−1/c_rj then determines a unique Galois-fixed geometric character, i.e. a rational character. Conversely choose j separating all characters (at most seven exclusions per pair, so the stated menu suffices), r the actual rank and Y_sel=chi(Omega_j)+1/c_rj. This makes F_rj zero for any rational character, irrespective of nonreduced factors. Thus

    X * product_{r=1}^256 product_{j=1}^{228481} F_rj

is an exact finite coefficient prescription for rational solutions of (2) on the original guard. Clear fixed rational denominators after computing the finite polynomial; no extra witness or guard on either terminal radicand is needed. Count: input + six slope coordinates + contact slope + s + selector = **10**. The degree bound from the earlier etale-only guard version is archived in the preceding commit; this rank encoder uses more polynomial operations but the same coordinates and no new realization requirement. A coarse bound is obtained directly by the monic tower weighted basis: w(Omega_j)<=761, each new root has weight<=761, w(e_a)<=1534 (three point blocks of maximum basis weight at most four, two new roots). Then deg S_r(T)<=4N*1534, deg S_r(H_j)<=4N(N-1)*761, deg c_rj<=147+4N*1534+4N(N-1)*761, and each determinant square has degree<=2N(deg c_rj+761). The full product has at most N*228481 factors. This provides a finite integer degree ceiling without expanding the determinant; it is deliberately not optimized.

**Exact remaining realization assertion:** for each nonzero integer X, there exist canonical prepared point and slope witnesses and a rational s satisfying (1). No density, nonzero ordinate, other-character avoidance, or additional terminal guard is now required. If this assertion is proved, the rank encoder and soundness above give a full ordinary-abc ten-coordinate definition. It has not been proved.

## 5. Checks and next obligation

Independent finite-field enumeration over every prime 41<=p<350 checked the nondegenerate unit and negative-even scaled reductions: 58 primes, 21148 profiles, every one has s with both nonzero square residues. This supplements the universal Hasse proof. The actual global rational-point condition remains open. Determine whether the particular E_b Kummer class is always represented on a selectable canonical source fiber; do not infer this from local solvability, positive rank, or BB surface density. If this succeeds, the remaining selector is already counted, and the unrestricted width is ten.

Credit the original project arithmetic, BB product pole and finite-algebra encoder. The paired-square local criterion is this continuation. No external new rational-realization theorem is claimed.
