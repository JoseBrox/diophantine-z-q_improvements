# Translated point chart for the first-order gates

The [implementation](translated.py) represents the same guarded affine
points as the [complete source](../../papers/contact_heights/ordinary_contact_conic_20261206/complete_source.md)
after the reference-ratio equations are imposed. It exposes the reciprocal
abscissa $f=1/x$ and slope $S=y/x$ to those equations. The affine abscissas
and ordinates can also be reconstructed. The [exact checker](check_translated.py)
compares all four coordinates with the elliptic group law over
$K=\mathbf Q(\sqrt2)$, including torsion translates and rejected fibres.

**Reference.** Write $D=(9+5\sqrt2)^2$, $P=(a,ac)$,
$c=32+20\sqrt2$, and $\delta=a-c^2=-1817-1285\sqrt2$. In particular
$a\delta=D$. The three field variables $u,w,v$ obey
$$
             auw=1,\qquad v(v-a(u+w)-2c)=\delta .
$$
They are all units. Set $S=v-c-au$, $T=aw-v+c$. The reconstructed points
are $H=(v/u,Sv/u)$ and $H'=(v/w,Tv/w)$. Their abscissas have sum
$(v-c)^2-a$ and product $av^2$. The line $Y=(v-c)X-av$ contains
$H,-P,-H'$. Its cubic intersection has these three roots with multiplicity,
so $H'=H-P$. Conversely, use the line through $H$ and $-P$ with slope
$\mu=(y(H)+ac)/(x(H)-a)$ and set $v=\mu+c$, $u=v/x(H)$ and
$w=v/x(H-P)$. The cubic intersection recovers both field equations.
The underlying reference chart omits exactly $O,(0,0),P,P+(0,0)$.
Each is already excluded in the source, including $P+(0,0)$ because its
translate is $(0,0)$. The guard $v-au\ne0$ removes $H=-P$ and ensures
the original chord denominator is nonzero. The two guards $S,T\ne0$
exclude the remaining zero ordinates, including the two nonzero-abscissa
two-torsion points or their translates by $P$. These guards and the unit
identities justify all displayed divisions.
[Three-coordinate reference theorem](../../papers/elliptic_charts/three_coordinate_reference_20261115_v40.tex)

**Ordered pair.** For each pair use $s,t,F,G,h,j\in K$ and put
$\pi=h+s+t$. The four equations are
$$
 j=\pi F=Gh,\qquad D(F+G)=(s-t)h-t^2,\qquad 1=j(s-t)-DFG .
$$
They imply $DF^2+s^2F=DG^2+t^2G=1$. Thus $F,G$ are units and
$U=(1/F,s/F),V=(1/G,t/G)$ lie on the curve. In particular their
abscissas can also be evaluated as $DF+s^2,DG+t^2$. The guard
$F-G\ne0$ enforces both affine chord denominators after translating by
$(0,0)$ or undoing that translation. Set $\mu=h+t$, $A=h\pi$.
Direct coefficient comparison gives
$$
 Z^3-DZ-(\mu Z+Dj)^2=(Z+DF)(Z+DG)(Z-A).
$$
The line on the left passes through $U+(0,0)$ and $-(V+(0,0))$.
Negating the third intersection therefore yields
$$
 Q=U-V=(A,-\mu A-Dj)=(h\pi,h n),\qquad n=-(h+t)\pi-DG .
$$
Conversely, from a guarded pair set $F=1/x(U)$, $G=1/x(V)$,
$s=S_U$, $t=S_V$, $h=(s+t)F/(G-F)$, $j=Gh$. Substitution in the
curve equations gives the four displayed quadrics. This is the
$\beta=1$ specialization of the
[v65 translated-secant theorem](../../papers/quartic_existence/quartic_abc68_20261117_v65.tex).

**Nonvanishing in the assembled system.** For each $i$, the reference
ratios are imposed by $r_i s_i=S$ and $r_i' t_i=T$ (apply conjugation
after forming the second quotient). Since $S,T\ne0$, both $s_i,t_i$ are
nonzero. Thus $U_i,V_i$ have nonzero ordinates. The explicit guard
$h_i\ne0$ makes $\pi_i\ne0$ by $\pi_iF_i=G_i h_i$, proving nonzero
abscissas for all four differences. For $i=1,3,4$, the additional guard
$n_i\ne0$ forces the difference ordinate nonzero. For $i=2$, the scalar
quotient satisfies $r n_2=S\pi_2$. Its right side is nonzero, so the
same conclusion follows. These implications eliminate redundant inverse
witnesses while proving every source guard. The [direct-field gate
implementation](gates.py) imposes the stated ratios. A point chart used
without those consuming equations would have to restore the corresponding
ordinate guards.

The checker exercises two canonical cyclic tuples and an independent
tuple with signed torsion translates, giving 42 comparisons of complete
point records. It also verifies the explicit or ratio-dependent rejection
of each two-torsion difference and the reference exceptions. Run
`python3 -B check_translated.py` in this directory.
