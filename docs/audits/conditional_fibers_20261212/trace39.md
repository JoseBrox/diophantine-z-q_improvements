# Independent audit of the 39-variable chord quartic

The Sol 6.2 verifier and research lead found no gap in the replacement gate, the retained-prime comparison, or the shifted integer lift. The review uses the inherited Vojta, Sun and Bhargava–Burungale inputs as stated.

## Soundness

- For `X≠0`, the moving quadrics force `w≠0`. At the fixed inert prime, norms of nonzero elements have even valuation, so the two summands in `N=Nm(J−gamma)+q Nm(w)` cannot cancel. Thus `u=0` is impossible by the first two gate rows without any assumption about `D0`. The last gate row then excludes `G=0`. The inherited inert argument applies because `Y` has odd depth when finite and a tie in `Zg²+2u²` cannot cancel at this prime.
- At a retained simple prime `v(u)=1`, `v(Tp)≤0` gives `v(G)≥2`. The alternating parities force `v(R_*)≥2`, `v(C0)≥1` and `v(Zg)≥1`. If `W` were integral in both slots, the new `Zg` row would give `v(C1²)=1`. With `d≥1` the greatest reference depth, the same row gives `v(C1)≥2−d`. Thus `ell=s+h` has depth `−d` in a maximal slot and no larger pole in the other slot.
- The source gives `a,z,r` integral in both slots at retained integral-input primes. The identity `w(ell+r)=z` gives `v(w)≥d` in the maximal slot. There `h+p_s=ell−r−Dw` has pole depth `d` and `hp_s=a` is integral. If `w` had pole depth `k>d` in the other slot, then exactly one of `h,p_s` would have depth `−k` there. The weighted trace `J` would have depth `−k`, and `Nm(J−gamma)` of depth `−2k` would have the unique lowest valuation in the norm equation. This contradicts that equation, including at a possible zero trace denominator `D0`. Consequently `Nm(w)` is integral.
- The first gate row then gives `v(J)≥1−d` and `v(D0−D1)≥1−2d`. This forces both maximal reference slots. The chord proof's leading flags still apply, and the weaker slope error `2−d` gives exactly the needed `n+2` precision after division by the moving slope of depth `−n−d`. The comparison therefore keeps all the parent’s retained primes.

## Completeness

The shifted polynomial for the index has nonzero linear derivative modulo the selected prime, and the valuations of its root and of the root minus one match the two formal depths. The odd annihilators preserve the parent’s freedom to choose either slot. The reference line and formal logarithm give `W_r−theta_o W_o≡rho_o/4 mod p` at the chosen orientation. In the canonical moving lift, the nonselected slopes contribute `theta_o r_o−r_r` to `J` modulo `p`. The same formula holds at zero by taking `r=1` and approximating `p_s` and `1/p_s` on the respective slots. This gives `v(N)≥1`. Since the formal abscissae are `W_o²` and `W_r²` up to integral errors, the identity `2(rho_o/4)(1+theta_o)=theta_o` gives `v(u+R_*Tr(W))≥2`. This is the needed extra unit of precision in the new `Zg` equation. The regular patches keep the norm and field entries bounded, so `Zg=O(1)` and `G/u²→2` at the prepared places. The physical score retains the parent’s scale and squareclass conditions.

## Exact replays

`independent39.py` imports the independent 40-variable reconstruction from the adjacent 40-variable package and replaces only the two changed residuals and deletion. It reproduces all three fixture digests with 29 quadratic rows, 1,322 monomials, and input quartic coefficient and content both one. The script runs 25 modular evaluations per fixture and accepts a `--receipt` path.

`padic39.py` computes actual elliptic multiples of `R` over both split embeddings at `p=176081`. It lifts the root of two, confirms depth one for both formal multiples from the odd annihilators `(43993,2753)`, and solves the shifted CRT for both orientations. For each orientation it tests two representatives of the prescribed index and inputs `0,1,2,−3`. The test uses an actual contact parameter in the affine chart with `v_p(u)=1`, reconstructs every gate register and uses the local square root of `1−7uD_F/T_p²` for the pole witnesses. In all 16 cases the 29 original residuals vanish to certified depth at least 151. The observed gate depths are `v(R_*)=2`, `v(Zg)=1`, `v(G)=2`, and score depth one. Absolute precision is propagated through the p-adic arithmetic. The illustrative fixture constants serve only to check a local lift.

## Lead review

The [seven-row gate](../../../papers/conditional_few_variables/trace39_20261212/README.md) replaces the eight-row
gate of the [40-variable proof](README.md). My checks included the zero
branch in which the choice \(s=p_s+1, t=-1-1/p_s, h=1/p_s\)
makes \((s-t)h=t^2\) identically even though \(w=0\). For nonzero
input I checked the odd loss of precision in the lower bound on
\(2v(C_1)\). For \(d=1\) rounding is essential. For \(d=2\)
integrality suffices. For \(d>2\) the required precision weakens
as the formal denominator grows. All three ranges give the same
modulus after dividing by the slope. I also checked the shifted
Hensel lift at unequal initial depths. The larger of those depths
is \(d\), so \(v(k(k-1))\le d-1\). The division in the proof
leaves at least two digits before adding the chord error of
valuation at least \(d\). The real and prepared-place estimates
do not require lower bounds for the shifted norm. This is an
internal review of a conditional proof. No illustrative anchor is
claimed to work globally.
