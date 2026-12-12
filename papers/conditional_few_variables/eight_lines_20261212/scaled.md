# A fourth power in the norm denominator gives degree at most 12,801

**Conditional on Alpöge's.** The homogeneous comparison and [balanced pole factors](balanced.md) admit a degree ceiling of **12,801** in eleven rational variables. The same rational-point Vojta statement in dimensions at most two gives a terminating coefficient prescription with the same arithmetic inputs.

Keep the point data, contact scalar \(c=P_0/Q\), tests and \(B_*=(1-W)/c\) of the [homogeneous construction](homogeneous.md). Replace its rational normalizer and physical scalar by
\[
           t=q\frac{1-\operatorname{Tr}B_*}{qF^4+\operatorname{Nm}B_*},
             \qquad e=7cF^4/t^2 .
\]
Use the square test
\[
             (t^2-7cF^4)(1-49c^2v^4)(1-49c^2w^4).                    \tag{1}
\]
As before, when \(t\ne0\) the last two factors implement the Bhargava–Burungale test at \(e\) after rescaling the two free variables, now by \(t/F^2\) in the \(1-e^2 s^4\) form. The guard includes \(F\ne0\).

## The inert and ordinary comparisons

At the unramified inert prime \(q\), put \(f=v_q(F)\) and \(b=v_q(B_*)\), allowing \(b=\infty\). The denominator is nonzero at every guarded rational character since its two valuations \(1+4f\) and \(2b\) cannot agree. In particular
\[
          v_q(t)\ge 1+\min(0,b)-\min(1+4f,2b).
\]
On every exceptional tuple \(f\le0\), \(v_q(c)=-1-8f\). If \(b\le2f\), the displayed bound is \(1-b\ge1-2f\). Otherwise \(b\ge2f+1\), so \(\min(0,b)\ge2f\) and the bound is at least \(-2f\). Thus \(2v_q(t)\ge-4f>-1-4f=v_q(7cF^4)\). This contradicts the parity implication of (1). Indeed the last two factors have finite even valuation at every prime of odd \(v(7c)\).

At a retained simple prime of the [unit comparison](unit.md), \(F,X,q\) are units. If both slots of \(W\) were polar, the homogeneous comparison shows both slot valuations of \(B_*\) would be nonpositive, with at least one negative. Thus the norm dominates \(qF^4\) and the numerator has valuation at least the smaller of the two slot valuations. This would give integral \(t\), impossible since \(v(7cF^4)=-1\). Hence one slot of \(W\) is a unit. The same two formal comparisons give \(X-m\in p^2\mathbf Z_p\). The strict height margin and anchor prescription are unchanged.

## Ordered witnesses

At every selected prime the two slots of \(B_*\) have valuations at least three and exactly \(-3\), respectively. Thus the numerator of \(t\) has valuation \(-3\) and the denominator is integral and nonzero. This gives positive depth of \(e\).

At the prepared places and at infinity the uniform limit of \(B_*\) is \(B_0=-E_1^2-\overline{E_2}^2\) on the bounded regular patches of the homogeneous construction. At the real place \(qF^4+\operatorname{Nm}B_0>0\) and \(1-\operatorname{Tr}B_0\ge1\). Thus the limiting normalizer is positive and bounded away from zero on each compact patch for fixed input. At the initial rational reference index these two quantities are nonzero rationals by the same real inequalities. Choose the finite-place neighborhoods to keep their valuations fixed there as in the homogeneous proof. Then \(t\) has bounded valuation at every prepared place before taking \(c\) arbitrarily small. Consequently \(e\) tends to zero through positive values at infinity, has arbitrarily large positive depth at the prepared finite places and retains dyadic squareclass seven. Both \(F^4\) and \(t^2\) are squares, so the parity at all other places is unchanged. The same Bhargava–Burungale theorem now supplies rational witnesses for (1).

## Polynomial and signed depths

Use the homogeneous clearing \(B_*=A_0/D_*\) after cancelling \(Q\), with weights \(42,40\). Put
\[
 J=\operatorname{Nm}A_0+qF^4\operatorname{Nm}D_*,
 \qquad K_*=q\big(\operatorname{Nm}D_*-\operatorname{Tr}(A_0\overline{D_*})\big).
\]
Thus \(t=K_*/J\), \(J\ne0\) at every guarded rational point character, and the respective weights are at most \(84,82\). Use \(Q=D_3D_5\) and the bijective change of the two free variables from the balanced construction. The monic equation becomes
\[
 Z^2=
 Q(QK_*^2-7P_0F^4J^2)
 (D_5^2-49P_0^2D_3^2v^4)
 (D_5^2-49P_0^2D_3^2w^4).
\]
This is (1) with the old free pair replaced by \(D_3v,D_3w\), multiplied by \((QJ D_5^2)^2\). The weight is at most
\[
     8+\max(8+2\cdot82,\ 4+2\cdot84)+10+10=200.
\]
At 23 put \(S=\sum_i d_i\) for the six signed split depths of the homogeneous construction. The old bounds on \(A_0,D_*\) give pole depths at most \(52V+4S+C_1\) for \(J\) and \(50V+4S+C_1\) for \(K_*\). Each balanced factor has pole depth at most \(10V+O(1)\). Thus
\[
              -v_{23}(Z)\le68V+4S+C\le84V+2S+C
\]
since \(S\le8V\), including arbitrary negative signed depths. Use the same coefficient-bound procedure to fix \(C\). Choose exponent \(84\) in \(E_*\), \(k>C+15\) and real envelope exponent \(50\), recomputing the envelope coefficient from the new multiplication matrix. The unchanged guard and separator argument give root and selector weight at most \(100\), so the total degree including the exterior input factor is at most
\[
                            1+128\cdot100=12{,}801 .
\]
The [checker](check_scaled.py) tests the new local profiles, both denominator clearings and weight estimates on finite examples. It does not evaluate the threshold or expand the defining polynomial.

Run `python -B papers/conditional_few_variables/eight_lines_20261212/check_scaled.py` from the repository root with Python 3.12. The checker uses only the standard library. The preceding point and height arguments are inherited from the project constructions linked above.
