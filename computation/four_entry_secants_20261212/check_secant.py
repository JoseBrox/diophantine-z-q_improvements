"""Audit the rational formulas in the four-entry secant chart and the gate weights."""
import sympy as sp


def zero(expr):
    assert sp.cancel(expr) == 0


def chart():
    s,t,h,a,b,D = sp.symbols('s t h a b D')
    q=h+s+t
    m=D*(a+b)-h*(s-t)+t*t
    r=a*q-b*h
    w=1-a*q*(s-t)+D*a*b
    P=(q-s)**2+D*(a+b)
    zero(P-h*q-m)
    zero(D*a*a+s*s*a-1+w-a*m)
    zero(a*q*q-b*P-q*r+b*m)
    zero(q*s-D*(a+b)-s*s-q*t+m)
    zero((b-a)*q-b*s-b*t+r)

    q=sp.Symbol('q')
    P=(q-s)**2+D*(a+b)
    h=P/q
    t=q-s-h
    zero(D*(a+b)-h*(s-t)+t*t)
    zero(q*(a*q-b*h)-(a*q*q-b*P))
    zero(1-a*q*(s-t)+D*a*b+D*a*a+s*s*a-1)
    zero(q*s-D*(a+b)-s*s-q*t)
    zero((b-a)*q-b*s-b*t+(a*q-b*h))
    zero(D*b*b+t*t*b-1-(D*a*a+s*s*a-1)+(s-t)*(a*q-b*h))
    assert sp.expand(P.subs({q:0,b:0}))==s*s+D*a
    zero(a*P.subs({q:0,b:0})-(D*a*a+s*s*a-1)-1)
    zero((q*s-D*(a+b)-s*s+P).subs(q,0))
    zero((D*b*b+s*s*b-1).subs({b:-1/(D*a)})-(D*a*a+s*s*a-1)*(-1/(D*a*a)))


def gate():
    y,E0,E1,E2,H,bn,az,N,F0,G0,F1,G1,F2,G2 = sp.symbols(
        'y E0 E1 E2 H bn az N F0 G0 F1 G1 F2 G2')
    c=1/y
    # E0,E1,E2,H,N denote the stored errors, multiplied by c.
    R=bn+c*az
    M0=y*E0**2-E1**2
    M1=y*H**2+E2**2
    M2=y*bn**2+2*bn*az+c*az**2-N**2
    zero(M2-y*R**2+N**2)
    V0=1+c*E0**4-c**3*E1**4+c**2*G0**2+c**4*F0**2
    V1=1+c*H**4-c**3*E2**4+c**2*G1**2+c**4*F1**2
    V2=1+c*R**4-c**3*N**4+c**2*G2**2+c**4*F2**2
    v0,v1,v2=y*V0,y*V1,y**2*V2
    zero(y**2*v0-y**3-M0**2-2*M0*E1**2-y*G0**2-c*F0**2)
    zero(y**2*v1-y**3-M1**2+2*M1*E2**2-y*G1**2-c*F1**2)
    zero(y*v2-y**3-M2**2-2*M2*N**2-y*G2**2-c*F2**2)


def correction():
    y,u,a,b,P,Q,S,I,J=sp.symbols('y u a b P Q S I J')
    r=sp.sqrt(2)
    A=a+r*b
    k=2*a
    t=(u-a*a+2*b*b)/k
    V=A+u/A
    vo,vp,vq,tt=y*A,y*P,y**2*Q,y*t
    kk=y*k
    zero(kk*tt+vo*(y*(a-r*b))-y**2*u)
    W=(vo+tt)*vp*vq/y**2
    zero(W-y**2*(A+t)*P*Q)
    inv=k/(V*P*Q*S)
    zero(inv*S*W-y*vo)
    zero(kk*(u+I/k)-(kk*u+y*I))
    # For the specified chart the stored ordinary trace is scaled by kk.
    zero(kk*(1+1/y/(V*P*Q))-kk-y*vo/W)


if __name__=='__main__':
    chart()
    gate()
    correction()
    print('PASS. Forward and inverse secant identities, exceptional fibers, all three gate weights, both reciprocal traces.')
