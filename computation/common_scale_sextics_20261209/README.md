# Five-witness common-scale pole: 42 ordinary-abc / 40 Alpöge sextic variables

**Theorem.** Under exactly the retained premises of the pinned [43-variable ordinary-abc sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/abc_six_contact_sextics_20261208/system-43.json) and its proof, the new `system-42.json` defines Z in Q at every sufficiently large fixed positive integer B = 1 mod 8. Under the retained premises of the [41-variable sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/alpoge_linear_trace41_20261208/README.md), **conditional on Alpöge's**, `system-40.json` does likewise with 40 total rational variables including the input. The polynomial in each case is the sum of squares of the listed residuals, degree six exactly. Both have a terminating fixed-anchor recipe under the corresponding explicit Alpöge inputs of the parents; the 42 ordinary-abc-only family has an ineffective threshold. No numerical defining B has been evaluated.

## 1. Replacement of the projective pole

Keep every reference, joint chart, height, contact, detector and norm/gate row from the respective parents. Their cubic projective ratio eliminated the L register and retained six pole witnesses P,Z,p,q,U,V. Delete all four projective rows and all six such witnesses; replace them by five rational coordinates U,V,W,p,q and three residuals

    V W = t0^2 - R,
    U^2 - V^2 = R p^2,
    U^2 - W^2 = R q^2,

where R=7c (c is the existing contact coefficient). This is the [common-scale chart](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a60f52bc535fdd36d774dee66a224648efa12532/docs/common_scale_pole_and_compression_20261208.md), with both square registers substituted into cubic equations. It does NOT give a six-witness quadratic pole or a quartic improvement.

## 2. Soundness including zero cases

At every consumed prime outside the same fixed exceptions, v(R)=-mu<0 is odd. Suppose 2v(t0)>v(R), including t0=0. The product V W=t0^2-R is nonzero and of odd valuation. In the first difference-of-squares equation, U=0 would make the nonzero left side a square times -1, of even valuation, whereas the right side is either zero or of odd valuation. If U and V are both nonzero but have different valuations, the same parity contradiction holds. Thus v(U)=v(V). The second equation similarly forces v(U)=v(W), contradicting odd v(VW). Equality 2v(t0)=v(R) is impossible by parity. Hence t0!=0 and v(t0)<-mu/2, exactly the parent pole's conclusion at every consumed prime.

Nothing here assumes p or q nonzero. The parent height/contact estimates independently give a consumed prime for sufficiently large B on every nonzero input fiber. Their square-reciprocal gate, two-linear detector, unit-input p^2 comparison and strict absorption margins apply literally with this implication. X=0 is already integral. The original integer-label, height and prime-pattern premises are unchanged.

## 3. Ordered integer completeness

The parents first prepare their complete true-multiplication family and contact slope, obtaining the actual prepared scalar b=R/t0^2 in (0,1), of square reduced denominator and dyadic squareclass seven with v2(b)>=4. Use the same BB product-pole theorem, giving v,w,z_* rational such that

    z_*^2 = (1-b)(v^4-b^2)(w^4-b^2).

Since b is positive nonsquare, none of v^2±b,w^2±b vanishes. Put e_v=(v^2-b)/(v^2+b), a_v=2v/(v^2+b) and similarly e_w,a_w. Then e_v^2+b a_v^2=1 and (1-b)e_v e_w is a nonzero rational square, namely z_*^2/((v^2+b)^2(w^2+b)^2). Therefore t0^2(1-b)/(e_v e_w) is a positive nonzero rational square, and choose U with that square. Set

    V=U e_v, W=U e_w, p=U a_v/t0, q=U a_w/t0.

Direct substitution gives all three new residuals, without changing any prior witness. This also covers the canonical zero-input witness because it has the same prepared pole input. The source of existence is the published BB product-pole theorem, not an assertion of rational points on a fixed one-parameter slice. The finite fixture (b,t0)=(112/225,15) is independently verified in Carbon's audit at e889273; the general proof above is what justifies the transfer.

## 4. Literal systems and counts

Start at index 30 in the 43-parent and 28 in the 41-parent. Replace the consecutive six old pole slots by U,V,W,p,q, in that order. Every later old coordinate is renumbered downward by one; no other old row uses any deleted slot. Both new systems have coefficient B as the same fixed integer parameter, never a rational witness. 42 has 32 residuals (22 quadratic, 10 cubic) and 40 has 30 (20 quadratic, 10 cubic). Exact independent triangular and ordered-pair expansion at B=1,9,65,257: 1127 and 1125 monomials, respectively, exact degree six, full support, X^4 coefficient one (hence primitive), maximum coefficient length 25 bits on each of these algebraic fixtures. These B values are NOT certified defining.

Rebuild via `node build.mjs /path/to/system-43.json /path/to/system-41.json --write`; see census.json. The builder checks unaccounted old-slot consumers and performs two expansion algorithms. The same parent margins and fixed-parameter algorithms apply, no new effectivity issue. Direct container checkout and full repository CI are blocked by DNS; giant anchor coefficients and the inherited global arithmetic audit remain outstanding. Credit the parent chart/contact/BB work and the prior common-scale chart, and Carbon for his independent audit and rational fixture. This is a genuine sextic width improvement; unrestricted remains 11 and quartic 47 conditional on Alpöge's.
