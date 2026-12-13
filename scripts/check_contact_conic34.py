#!/usr/bin/env python3
"""Exact conic-contact, compiler and fixed-norm-slice tests.
These are algebraic/local checks, not full defining witnesses.
"""
from fractions import Fraction as F
import itertools
import math
import json
import sympy as sp

# Symbolic identities over independent proof parameters.
z, l, q, chi, gam, R, V = sp.symbols('z l q chi gam R V')
A=(q*q-(z-l)**2)/(4*l)
y=(q*q-(z+l)**2)/(4*l)
B=chi*A*A/y
T=gam**2*y/chi
S=gam*A
assert sp.cancel(A-y-z)==0
assert sp.cancel((A+y+l)**2-4*A*y-q*q)==0
assert sp.cancel(B*T-S*S)==0
marks=[sg*l+sg2*q for sg,sg2 in itertools.product((-1,1),repeat=2)]
assert sp.cancel(16*l*l*A*y-sp.prod(z-x for x in marks))==0
assert sp.cancel(A*B/(chi*A*y)-(A/y)**2)==0
# Norm identity tested with independent A,B; the reciprocal is exact.
A,B,S,R,V=sp.symbols('A B S R V')
T=S**2/B; Dlt=A*A-S*S; C=A-S
G=(A*R*R-B*V*V)/Dlt; Y=(A*V*V-T*R*R)/Dlt
H=C*C-2*R*V+G*Y
assert sp.cancel(C*C*H-(C*C-R*V)**2+A*B*(Y+S*G/B)**2)==0
assert sp.cancel((Y+S*G/B)/C-(V**2+S*R**2/B)/Dlt)==0

# Literal sparse polynomial fixture. All coefficients are rational;
# clear residuals individually by primitive integer normalization.
X,a=sp.symbols('X a')
field_names='D E lambda f g Z s t L'.split()
field={k:sp.symbols(k+'0 '+k+'1') for k in field_names}
D,E,la,f,g,Z,s,t,L=(field[k] for k in field_names)
A,B,T,R,V,G,Y,Pp,Qp,pp,qp,Kp,Up,Vp=sp.symbols('A B T R V G Y Pp Qp pp qp Kp Up Vp')
xs=(X,a)+tuple(i for k in field_names for i in field[k])+(A,B,T,R,V,G,Y,Pp,Qp,pp,qp,Kp,Up,Vp)
assert len(xs)==34 and len(set(xs))==34

def K(x): return x if isinstance(x,tuple) else (x,0)
def add(*v):return tuple(sum(K(x)[i] for x in v) for i in range(2))
def mul(*v):
    z=(1,0)
    for x in v:
        u,w=K(x);p,q=z;z=(p*u+2*q*w,p*w+q*u)
    return z

def neg(x):return mul(-1,x)
def sub(x,y):return add(x,neg(y))
def sq(x):return mul(x,x)
def nm(x):u,v=K(x);return u*u-2*v*v
def tr(x):return 2*K(x)[0]
rho=(0,1); d=(3,-1); th=(1,1); th_inv=(-1,1); b=mul(2,rho,th_inv)
ell=sp.Integer(227); Theta=ell; chi=15*Theta; mu=1/chi
# The actual gamma of Center 35; other numerical constants illustrative.
gamma=sp.Rational(7**10,1+120*7**10); c=1
rows=[a-(2*X+1)**2]
for pair in [sub(mul(D,sub(D,a)),sq(E)),sub(E,mul(d,sq(la))),
             add(mul(f,g),sq(la),mul(4,add(th,mul(sq(d),th_inv)),la,Z)),
             sub(sq(add(f,g)),mul(16,sq(b),Z,add(la,mul(4,th,Z)))),
             sub(mul(th,sq(s)),mul(L,add(L,a))),
             sub(mul(th,sq(t)),add(mul(L,add(L,mul(2,D))),mul(a,D)))]:
    rows.extend(pair)
y=chi*T/gamma**2;Q=-nm(D);S=gamma*A
u,v=add(s,t),sub(s,t)
J=tr(mul(th,sub(u,f)));M=tr(mul(rho,th,add(u,f)))
Kc=tr(mul(th,sub(v,g)));N=tr(mul(th,add(g,la)))
Phi=mu*A*(B+T)+mu**3*(1+Theta**2*nm(E)+10*c*a*a)
H=(A-S)**2-2*R*V+G*Y
rows.extend([B*T-S*S,(A+y+ell)**2-4*A*y-Q,
             N*R-Kc*Kc-2*Phi,M*V-J*J-Phi,
             A*G+B*Y-R*R,T*G+A*Y-V*V,
             pp*pp-B*Pp,qp*qp-B*Qp,Up*Vp-H,
             (A+Pp)*Up-(A+Qp)*Kp,(A-Pp)*Vp-(A-Qp)*Kp])
assert len(rows)==24
# Independent sparse integer convolution: avoid dense multivariate
# multiplication of a 34-variable polynomial.
out={}
for row in rows:
    poly=sp.Poly(row,*xs,domain=sp.QQ)
    assert poly.total_degree()<=2
    _,poly=poly.clear_denoms(convert=True)
    _,poly=poly.primitive()
    ts=poly.terms()
    for (m1,c1),(m2,c2) in itertools.product(ts,repeat=2):
        mon=tuple(i+j for i,j in zip(m1,m2))
        out[mon]=out.get(mon,0)+int(c1*c2)
out={k:v for k,v in out.items() if v}
degree=max(sum(k) for k in out)
input_x4=out[(4,)+(0,)*33]
content=math.gcd(*out.values())
assert degree==4 and input_x4==16 and content==1
assert all(any(k[i] for k in out) for i in range(34))
ht=max(abs(v) for v in out.values())
fixture={'variables':34,'quadratic_rows':24,'degree':degree,'terms':len(out),
         'primitive_height':str(ht),'height_bits':ht.bit_length(),'input_x4':input_x4,
         'content':content,'nondefining_fixture':True}

# Exact rational arithmetic for local matrix profiles.
def val(x,p):
    x=F(x)
    if not x:return float('inf')
    n,d=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while d%p==0:d//=p;k-=1
    return k

def red(x,p):
    x=F(x);return x.numerator*pow(x.denominator,-1,p)%p

def locsq(x,p):
    x=F(x)
    if not x:return True
    v=val(x,p)
    if v%2:return False
    unit=x/F(p)**v
    return red(unit,8)==1 if p==2 else pow(red(unit,p),(p-1)//2,p)==1

def matrix(A,B,R,V):
    S=g*A;T=S*S/B;C=A-S;D=A*A-S*S
    G=(A*R*R-B*V*V)/D;Y=(A*V*V-T*R*R)/D
    H=C*C-2*R*V+G*Y
    c0=(C*C-R*V)/C;d0=(Y+S*G/B)/C
    assert A*G+B*Y==R*R and T*G+A*Y==V*V
    assert H==c0*c0-A*B*d0*d0
    return T,G,Y,H,c0,d0

g=F(7**10,1+120*7**10);ell=F(227);chi=15*ell;q=F(1,8)
marks=[sg*ell+sg2*q for sg,sg2 in itertools.product((-1,1),repeat=2)]
counts={'A_mark':0,'y_mark':0};pr=[]
for p in sp.primerange(101,1000):
    if any(val(x,p)!=0 for x in (ell,chi,g,1-g,1+g,q,*marks)):continue
    if any(val(x-y,p)!=0 for x,y in itertools.combinations(marks,2)):continue
    pr.append(p)
    for i,mark in enumerate(marks):
        z=mark+p;A=(q*q-(z-ell)**2)/(4*ell);y=(q*q-(z+ell)**2)/(4*ell)
        B=chi*A*A/y;T=g*g*y/chi
        assert B*T==g*g*A*A and (A+y+ell)**2-4*A*y==q*q
        # First two marks are y roots, last two A roots.
        is_A=i>=2
        assert (val(A,p),val(B,p),val(T,p))==((1,2,0) if is_A else (0,-1,1))
        for extra in (0,1,3):
            R=F(p)**((2 if is_A else 0)+extra);V=F(p)**(1+extra)
            T1,G,Y,H,_,_=matrix(A,B,R,V)
            assert T==T1 and H!=0 and locsq(H,p)
            assert val(H,p)==(2 if is_A else 0)
            counts['A_mark' if is_A else 'y_mark']+=1
    if len(pr)==5:break
assert sum(counts.values())==60

# The new A-mark local algebraic endpoint with regular rational probes
# over Q_p (not actual elliptic labels). A p-adic square root exists by
# the checked unit residue and Hensel; no OCR or floating-point tests.
mu=1/chi;Hc=1+ell*ell*F(7,64)+10
regular=None
for p in sp.primerange(101,20000):
    if p%8!=1 or any(val(x,p)!=0 for x in (ell,chi,g,1-g,1+g,q,Hc,*marks)):continue
    if any(val(x-y,p)!=0 for x,y in itertools.combinations(marks,2)):continue
    z=marks[2]+p;A=(q*q-(z-ell)**2)/(4*ell);y=(q*q-(z+ell)**2)/(4*ell)
    B=chi*A*A/y;T=g*g*y/chi;Phi=mu*A*(B+T)+mu**3*Hc
    if val(Phi,p)!=0:continue
    R=F(p)**2;V=F(p);_,G,Y,H,_,_=matrix(A,B,R,V)
    k2=R-2*Phi;j2=V-Phi
    if all(val(x,p)==0 and locsq(x,p) for x in (j2,k2)):
        assert locsq(H,p) and val(H,p)==2
        regular={'p':p,'M':1,'N':1,'v_R':2,'v_V':1,'v_Phi':0,
                 'J_square_residue':red(j2,p),'K_square_residue':red(k2,p),'v_H':2,
                 'scope':'regular abstract probes over Q_p, not actual elliptic labels'}
        break
assert regular

# Simplest known-norm specialization obstruction.
H=F(393);assert H==20**2-7 and locsq(H,2) and locsq(H,7)
assert sp.isprime(3) and sp.isprime(131) and 393%8==1
assert all(pow(7%p,(p-1)//2,p)==1 for p in (3,131))
assert pow(7%5,2,5)==pow((-7)%5,2,5)==4

# The genuine six-mark contacts and actual matrix norm example.
A=F(-99,8);P=(ell*ell-q*q)/(4*A);N=[k*A+P/k+ell for k in (1,3,7)]
B=chi*F(7,3)*N[0]*N[1]/N[2];zeta=A*B
assert P==F(-99935,96) and B==F(-199647120809815,1613664)
assert zeta==F(2196118328907965,1434368)
js=[5,11,13,37,227,431,1223,1619];j=5124885879579895
assert all(sp.isprime(p) for p in js) and sp.prod(js)==j and j%8==7
ss=zeta/j;assert ss>0 and sp.integer_nthroot(ss.numerator,2)[1] and sp.integer_nthroot(ss.denominator,2)[1]
m=2*j;R=F(m,1+17012*m);V=4*R;T,G,Y,H,c0,d0=matrix(A,B,R,V)
assert H>0 and all(H and locsq(H,p) for p in [2]+js)
p=17
assert val(A/B,p)==0 and pow(red(A/B,p),(p-1)//2,p)==p-1
assert val(c0,p)>0 and val(d0,p)==0 and val(B,p)==0
assert val(H,p)==0 and pow(red(H,p),(p-1)//2,p)==p-1
# The reduced projective curve has only the zero vector, by the
# two nonsquare coefficients. Check its first/second quadratic norm
# forms individually over F_17 (no need to enumerate all four entries).
assert all((u,w)==(0,0) for u in range(p) for w in range(p) if (u*u-red(A/B,p)*w*w)%p==0)
assert all((u,w)==(0,0) for u in range(p) for w in range(p) if (u*u-red(H,p)*w*w)%p==0)
terminal={'j':j,'j_primes':js,'local_square_orders':{str(p):val(H,p) for p in [2]+js},
          'obstructing_prime':17,'v_c0':val(c0,17),'v_d0':val(d0,17),
          'score_bits':[H.numerator.bit_length(),H.denominator.bit_length()],
          'scope':'six-mark contact and matrix data, not trace-comparison witnesses'}
print(json.dumps({'sympy':sp.__version__,'fixture':fixture,'matrix_primes':pr,'matrix_profile_counts':counts,
                  'regular_probe_endpoint':regular,'fixed_norm_slice':terminal},indent=2))
