# Obstruction to simultaneous ordinary-weight rescaling in quartic129

2026-12-08. This is a new exact obstruction within a specified monomial-rescaling class, extending [Carbon's single-pivot audit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/41789caa9e397a016f6c58eeca8258e016cde95f/computation/laurent_audit_and_mixed_base_20261207/README.md). It is not a global lower bound.

Pin the 129-variable table at b1b71f2cfef2c67f61f8548cb56bc70c7305dd57, Git blob 7687514eecadbb4a4d05263dd52a4681e4572c68. Let u=x156, c=x155=u^-1 and x157=u^2. Remove x157 by replacing it with u^2 in every row, then allow an arbitrary simultaneous substitution x_i=u^(k_i) x_i' for every other coordinate except c,u and the input x1. Here k_i are arbitrary integers, x1 is unchanged (k_1=0). Each residual may be divided by its own u^r, r an arbitrary integer, and positive or negative powers of u are represented using u or c. Treat the other stored variables, including F,J,cs,csinv, as ordinary symbols: no further algebraic row substitutions or other-unit cancellation is allowed. All operations are invertible on the original unit locus, so this is a natural larger class than individual pivot substitutions.

Every term containing two ordinary coordinates requires k_i+k_j=r_row if its transformed degree is at most two. The two exact linear combinations in certificate.json give
  k_A=0, r_A=r_VG2.a.
For the first identity the integral combination equals 2 k_A. Each summand is an actual quadratic ordinary-coordinate monomial of its indicated row, with the equality k_i+k_j-r_row=0. The independent checker reconstructs both combinations from the pinned table and verifies the exact integer coefficients.

The row A includes the linear term 2 A. Thus |k_A-r_A|<=1, hence |r_A|<=1. But VG2.a contains -x157^2, which after replacement is -u^4. Its remaining degree constraint is |4-r_VG2.a|<=2, implying r_VG2.a>=2. Contradiction.

This rules out removing x157 by arbitrary simultaneous rescaling using u alone with the other registers treated as ordinary symbols. It does NOT rule out changing physical formulas, mixing rows, polynomial reparametrizations, or simultaneous exploitation of other unit relations. The complete 129 record remains unchanged.
