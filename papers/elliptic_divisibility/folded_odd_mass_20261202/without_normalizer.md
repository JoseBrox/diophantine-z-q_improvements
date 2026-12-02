# Sixteen coordinates: removing the adjustable square normalization

## Result and retained premises

This is a continuation of [the 17-coordinate folded Lucas-free construction](README.md), with the same five elliptic point charts, the same weighted odd denominator-mass hypothesis (WM), and the same retained Sun–Li arithmetic inputs. In particular use the cyclic carrier, trace-height bound, five-contact exponent-24 height bound, fixed-length Gaussian prime-pattern supplier, coefficient-five 2-Selmer-to-rational-point implication and BB v2 prepared-input theorem specified there. We do not independently establish these inherited inputs or WM.

**Theorem (under these premises).** The folded source has a defining polynomial in **16 total rational coordinates (15 existential)**. The extra square normalization coordinate is eliminated, with a different terminal expression and modified scalar failure fractions, not by specializing the old coordinate to one. The final degree and coefficient height have not been optimized. The sufficiently large fixed index multiplier remains ineffective.

The three points N,Q,T (Q computed as a fixed multiple of its stored preimage chart), H,U, all raw scalar/contact/growth weights, the square scale A, and the folded cover are as in the 17-coordinate paper, §§1–3. We use its actual nine-prime Selmer realization, including the 128 compressed graph cases, the two distinct sets of support markers, and the local movement at the infinity branch. We give the changes to the ordered preparation explicitly. The source-specific arithmetic premises remain visible; this does not establish a non-WM record.

## 1. Normalization by the existing slope

Retain the notation r,L_g,R_0,R_1,t_0,t_1,A and the cover coordinate z. Write S_0 for the fixed core (including 2,3,5,7,17, the bad primes, source and coefficient exceptions); S is S_0 together with both finite sets of marker primes. Choose the marker primes outside S_0 exactly as in the parent. In the definition of rho=kappa r use a fixed additional positive integer multiplier supported on S_0: at 2 use an even positive exponent and at every other core prime an odd positive exponent. The parent normalization makes the scalar squareclass 2 times the scalar support B, disjoint from S_0. Thus at every core prime on canonical integer data v_p(rho) is positive odd. Retain the odd exponents of kappa at the growth markers. No other changes to the scale or its height proof are needed.

Let mu range over the 32 fixed positive products of subsets of {2,3,5,7,17}. These represent all pairs of local squareclasses in Q_2 and Q_7 (exact verification below). Replace the former free square factor by the rational functions

$$
D'=5rR_0R_1L_g(t_0-3)^4,\qquad
D=\mu D',\qquad
J=\frac{D}{16^2(1+D)^2},\qquad
V=\frac{z^2-J}{z^2+J}.
$$

Guard the denominators and J nonzero. There is no quantified parameter in D,J,V. At odd primes outside S, the valuation parity of J is exactly the sum of the four raw parities. At an odd valuation of D outside S_0 one has

$$
v_p(J)=|v_p(D)|>0.
$$

At every odd valuation of J, V is a unit at that prime because z^2 and J have different valuation parity. At positive real canonical data D>0, so 0<J<=1/1024. The point z=-sqrt(J) is strictly inside the real cover interval (-3,0). At this point V=0. Thus the real suppression formerly accomplished by a free square factor is now available from motion of the *existing* cover point.

We use the same four raw rational gates g_s,g_0,g_1,g_infty as in the parent §3. Choose the fixed integer E=1000 and B_core=product(p^E for p in S_0). The core product deliberately excludes the support marker primes. For a field argument a and raw rational gate G set

$$
\mathcal C(a)=\frac{a^2}{1+Ja^2},\qquad
\mathcal G(G)=\frac{(B_{\rm core}\mathcal C(G))^2}
{(B_{\rm core}\mathcal C(G))^2+J}.
$$

All divisions are guarded.

## 2. Forty factors, with a separate scalar failure fraction

Use the parent six scalar component functions with tags k=1,1,1,1,k_s,k_s, the six ordinary comparison tests and their tags (1,1,1,1,528,16), and the single rational growth test C_ell. Set P_s=16(s+2), M_s=4P_s+4; here s is the fixed odd exponent in WM, not a free variable.

For each scalar component a with tag k define

$$
F_k(a)=\frac{a^2}{r^{2k-1}+a^2}.
$$

For that test with raw gate G, include

$$
1+J^{-1}\left[V\,\mathcal G(G)^{M_s}\mathcal C(F_k(a))^{P_s}\right]^2. \tag{S}
$$

For every ordinary or growth test a of tag k use

$$
1+J^{1-4k}\left[V\,\mathcal G(G)^{8k+8}\mathcal C(a)\right]^2. \tag{O}
$$

Use the following routing, with C_ell of tag one included wherever the scalar/growth list is specified:

| Cover branch | Raw gate | Tests |
|---|---|---|
| s | g_s | six scalar components and C_ell |
| 0 | g_0 | six ordinary tests at each slope, normalized by (t_i-3)^(2k+1) |
| 0 | g_0 R_0 | six scalar components and C_ell |
| 1 | g_1 | six ordinary tests at slope one, with the same normalization |
| 1 | g_1 G_1 | six scalar components and C_ell |
| infinity | g_infty | C_ell only |

G_1=F_4(t_1)/(t_1-3)^4 is the equal-degree function of the parent. Compared with 52 factors, delete the twelve ordinary occurrences from branch s. The total is 7+12+7+6+7+1=40. Multiplying the factors in K, put W equal to their product and Theta=Tr(W^{-1}). Guard W,Theta nonzero and impose the same terminal BB equation with b=112J/Theta^2, two free parameters and its finite ordinate.

## 3. Soundness without bounding the odd depths of J

At a good unramified odd prime outside S with d=v_p(J) odd, every nonzero correction in (S) or (O) has odd valuation. Thus every inverse factor is integral with residue 0 or 1. The BB negative-odd-valuation exclusion gives d>0 and v_p(Theta)<d/2. At some common slot the inverse product has valuation less than d/2; every inverse factor in that slot has valuation less than d/2.

At odd d>0 one has v(C(a))=max(2v(a),-d), including zero arguments by the infinite-valuation convention. If a raw gate G is a unit or pole, the outer gate G(G) is a unit outside S. For (S), at such a slot

$$
-d+2P_s v(\mathcal C(F_k(a)))>-d/2,
$$

hence v(F_k(a))>0. At an odd positive valuation n_r=v_p(r), the two terms in its denominator have distinct parity, so this implies

$$
2v(a)>(2k-1)n_r,\qquad v(a)\ge k.
$$

For (O), the old valuation estimate gives v(a)>(k-3/8)d, hence v(a)>=k. The crucial point is that the scalar threshold is measured by **r**, not by d. Thus the fixed precision of the reference comparison is not raised when the folded growth source makes d large.

The eight admissible four-bit patterns in the parent are unchanged. For r odd the scalar and growth lists are active at branch s, or at branch 0 or 1 with respectively R_0 or G_1 a unit, by the parent's A=25 alternative. For every odd negative ell the growth weight has odd parity outside S and C_ell is active (including the infinity branch). The formal-logarithm arguments of the parent therefore give M_beta^k_s | c and log|j|>=L_s(c)/2.

For ordinary extraction omit the variable support of r(1+rho^2), at a cost that will be included in the height estimate. At any remaining prime where L_g is odd, the scale formula gives A=25 modulo p: rho and 1+rho^2 are units and Y=L_g R^(2D_scale) is odd, so W_0 has positive valuation. At A=25 the two finite contact/pole lists have no common nonzero contact or normalizer residue outside the fixed exceptions. R_1 has even valuation at a polar slope. The only possible zero contact common to the slopes is accounted for by R_0 alone. Hence R_0 and R_1 cannot both be odd there. The folding table now precludes either ordinary odd-contact pattern at a prime where L_g is odd and r is a unit. When L_g is even and r is a unit, an ordinary odd contact activates branch 0 or 1. In the omitted zero-contact case of the second slope, even v_p(A) implies that v_p(t_0) is odd; either its zero or its pole supplies the R_0 branch, whose list contains slope one. Thus removal of the ordinary lists from branch s is sound with precisely the enlarged variable exception.

At each retained ordinary contact v_p(beta-n)>=16 by the unchanged Lemma 2.1 and the unit slope normalizer. The total log weight of the additionally omitted primes is

$$
\log\operatorname{rad}(\operatorname{Supp}(r(1+\rho^2)))=O(1+h(r)).
$$

This is charged rather than silently discarded. Both five-contact height inequalities still yield, with N_res=|num(beta-n)|>0,

$$
h(t_i)\ll1+\exp(O(1+h(r)))N_{\rm res}^{24/16}.
$$

All constants are fixed and independent of X, the indices and the large multiplier M. Combine with the parent's scale estimate B^2 << 1+h(A)+h(r), h(A)<=h(t_0)+h(t_1), h(r)<=3h(beta)+O(1), and N_res<=(B+1)exp(h(beta)). Since 24/16<2, absorption and logarithms give

$$
\log B\ll1+h(\beta)\ll1+|c|^{24/k_s}.
$$

Choose k_s with 24/k_s<eta from WM, and then M sufficiently large. The lower bound log B>=L_s(c)/2 contradicts this inequality. Thus n=beta=X^2 is an integer; X is integral. The separate X=0 branch is unchanged.

## 4. Scalar and growth preparation at their variable supports

The parent's scalar normalization, marker profiles, four groups B and growth group G are unchanged. Keep both sets disjoint from S_0. For a fixed integer input, fix r first. At each p in B choose a common deep local formal entry index; use one common multiple m of all these entry indices, of M, and of the other finitely prescribed local entry moduli. Increase its valuations if necessary. Choose a preliminary H=[h_0]P with v_p(h_0/m)=H_p, where H_p>=2 is as large as needed. Choose Q=[c]P with v_p(c/m)=2H_p or 2H_p+1 at that p. The choice of these two successive depths makes v_p(ell) negative even, by the Laurent expansion of the parent §6: its leading order in the local multiplier is the odd number -3s or -3(s+2). Choose H_p beyond that expansion threshold and larger than all local entry depths, (2k_s-1)v_p(r), and the finite open-condition thresholds.

At all other prescribed primes of Supp(rho(1+rho^2)) outside the markers/core, impose the original even-ell parity, and make Q arbitrarily deep at all core primes and the fixed markers. These are simultaneous finite index-valuation conditions: choose the common entry multiple first, then use CRT for the multiplier. There is no requirement of a bounded core index or of a core progression incompatible with the moving reduction orders. The normalization of L_g after Q by the finite marker menu is unchanged.

At a scalar support prime p let n_r=v_p(r)>0 and l=v_p(L_g). Both ordinary raw weights are units by the slope residue prescription. Also t_0-3 is a unit. The actual depth of J is consequently d=n_r+l, positive odd. It is fixed before T, the slope and the cover point. The depth of Q in either formal slot is at most 3H_p+1, and the leading expansion ensures ell has a pole. The bound from the ordinate components gives l<=3(s+2)(3H_p+1)+1, including a possible marker multiplier. In particular

$$
d\le14(s+2)H_p.
$$

All six scalar arguments have valuation at least H_p: for the ratio this follows from the isometric formal logarithm and the chosen difference of index valuations; for the components use the integral unramified basis. Thus v(F_k(a))>=H_p whenever the argument is nonzero. Its clip has valuation at least 2H_p. The active (S) correction has valuation at least -d+4P_s H_p>0. This proves passing at both slots without any bound on the local entry order or on the even part of the growth weight.

At B and G choose T=[j]P so deep that v(C_ell)>=d at every such prime. At G the actual depth d=v_p(5r L_g) is known once Q is fixed, because both ordinary weights and the slope normalizer will be units there; at B it is the value just computed. For fixed Q the formal convergence T->O makes C_ell tend to zero, so these depths are available. Also preserve the parent's open conditions and choose T so the cross-coefficient independence holds. The proof of the latter is unchanged: Q and L_g are fixed and h(R) becomes unbounded. All three roots and the scale are fixed before the nine contact primes. No growth point is moved after the scale is chosen.

## 5. Bounded core depths by the fourth-power rescaling

This step replaces the old weak approximation in the extra variable q. Write p in S_0. On canonical data rho has positive odd valuation, so the scale formula gives

$$
v_p(A)=2v_p(5)
$$

by the distinct parity of W_0^2 and rho (also at 2). Choose the polar slope depth nu=-v_p(t_0)>v_p(A) and sufficiently large for the finite source congruences. At such a slope

$$
v_p(R_0)=\nu,\quad v_p(R_1)=2\nu-6v_p(A),\quad
v_p(D')=v_p(5rL_g)-6v_p(A)-\nu. \tag{1}
$$

The subtraction of nu in the last formula is the reason for the fourth power of the slope normalizer.

Choose Q at the previous stage sufficiently deep at each fixed core prime that the first two terms of the last expression in (1) have arbitrarily large positive sum. This is possible even at the ramified and bad places by entry into sufficiently deep formal groups and the Laurent expansion; the finite normalization menus only change valuations by bounded amounts. Choose nu by the last equality so v_p(D') is 40 or 41, with whichever choice makes nu have the parity of v_p(D_eta) (odd at 2, even elsewhere in S_0). The depth nu can be as large as necessary for the source Gaussian congruences. The integer Lambda clearing the nine fixed positions may be taken with bounded valuation at each core prime because v_p(A) is fixed there. Thus w_0 in the prime-pattern denominator D_eta Lambda^2 w_0^2 can have exactly the required integral valuation. The prime numerator u is a unit at the core primes, as in the source prime congruences. Impose exact valuations by finite CRT congruences on w_0. This selection is after Q,T,A are fixed and before applying the prime theorem. No bounded local depth of Q is assumed.

The core primes used for these polar conditions do not include the scalar/growth markers. Those markers retain their support-sign prescriptions with unit slope. The actual nine-prime graph, all its support and normalizer exclusions, and its finite prime-pattern realization are the same as in the parent §7. At the variable denominator primes D_0 and its auxiliaries require a polar slope as in that proof. These primes avoid the support of r,L_g,A and the fixed coefficients. Equation (1) gives v_p(D')=-nu there, so the compression D/(1+D)^2 has depth d=nu (odd), not 3nu. At an ordinary selected prime the normalization t_0-3 is a unit and d=1. These assertions also apply to the zero contact I_0.

At core primes v_p(mu) is either 0 or 1. After the squareclass menu choice, all core depths of J therefore lie between 32 and 42, inclusive. Choose mu so J is a local square at 2 and 7; its possible local classes are exactly those of mu D'. No other local squareclass is needed. This choice is made after the slope, before the final cover movement, and does not change any exterior valuation. In particular the 128-case Selmer computation for the folded cover is untouched.

## 6. All-integer terminal completeness

Use the parent Selmer-to-rational-point and simultaneous movement proof, now with the real open arc chosen near z=-sqrt(J). At a singleton branch the active gate is a unit; at infinity only the infinity gate is a unit. All other branch gates can be made arbitrarily deep by the odd progression on the cover (the raw data and J are now fixed).

At B and G the active scalar/growth tests pass by §4; the other branches are suppressed by movement. At an ordinary selected prime, d=1 and the ordinary normalized tests meet their tags in the designated slot by the original exact reference multiplication U=[n]H and formal truncation proof. Both slope normalizers are units. The scalar/growth gates of that branch have valuation at least one, so the outer gate has valuation at least three. Inactive scalar fractions need no control on their raw poles: their clip valuation is at least -d, and M_s=4P_s+4 makes their corrections positive. Similarly the exponent 8k+8 suffices for (O).

At a variable denominator prime, d=nu. Both slope normalizers have pole depth nu (A is a unit). With the preliminary reference and U neighborhoods fixed before the slope, take nu sufficiently large so each ordinary normalized argument has valuation at least k d in both slots. This is possible with normalization exponent 2k+1. At branch 0 the extra R_0 gate has valuation nu, giving outer gate depth 3nu. The same worst-case clip lower bound -d and the stated gate exponents suppress every scalar/growth correction. At other branches suppression follows from cover movement. Thus every exterior odd prime has inverse product residue one in at least one slot, and the other slot has residue zero or one (at an inert prime the residue trace is two). Its Theta is a unit, and b has positive odd valuation. By the parent's exact squareclass identities there are no other exterior odd primes. Even J valuations give even b valuations regardless of Theta.

It remains to check core primes, including even depths at 2 and 7. At an odd core depth the clip bound is -d and V is a unit. At 2 and 7, J is a local square and -1 is not a square in either completion of K there: Q_2(sqrt(2)) does not contain sqrt(-1), and 7 splits with -1 nonsquare in Q_7. Hensel's lemma gives v(1+Ja^2)<=2v_p(2) in the tied-valuation case (otherwise -1 would be a square). Hence universally

$$
v(\mathcal C(a))\ge-d-2v_p(2),\qquad
v(V)\ge-2v_p(2)
$$

at these two primes. The outer gate has valuation at least 2(E-d-2v_p(2))-d, since its squared numerator then has strictly greater valuation than J. With E=1000, d<=42 and the stated exponents, every correction has valuation at least d+4. This holds in both slots and also at all the odd core depths. Therefore Theta has the valuation of 2 at 2 and 7, and is a unit at every odd core depth. At the other even core depths parity already suffices. The resulting b has square reduced denominator, v_2(b)=2+v_2(J)>=34 and local squareclass 7 at 2; v_7(b)>0. Near the real point z=-sqrt(J) inside (-3,0), V tends to zero, all clip denominators are nonzero and W tends to 1. Thus b tends to 28J, with 0<28J<1. The same simultaneous odd progression attains a real open subarc and all the local cover depths. The guards remain nonzero by positivity of the real denominators or by avoidance of finitely many points. We may therefore apply the BB prepared-input theorem to the actual terminal b.

This proves completeness without using a free square normalizer. In particular at the core primes it is essential to prescribe (1) before taking the prime-pattern counting limit; fixing a bounded Q depth there would not be legitimate, since its moving reduction-order lcm can have unbounded core valuations.

## 7. Compiler and census

The finite algebra and nonzero-guard compiler are those of the parent and Sun–Li §13. Replace only the indicated rational functions, factor list, fixed multipliers, scalar tags and routing. All additional roots remain finite choices and the finitely many mu branches are a product of the associated defining polynomials. Fixed index multiples, prime choices and local progression parameters in the proof are not ordinary polynomial variables. The zero-input factor is unchanged.

| Component | Ordinary coordinates |
|---|---:|
| Input | 1 |
| Five elliptic point blocks | 10 |
| Slope | 1 |
| Folded cover coordinate | 1 |
| Two BB parameters | 2 |
| Finite-algebra selector | 1 |
| Total | **16** |

The terminal square normalization has no additional ordinary coordinate. This is an unrestricted-degree existence family under WM and the inherited premises; the final degree and coefficient-height bounds have not been evaluated. The exact local arithmetic checker covers all 32 local squareclass pairs and 175576 integer valuation fixtures; the parent 128 Selmer cases were replayed independently. These computations do not prove the external arithmetic inputs or WM.

## 8. WM audit: a full-depth theorem, and the remaining parity obstruction

The following new estimate does not need WM. Use the same fixed odd s and both weights ell_1=y_0^s+y_1^(s+2) and ell_2=y_0^s+2y_1^(s+2). Write

$$
D_i(c)=\sum_{p\notin S}\max(0,-v_p(\ell_i))\log p
$$

for the full negative denominator mass (a zero weight has zero contribution). Let a_p(c) be the maximum formal depth over slots. At each retained p with a_p>0, the integral basis gives min(v_p(y_0),v_p(y_1))=-3a_p. The minimum of the valuations of y_0^s and y_1^(s+2) is therefore at most -3s a_p. If they differ, the two sums have that minimum, since 2 is a unit. If they tie, their difference is y_1^(s+2); the two sums cannot both have strictly larger valuation. This proves, at every such p, that the sum of their full negative masses is at least 3s a_p log p. The full-denominator asymptotic from [the all-depth tradeoff](../all_depth_growth_tradeoff_20261125/README.md), with q=hat h(P)>0, now gives

$$
D_1(c)+D_2(c)\ge3s\,q c^2-o(c^2).
$$

Thus there is a quadratic-order **full** mass available in a fixed menu of two rational weights, without an odd-depth or simple-prime conjecture. This does not yield WM for a fixed choice, nor does it show that the full mass can be read by the parity-based amplifier.

Indeed a local replacement of WM by the full-mass estimate alone fails even on the actual cyclic group. Fix any good unramified odd p outside S and a common formal entry index m for all its slots (m can include the fixed multiplier M). Along c=m u with u tending p-adically to zero, the formal logarithm is u times the fixed nonzero local logarithm. For the short j=1728 model the ordinate in logarithm coordinates has leading term of order -3 and remainder O(u). In the rational basis, either y_1 has a nonzero leading coefficient and ell has leading order -3(s+2), or that coefficient is zero and the nonzero y_0 leading term gives order -3s. Both orders are odd. Thus for all sufficiently deep u, v_p(ell) is a fixed integer minus a positive odd multiple of v_p(u). One can choose arbitrarily deep u with v_p(ell) negative even, by selecting the parity of v_p(u). CRT supplies this choice simultaneously at any finite list of fixed primes, with actual integer indices c. At each such prime the full depth is arbitrarily large but the present odd-growth detector makes no charge. This is a rigorous obstruction to a pointwise all-depth estimate from this fixed weight. It is not a global counterexample to WM: other primes may supply all the requisite odd mass.

A weaker sufficient arithmetic target for this construction is the following input-sensitive domination condition, for some fixed scalar precision k and the same fixed weight:

$$
\inf_{\substack{|c|\ge C,\ \ell(c)\ne0,\ X\in\mathbb Q^\times\\
M_{\beta}^{\,k}\mid c}}
\frac{L_s(c)}{1+h(X^2)}\ \longrightarrow\ \infty
\quad(C\longrightarrow\infty),
$$

where M_beta is the scalar five-contact odd radical and an empty infimum is +infinity. The same condition along all multiples of a fixed nonzero integer suffices by including that integer in M. The height contradiction in §3 proves this assertion directly; WM implies it for sufficiently large k. Neither this weaker uniform condition nor a Diophantine full-depth charge satisfying the earlier height budget has been proved here. Primitive-divisor existence does not give the needed odd-depth weight. Hence the 20-variable non-WM family and 22/24 alternatives remain separately qualified; no unconditional elimination of WM or new non-WM bound is claimed.
