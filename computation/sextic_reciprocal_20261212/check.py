"""Check the correction, shifted pole, separation bounds and CRT exclusions."""
from itertools import product
from sympy import symbols, expand, isprime


def identities():
    a,b,u,y,t,r=symbols('a b u y t r')
    # Field coordinates with r^2=2, via a polynomial remainder.
    v=a+r*b
    k=2*a
    assert expand(v*v+u-k*(v+t)-(u-(a*a-2*b*b)-k*t)-(r*r-2)*b*b)==0
    j,h=symbols('j h')
    assert expand((a+r*b)*(j-r*h)+(a-r*b)*(j+r*h)-2*(a*j-2*b*h)+2*(r*r-2)*b*h)==0
    D,s,U,V,W,p,q=symbols('D s U V W p q')
    m,n,o=k*(U-s),k*(V-s),k*(W-s)
    assert expand(n*o+k*s*(n+o)+D*k**2-k**2*(V*W-s**2+D))==0
    for z,Z,d in ((n,V,p),(o,W,q)):
        assert expand((m-z)*(m+z+2*k*s)-D*(k*d)**2-k**2*(U**2-Z**2-D*d**2))==0
    # The affine native data supply a lift, even if an auxiliary root vanishes.
    e,l,r0=symbols('e l r0')
    assert expand(s*l*s*r0/e - (s**2-D) - s**2/e*(l*r0-e*(1-D/s**2)))==0
    assert expand((s*l/e)**2-(s*l)**2-D*(l*p/e)**2-(s*l/e)**2*(1-e*e-D*p*p/s**2))==0
    assert expand((s*l/e)**2-(s*r0/e)**2-D*(q/e)**2-(s/e)**2*(l*l-r0*r0-D*q*q/s**2))==0


def profiles():
    n=0
    for d in range(1,32,2):
        for val in range(-52,53):
            w=min(val,d-val)
            assert val!=d-val and 2*w<d
            assert min(val,-d-val)<0
            for other in range(-42,1):
                if 2*(w+other)>-d:
                    assert 2*val>-d and other>-d
            n+=1
        for e in range(d,40,2):
            assert len({(-e)%4,(-3*e)%4,(-2*e)%4,0})==4
            for j in range(-13,99):
                if 2*(4*j-5*e)>-d:
                    assert 8*j>9*e
                if 2*(2*j-4*e)>-d:
                    assert 4*j>7*e
                if 4*j-5*e>-d:
                    assert j>e
                if 2*j-3*e>-d:
                    assert j>e
    return n


def crt():
    count=0
    for p in range(11,104):
        if not isprime(p):
            continue
        for a in range(1,p):
            bad={h for h in range(p) if (1+a*pow(h,4,p))%p==0}
            assert len(bad)<=4 and len(bad|{0,1})<p
            count+=1
    return count


if __name__=='__main__':
    identities()
    print('PASS. Signed valuation pairs',profiles(),'CRT leading coefficients',crt())
