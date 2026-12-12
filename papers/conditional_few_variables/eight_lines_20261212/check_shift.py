"""Check the cubic common multiplier for the reference translation."""
from itertools import product

from sympy import Poly, QQ, cancel, diff, expand, rem, symbols


def symbolic():
    s, b, t, z = symbols("s b t z")
    D = (z**2-t**4)/4
    f = (b-s**2)/(2*D)
    f0 = (z-t**2)/(2*D)
    beta = (4*D-t**4)/(2*z*t**3)
    alpha = -z/t - beta*t**2
    g = b + alpha*s + beta*s**3
    I = -s*t*(s+t)-2*D*(f0*s+f*t)
    C = 2*D*f*f0+f*t**2+f0*s**2-2
    assert cancel(I+s*z+b*t) == 0
    assert cancel(2*D*C-b*z+s**2*t**2+4*D) == 0
    for sign in (-1, 1):
        assert cancel(g.subs({s:sign*t, b:sign*z})) == 0
        assert cancel((diff(g,s)+2*s**3/b).subs({s:sign*t, b:sign*z})) == 0
    relation = b**2-s**4-4*D
    def normal(expr):
        return cancel(rem(expr, relation, b))
    source = [(1, 1), (I, s**2-t**2), (I**2, (s**2-t**2)**2), (C, (s+t)**2)]
    out = []
    for num, den in source:
        v = normal(g*num)/den
        poly = Poly(cancel(v), s, b, domain=QQ.frac_field(t,z))
        assert max(i+2*j for i,j in poly.monoms()) <= 3
        assert normal(poly.as_expr()*den - g*num) == 0
        out.append(poly.as_expr())
    assert normal(out[0]*out[2]-out[1]**2) == 0
    assert normal(D*out[3]**2+out[2]*out[3]-out[0]**2) == 0
    m = normal(g*g.subs(b,-b))
    assert Poly(m,s,domain=QQ.frac_field(t,z)).degree()==6
    assert normal(m-g*g.subs(b,-b)) == 0
    X,Iu,Cu,Bp,Bm=symbols('X Iu Cu Bp Bm')
    B=Bp*Bm
    linear = X**2*Iu**2*out[0]-2*X*Iu*B*out[1]+B**2*out[2]
    product = Cu*Bm**2*out[3]
    assert normal(linear*(s**2-t**2)**2-g*(X*Iu*(s**2-t**2)-B*I)**2)==0
    assert normal(product*(s+t)**2-g*Cu*Bm**2*C)==0
    print("Cubic identities, translation, generic guard and both numerator clearings passed.")


def weights():
    total = 0
    maximum = 0
    for V in (0,1,3,7):
        triples = list(product((0,2*V), (0,V), (-10**7,-47,-1,0,V)))
        for a,b in product(triples, repeat=2):
            S = sum(a)+sum(b)
            dep = [4*i+3*j+4*k for i,j,k in (a,b)]
            A = [26*V+d for d in dep]
            D = [24*V+d for d in dep]
            J = max(sum(A),sum(D)+4*V)
            K = max(sum(D),A[0]+D[1],A[1]+D[0])
            twice = 8*V+max(8*V+2*K,4*V+2*J)+20*V
            assert twice==2*(68*V+sum(dep)) <= 2*(82*V+2*S) <= 196*V
            if V==1:
                maximum=max(maximum,twice//2)
            total+=1
    assert maximum==98
    assert 1+128*maximum == 12545
    print(total,"signed-depth checks, determinant degree bound",1+128*maximum)


if __name__ == "__main__":
    symbolic()
    weights()
