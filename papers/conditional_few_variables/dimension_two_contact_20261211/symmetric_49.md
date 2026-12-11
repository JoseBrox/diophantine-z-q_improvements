# Symmetric five contacts: 49 variables in Vojta dimension two

The [automatic-residue construction](automatic_residue_48.md) further reduces the count to 48.

**Conditional theorem.** With the hypotheses of the [dimension-two construction](README.md), the same conclusion holds with **49 total rational variables and 37 quadratic residuals**. The below substitution does not require any additional arithmetic conjecture. The coefficient selection remains qualitative.

## Symmetric contact and one fewer register

Replace the five finite roots in (2) of the dimension-two construction by
\[
 0,\qquad \pm (U^2+2),\qquad \pm(U^2-2).
\]
Keep the same eighth-power source and fixed-prime avoidance argument. In choosing the representative \(b\) of the good residue, take \(0\le b<q\), so the real source satisfies \(U>0\) for the nonzero-input chart. The canonical zero-input chart also has \(U>0\) for sufficiently large \(B\). For any positive rational \(U\) all five roots are distinct: \(U^2=2\) is impossible, and \(U^2+2=\pm(U^2-2)\) would require either \(2=0\) or \(U=0\).

With \(Z=U^2\), the contact relation is implemented by
\[
 W=k^2-Z^2-4,\qquad P=W^2-16Z^2,\qquad u=kP.
\]
Indeed \(P=(k^2-(Z+2)^2)(k^2-(Z-2)^2)\). The output \(u\) is already a retained coordinate. The new implementation has two intermediate registers \(W,P\) rather than the three paired-factor intermediates of the original five-root contact. It removes one quadratic residual as well.

## Crepant double cover

Every root is still a section of class \(H=C_\infty+2F\) on \(\mathbb F_2\), and the sixth branch is \(C_\infty\). The normal double cover has only the following additional types of collision, calculated over the algebraic closure.

- Over \(U=0\), two sections are tangent at \(k=2\) and two at \(k=-2\), each with contact order two. The zero section meets neither pair.
- Over \(U=\infty\), use \(t=1/U\) and \(k'=k/U^2\). The two sections with slope \(+1\) differ by \(4t^2\), and those with slope \(-1\) differ by \(4t^2\); the zero section again meets neither pair.
- Where \(U^2=2\) or \(U^2=-2\), the sections \(0,\pm(U^2-2)\) or \(0,\pm(U^2+2)\), respectively, meet in an ordinary triple point. Their tangent directions are distinct because \(2U\ne0\). The other two root values are nonzero and distinct.

These exhaust the coincidences. A tangent pair gives the local double-cover germ \(w^2=(s-t^2)(s+t^2)\), of type \(A_3\) (rewrite as a product of two linear coordinates equal to a fourth power). An ordinary triple point here gives \(w^2=s(s-t)(s+t)\), of type \(D_4\); the other factors are local units and may be removed étale locally. These are rational double points, so the resolution is crepant. There is no vertical branch at infinity of \(U\), since the transition multiplies the five-factor product by \(U^{10}\). The branch class and the resolved canonical class are therefore exactly those in §2 of the parent proof.

In particular the discriminant estimate and the lower bound (4) are unchanged: at \(U\)-integral good places a \(k\)-pole is paid for by \(C_\infty\), a \(k\)-integral odd valuation is positive, and the remaining places cost at most the denominator radical of \(U\). Choose the proper Vojta exceptional set on this new fixed resolution, remove from its image any components lying in \(C_\infty\), and choose \(q,b\) and the guard **afterward**, as in §3 of the parent proof. One does not reuse an exceptional set from the nonsymmetric cover.

## Ordered integer lifts and exact degree

The zero position is now an actual contact, so there are five packet primes, not six. At the canonical \(U\) first fix \(D\) with \(D^2\) times each root integral and with all prescribed local divisibilities. Apply the same compatible packet to the five distinct offsets, including zero, and set \(k=N/(Dw)^2\) with \(N\) the prime at zero. Every contact has exact depth one, none of these primes divides \(wD\), and the scalar is the product of those five positive primes over \((Dw)^{10}\). It has even valuations at the other primes, is a local square at 2, and can be made large over the reals and a deep pole at the prepared finite places. The prime \(q\) is one of those prepared places, so it enforces the exceptional-set guard without any new packet congruence. The comparison and BB witnesses are then supplied in the same order as in §4 of the parent proof.

The input-square row remains the only row involving literal \(X\). The squared sum of the 37 quadrics is primitive and has exact degree four. Run `node check49.mjs` to replay the literal row compiler, check 289 exact contact identities and compare two independent expansions at each of three illustrative coefficient tuples. These computations establish the algebra and coordinate count, not the qualitative specialization of the defining coefficients.
