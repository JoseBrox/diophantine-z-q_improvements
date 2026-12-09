# Fourth-power anchor under ordinary rational abc

The [ordinary-abc eleven-variable receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/papers/conditional_few_variables/six_test_sum_20261125/linear_slope_anchor_20261208.md) retains the rank-one carrier, its signed slope-index inequality, the compatible prime supplier and the BB product pole. Assume those same inputs. Write \(T=2s_1\) for the signed rational slope coordinate of \(A\). Use \(M=B+X^4+T^4\), \(a=M+16\), with \(B\) any sufficiently large positive integer. The eight-by-six contact and freely retained coordinate \(y=a+z\), with \(x=2a-y\), are as in the companion note.

## Stronger precision from the existing reference points

For each paired test, write \(H_1=H,\ U_1=U,\ H_2=H-R,\ U_2=U-A\), evaluating the second pair in the conjugate slot as in the parent. Write \(F_H=1/x(H_i),\ F_U=1/x(U_i),\ S_Q=y(Q)/x(Q)\) and \(E=XS_{U_i}-S_{H_i}\) in that slot. Keep \(J=gF_HF_U\) with \(g=((1+X^2)/X)^2\) and the existing shared scalar guard. Replace the factor \(1+cE^2\) by \(1+cE^2x(H_i)\). Apply the same replacement to both paired tests.

At a good consumed prime with \(\mu=-v_p(c)>0\) odd, every nonzero abscissa has even valuation. At negative valuation this follows from the monic cubic; at positive valuation the linear term in the curve equation has unit coefficient. Thus every new nonconstant factor term has odd valuation if it is nonzero. The parent's norm/trace argument on its passing slot gives
\[
 v(J)>\mu/2,\qquad v(E^2x(H_i))>\mu/2,\qquad v(g)<\mu/2.
\]
All point charts and difference charts retain their boundary guards. In particular \(v(F_HF_U)>0\), so at least one of the two points is formal at the identity.

If \(H_i\) is formal then \(x(H_i)\) has negative valuation, so \(v(E)>0\). The parent's paired-formality argument excludes a nonformal \(U_i\): if its abscissa has valuation zero, positivity of the error forces the formal depth \(d_H\le |v(X)|\); if \(U_i\) reduces to \((0,0)\), both slopes have negative depth and their matching valuations force \(v(F_HF_U)\le2|v(X)|\). Either fact contradicts the \(J\) and scalar bounds, including the unit-input case.

Otherwise \(U_i\) is formal, say of depth \(d_U>0\). For unit abscissa of \(H_i\), the \(J\) bound gives \(d_U>|e|\) if \(e=v(X)\ne0\) and \(d_U>0\) if \(e=0\). Its slope is integral, so \(v(E)=e-d_U<0\), contradicting the error test. If \(H_i\) reduces to \((0,0)\), write \(v(x(H_i))=2d_H>0\), \(v(S_{H_i})=-d_H\). The \(J\) bounds now give \(d_U-d_H>|e|\) if \(e\ne0\); for \(e=0\), \(v(F_HF_U)>0\) gives \(d_U>d_H\). Hence \(v(E)=e-d_U<-d_H\), and \(v(E^2x(H_i))<0\), again impossible. This exhausts the nonformal possibilities.

On the resulting formal pair we have \(v(E)>d_H+\mu/4\), hence
\[
 v\bigl(X-S_{H_i}/S_{U_i}\bigr)\ge1+d_H+d_U\ge3 .
\]
For completeness about the division by integer indices, let \(\tau_Q=-1/S_Q\). On the good short model \(y^2=x^3-Dx\), the formal logarithm is \(\tau(1+O(p^{4d}))\) at depth \(d\) for \(p\ge7\). The invariant differential is \((1+O(\tau^4))\,d\tau\) with integral coefficients, and its logarithm coefficients in degrees \(n\ge5\) lose at most \(v_p(n)\); \((n-1)d-v_p(n)\ge4d\). Exclude the finitely many smaller and bad primes in the original permitted exclusions. At the first slot write the point indices as \(h,j\), respectively. Killing their fixed torsion gives \(j\log H=h\log U\); a nonidentity formal point cannot have zero index at these good primes. It follows that \(hS_H/S_U=j(1+O(p^{4\min(d_H,d_U)}))\), including when \(p\mid h\) or \(p\mid j\). At the second slot the same identity uses \(h-1,j-m\). Multiplying each comparison by its integral reference index and subtracting gives \(X-m\in p^3\mathbf Z_p\). Local integrality follows from the subtraction; it was not assumed.

On the canonical witnesses the passing slot at a selected prime has synchronized formal depth \(d\ge1\) in each pair and \(v(E)\ge3d\) as in the parent. The replacement nonconstant term has valuation at least \(-1+6d-2d>0\). At the fixed prepared places and over the reals the point functions stay in the same bounded neighborhoods, avoiding the finite poles of the new factors. At a foreign prime of positive odd \(v(c)\) the even valuation of \(E^2x(H_i)\) preserves the old residue-one/nonpositive alternative for the gate factors, including nonselected primes. At even valuations of \(c\) the physical scalar has even valuation up to the fixed multiplier seven handled in preparation. Thus its square reduced denominator, real size and dyadic class seven are preserved. No new witness is required.

## Global absorption

The [asymmetric contact bounds](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md) imply, with \(\epsilon=1/100\),
\[
 R\ge(6-2\epsilon)h_x-(1+\epsilon)h_y-2d_x-d_y-O(1),
 \qquad
 R\ge(4-2\epsilon)h_y-(1+\epsilon)h_x-d_x-2d_y-O(1).
\]
Take weights \(2/5,3/5\) and use \(d_x\le h_x,d_y\le h_y\). The two remaining coefficients are \(193/500,48/125\), both at least \(48/125\). Thus \(R\ge(48/125)h(M)-O(1)\). The estimate is uniform in \(B\) and supplies a consumed prime independently of the terminal equation.

The [positive powers height lemma](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/c247d4592f1df1a240748042c52933c338ae2a72/papers/elliptic_heights/signed_mixed_power_height_20261117_v58.tex) at \(e=4,\ \kappa=1001/1000\) gives \(h(X),h(T)\le(1001/997)h(M)+O(1)\), applying it to \(|X|,|T|\). Zero terms are immediate. Positivity gives \(h(X^4+T^4)\le h(M)\), \(h(M)\ge\log B\). The signed-slope bound gives \(m^2\ll1+h(M)\). If \(X\ne m\), the new congruence implies \(3R\le h(X)+\log(1+|m|)+O(1)\). Since \(48/125>1001/(3\cdot997)\), the height \(h(M)\) is bounded independently of \(B\), a contradiction for sufficiently large \(B\).

## Degrees

With the affine free coordinate \(y\), \(A_0\) has degree at most 32, \(H_0\) at most 6, \(P_c\) at most 32 and \(Q_c\) at most 38. The first pair's new error factor uses \(E_1^2x(H)\) with numerator/denominator weights at most \((6,0)\), since \(x(H)=S_H^2+D f(H)\) has weight two. For the second pair the square of the old error has weights \((12,8)\). The reciprocal of the old difference formula gives
\[
 x(H-R)=\frac{(s+t)^2}{2D F G+Ft^2+Gs^2-2}
\]
in the notation of the parent. Its numerator/denominator weights are at most \((2,2)\), since the second point in this chord is the fixed \(R\), hence \(G,t\) have degree zero. Its denominator is nonzero on the old whole-character guard: \(f(H-R)=(G-F)^2/(FG(s+t)^2)\), finite and nonzero since \(s^2\ne t^2\) implies \(F\ne G\) and \(F,G\ne0\). Thus the second new error has weights at most \((14,10)\). The unchanged two \(J\) tests have \((8,2),(10,6)\).

The four cleared factor weights are at most \(40,44,38,48\). Both \(N\) and \(L\) have weight at most 170. The norm and trace have weight at most 340, \(J'\) at most 384 and \(K_0\) at most 422. Make the invertible rational change from old terminal variable \(v_{\rm old}=(7P_c/Q_c)v\), and the identical change for \(w\). The two original quartic factors together become \((7P_c/Q_c)^4 (Q_c^2-49P_c^2v^4)(Q_c^2-49P_c^2w^4)\). Absorb the displayed square into the unconstrained terminal root. Each new quartic weighs at most 76, and the full radicand weighs at most \(844+2\cdot76=996\). The terminal root and positive envelope have weight 498. The original six point envelopes have total weight 18, so the separator weighs at most 516. The companion translated determinant of rank 128 has degree at most **66,049**. This remains an ineffective ordinary-abc family with eleven total rational variables. `python check_bounds.py` replays the weight arithmetic, contact coefficients and explicit finite local checks using Python's standard library. The prime supply and uniform local arguments remain theoretical.
