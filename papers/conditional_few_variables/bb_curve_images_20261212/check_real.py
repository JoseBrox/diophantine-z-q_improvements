"""Exact small chart substitutions illustrating the three real signs."""
from fractions import Fraction as Q
from math import prod

q = 29
eps = Q(1,10**18)


def smooth(x,F):
    # r=10, gamma=1, P1=(11,-11/2).
    y = (F*(5*(x-9)+x-10)-Q(11,2)*(x-10))/(x-10-F*(x-9))
    G = (y+5)*(x-9)+x-10
    assert (x-10)*(y+Q(11,2)) == F*G
    L = (5-x-y)/G
    l = {i:(x-i)*(y-i)/G for i in range(1,5)}
    c0 = prod((10-i)*(-5-i) for i in l)
    u = 5*q*c0*prod(l.values())/L**3
    a = l[1]*l[2]/L
    assert L*u == 5*q*c0*a*(a+3*l[3]+l[1])
    return u,L


def compact(x,F):
    D = F**2+1
    M = (3*(F**2-1)+8*F)/(5*D)
    assert abs(M)<=1
    return 5*q*D*prod((x+i)*(x-M-i) for i in (2,3,4)),D


def quartic_ratio(chart,x,F):
    u,L = chart(x,F)
    # Independent example coefficients for the two scalar slot polynomials.
    c = 1/u
    A,B = (1+c*n+3*c**2*n+c**3*n**4+q**2*c**4*(n+1)**4 for n in (1,2))
    kappa = q if chart is smooth else q**2
    T = u+(A+B)/(A*B+kappa)
    Ds = u*((A-q)*(B-q)+(kappa-q*q))/(A+B)
    assert (T-u)*(q*u+Ds)==u
    assert abs(T/u-1)<Q(1,1000)
    return 7*u*L/T**2


def check():
    for F in map(Q,(2,4,9,13,35)):
        for chart,root,third in ((smooth,Q(1),10-Q(1,2)/(F-1)+eps),
                                 (compact,Q(-2),1/eps)):
            a,b,c = (quartic_ratio(chart,x,F) for x in (root-eps,root+eps,third))
            assert min(a,b)<0<1<max(a,b)
            assert 0<c<1
        for ell in (2,4):
            shifts = [(3*i+i*i)*F+i*q for i in range(1,9)]
            vals=[]
            for z in (shifts[0]-eps,shifts[0]+eps,1/eps):
                c = Q(5,q)/prod(z-d for d in shifts)
                W,V = ((1+c*n+c*c*(n+1))**2 for n in (1,3))
                A,B=(1-W)/c,(1-V)/c
                T = 1+c*(W+V)/(1+W*V) if ell==4 else q*(1-A-B)/(q*F**4+A*B)
                vals.append(7*c*F**(2*ell)/T**2)
            assert min(vals[:2])<0<1<max(vals[:2]) and 0<vals[2]<1
    print("60 exact sign and gate illustrations passed, with no defining specialization.")


if __name__=="__main__":
    check()
