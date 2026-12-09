"""Finite exact regressions for the fixed-squareclass Hasse obstruction."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

FIXTURES = (
    (7, 1033, 395, 383, 234, 342), (15, 3529, 903, 1331, 1315, 141),
    (23, 7753, 1638, 413, 449, 392), (31, 2281, 603, 117, 534, 422),
    (39, 6673, 1153, 1195, 2138, 532), (47, 1297, 307, 376, 362, 46),
    (55, 7489, 1957, 3113, 3385, 1698), (71, 1009, 291, 149, 468, 149),
    (79, 2521, 793, 123, 894, 445), (87, 1657, 132, 616, 632, 357),
)


def prime_factors(number):
    factors=[]
    for p in range(2, isqrt(number)+1):
        if number%p==0:
            factors.append(p)
            while number%p==0:
                number//=p
    if number>1:
        factors.append(number)
    return factors


def check(d, ell, eta, sigma, rho, g):
    n=d
    e=n*n-d
    assert ell%8==1 and prime_factors(ell)==[ell] and n*n%ell!=4*d%ell
    assert not any(d%(p*p)==0 for p in prime_factors(d))
    assert all(pow(p,(ell-1)//2,ell)==1 for p in prime_factors(6*d*e))
    assert (eta*eta-e)%ell==(sigma*sigma-3)%ell==(rho*rho-d)%ell==0
    assert pow(rho,(ell-1)//2,ell)==ell-1
    assert (g**4*(n-eta)-rho*(2+sigma))%ell==0
    B=(1+g)*pow(eta*(1-g),-1,ell)%ell
    for t0 in range(1,100):
        if gcd(t0,1-e*B**2)!=1:
            continue
        real=ell*t0**2-e*B**2-1
        coeff=2*B
        q=real**2-e*coeff**2
        assert q==(ell*t0*t0-e*B*B+1)**2-4*ell*t0*t0 and q%ell!=0
        u=Fraction(real**2+e*coeff**2,q)
        v=Fraction(2*real*coeff,q)
        assert u*u-e*v*v==1
        h=u-n*v
        C=-2*e*v*h
        # All quotients below are exact rational numbers.
        for t1 in (-2,1,3):
            m=1+ell*t1*t1
            b=2*t1
            L=1-ell*t1*t1
            assert m*m-ell*b*b==L*L
            J=q*q*L*L
            N=q*q*(n*L*L+C*m*m)
            assert N==q*q*(m*m*(n*(h*h+d*v*v)+2*d*h*v)-n*ell*b*b)
            assert J==q*q*(m*m*(h*h+d*v*v+2*n*h*v)-ell*b*b)
            assert N.denominator==1
            assert (N.numerator-2*J*rho)%ell==0
    # Both conic branches; include boundary a=0, b=0 and τ nonsquare.
    J=1
    N=2*rho
    A=N*N-d
    a=(d+3)//2
    c=(d-3)//2
    for U,V,tau,xsign in product(range(5),range(5),(1,rho),(-1,1)):
        if U==V==0:
            continue
        y=tau*(U*U+3*d*V*V)
        z=tau*(U*U-3*d*V*V)
        t=2*tau*U*V
        x=xsign*rho*z
        assert (x*x-d*y*y+d*A*t*t)%ell==(z*z-y*y+3*d*t*t)%ell==0
        f=[(a*y-c*z+i*3*d*t)%ell for i in (-1,1)]
        gpair=[(N*y-x+i*A*t)%ell for i in (-1,1)]
        assert f==[3*tau*(U+i*d*V)**2%ell for i in (-1,1)]
        k,alpha=(N*pow(2,-1,ell),6*d) if xsign==1 else (3*N*pow(2,-1,ell),2*d)
        assert gpair==[k*tau*(U+i*alpha*V*pow(N,-1,ell))**2%ell for i in (-1,1)]
        f0=next(x for x in f if x)
        g0=next(x for x in gpair if x)
        assert pow((f0*g0)%ell,(ell-1)//2,ell)==ell-1


if __name__=='__main__':
    for fixture in FIXTURES:
        check(*fixture)
    print('Checked 10 fixed squareclasses, auxiliary-prime constraints, norm identities and both local tangent branches.')
