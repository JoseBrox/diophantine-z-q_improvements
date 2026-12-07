"""Exact finite checks of the 129-variable shift, scalar masks and prime-pattern boxes."""
from fractions import Fraction as Q
from math import comb, prod


POSITIONS = (-39,-25,-24,24,25,39)


def valuation(x, p):
    def at(n):
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        return k
    assert x != 0
    return at(x.numerator)-at(x.denominator)


def residue(x, q):
    return x.numerator * pow(x.denominator,-1,q) % q


def evaluate(coefficients, x):
    value = 0
    for a in reversed(coefficients):
        value = a+value*x
    return value


def lift(coefficients, start, p, digits):
    """Newton lift of a specified simple root, with modular unit denominators."""
    modulus, root = p, start
    target = p**digits
    derivative = [i*c for i,c in enumerate(coefficients) if i]
    assert residue(evaluate(coefficients,root),p)==0
    assert residue(evaluate(derivative,root),p)!=0
    while modulus<target:
        modulus=min(modulus**2,target)
        err=residue(evaluate(coefficients,root),modulus)
        slope=residue(evaluate(derivative,root),modulus)
        root=(root-err*pow(slope,-1,modulus))%modulus
    assert residue(evaluate(coefficients,root),target)==0
    return root


def square_unit_root(unit, p, digits, start=None):
    u=residue(unit,p)
    if start is None:
        start=next(x for x in range(1,p) if x*x%p==u)
    return lift([-unit,0,1],start,p,digits)


def local_box(p,mu,L):
    digits=86
    F=2*p**mu
    eta=lift([Q(9,16)*F,-1-F,1],1,p,digits)
    w=Q(eta,F)
    T=-17-6*L*L/F
    vt=valuation(T,p)
    assert vt==2*valuation(L,p)-mu and vt%2
    # Expand P(h) first, then form its integral divided difference.
    P=[Q(1)]
    for b in POSITIONS:
        root=Q(F*b,25)/T
        P=[x-y*root for x,y in zip([0]+P,P+[0])]
    shifted_difference=[sum(P[k]*comb(k,j)*F**(k-1-j) for k in range(j+1,7)) for j in range(7)]
    equation=[-coef-eta*delta for coef,delta in zip(P,shifted_difference)]
    assert [residue(c,p) for c in equation]==[0,0,0,0,0,-6%p,-1%p]
    h=lift(equation,-6%p,p,digits)
    t0=h*T/F
    t1=t0+T
    assert valuation(t0,p)==vt-mu and residue(t0/(6*L/F)**2,p)==1
    assert residue(t1/t0,p)==1

    def contact(t):
        return prod(25*t-b for b in POSITIONS)

    roots_sq=(F**3*contact(t0)/w,F**3*contact(t1)/(w-1))
    d2=valuation(roots_sq[0],p)
    assert d2==valuation(roots_sq[1],p) and d2%2==0
    dunit=[x/Q(p)**d2 for x in roots_sq]
    d0=square_unit_root(dunit[0],p,digits)
    d1=square_unit_root(dunit[1],p,digits,d0%p)
    u=Q(p)**(d2//2)*(d0-d1)
    assert not u or 2*valuation(u,p)>mu
    selector=F*w*(w-1)/(w-Q(9,16))
    assert residue(selector,p**(digits-2*mu))==1
    assert residue(1-u*u/F,p)==1

    # Minimize the denominator-clearing exponent, then retain U=1 and
    # lift V close to the local square root of 1/(Qclear^2*t0).
    qexp=(-vt+1)//2
    Qclear=p**qexp
    V2=1/(Qclear**2*t0)
    e=valuation(V2,p)
    assert e==mu-1 and e%2==0
    V=p**(e//2)*square_unit_root(V2/Q(p)**e,p,digits)
    realized=Q(1,Qclear**2*V**2)
    assert residue(realized/t0,p**(digits-2*mu))==1
    for shift in (0,T):
        for b in POSITIONS:
            coefficient=Qclear**2*(shift-Q(b,25))
            assert residue(1+coefficient*V**2,p)==1


def main():
    assert all((425+a-b)%193 for a in POSITIONS for b in POSITIONS)
    assert any((400+a-b)%193==0 for a in POSITIONS for b in POSITIONS)
    for p,mu in ((11,1),(13,3),(29,1),(193,1),(337,3)):
        local_box(p,mu,Q(5,p**(mu+1)))
    print("17-shift collision test and five scalar-place Hensel lifts verified, "
          "including the opposite conic roots and square-denominator prime-pattern boxes.")


if __name__=="__main__":
    main()
