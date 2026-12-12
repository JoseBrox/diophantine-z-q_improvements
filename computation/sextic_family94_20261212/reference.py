"""Projected translated reference over Q(sqrt(2)). Uses exact arithmetic only.

Call reference_rows() for primitive integer equations on the original labels
S=x17+sqrt(2)x18, T=x99+sqrt(2)x100, F2=x50+2sqrt(2)x51,
B2=x19+2sqrt(2)x20. abscissa() gives a pair of cubic polynomials
over Q representing x(H). The two squares are physical, with no weight.
Run this module directly to verify the two ideal containments.
"""
from functools import lru_cache
from pathlib import Path
import json
from itertools import combinations_with_replacement
from math import gcd,lcm
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

K=QQ.algebraic_field(sp.sqrt(2))
rt=K.from_sympy(sp.sqrt(2))
D=K(11)-K(6)*rt
x0,y0=K.one+rt,K(2)*rt
slope=(K(3)*x0*x0-D)/(K(2)*y0)
u=slope*slope-K(2)*x0
r=(slope*(x0-u)-y0)/u
assert r and u and r*r==u-D/u and y0*y0==x0**3-D*x0
def coeffs(v):
    seq=[sp.Rational(x) for x in v.to_list()[::-1]]
    return tuple((seq+[sp.Integer(0),sp.Integer(0)])[:2])

# Represent a polynomial in S,T by exponents with coefficients in K.
def add(d,k,v):
    if not v:return
    q=d.get(k,K.zero)+v
    if q:d[k]=q
    else:d.pop(k,None)

@lru_cache(None)
def reduce_power(i,j):
    if min(i,j)<2:return {(i,j):K.one}
    # Q=(2u+ST)^2-r^2((S+T)^2+4u). Its leading monomial is S^2T^2.
    rule={(2,0):r*r,(0,2):r*r,(1,1):K(2)*r*r-K(4)*u,(0,0):-K(4)*D}
    out={}
    for (a,b),c in rule.items():
        for k,w in reduce_power(i-2+a,j-2+b).items():add(out,k,c*w)
    return out

def multiply(f,g):
    out={}
    for (i,j),v in f.items():
        for (a,b),w in g.items():
            for e,h in reduce_power(i+a,j+b).items():add(out,e,v*w*h)
    return out

XH={(2,1):-K.one/(K(2)*r),(2,0):K.one/K(2),(1,0):(r*r-K(2)*u)/(K(2)*r),(0,1):r/K(2)}
f={e:q/D for e,q in XH.items()}
add(f,(2,0),-K.one/D)
b={(j,i):(v if (i+j)%2==0 else -v)for (i,j),v in f.items()}
generators=({(1,0):K.one},{(0,1):K.one},multiply(f,f),multiply(b,b))

@lru_cache(None)
def mons(d):
    return [m for j in range(d+1) for m in combinations_with_replacement(range(4),j)]
@lru_cache(None)
def translate(m):
    if not m:return {(0,0):K.one}
    return multiply(translate(m[:-1]),generators[m[-1]])

@lru_cache(None)
def cubic_kernel():
    """Basis in monomials indexed by 0=S, 1=T, 2=F2, 3=B2."""
    basis=mons(3)
    slots=sorted(set.union(*(set(translate(m))for m in basis)))
    arr=[[translate(m).get(t,K.zero)for m in basis]for t in slots]
    mat=DomainMatrix(arr,(len(slots),len(basis)),K).to_sparse()
    out=[]
    for row in mat.nullspace().to_list():
        q={m:v for m,v in zip(basis,row)if v}
        test={}
        for m,v in q.items():
            for j,w in translate(m).items():add(test,j,v*w)
        assert not test
        out.append(q)
    assert len(out)==9
    return out

def pairmul(x,z):return x[0]*z[0]+2*x[1]*z[1],x[0]*z[1]+x[1]*z[0]
def polynomial_pair(poly):
    data=[sp.symbols('x17 x18'),sp.symbols('x99 x100'),
          (sp.Symbol('x50'),2*sp.Symbol('x51')),(sp.Symbol('x19'),2*sp.Symbol('x20'))]
    z=(0,0)
    for m,v in poly.items():
        w=coeffs(v)
        for i in m:w=pairmul(w,data[i])
        z=z[0]+w[0],z[1]+w[1]
    return tuple(map(sp.expand,z))
def abscissa():
    return polynomial_pair({(0,)*i+(1,)*j:v for (i,j),v in XH.items()})
def reference_rows():
    """Each nonsingular rational change is certified on the two component rows."""
    matrices = json.loads(Path(__file__).with_name('basis.json').read_text())
    out = {}
    for i, (q, m) in enumerate(zip(cubic_kernel(), matrices, strict=True)):
        old = [e.as_content_primitive()[1] for e in polynomial_pair(q)]
        M = sp.Matrix([[sp.Rational(z) for z in row] for row in m])
        assert M.shape == (2, 2) and M.det() != 0
        for slot, row in zip('ab', M * sp.Matrix(old), strict=True):
            reduced = sp.expand(row)
            coefficients = list(reduced.as_coefficients_dict().values())
            assert all(v.is_Integer for v in coefficients) and gcd(*coefficients) == 1
            out[f'reference.{i}.{slot}'] = reduced
    return out

# A rank minor over a split residue field is a lower bound over K.
p=1000000007
rho=pow(2,(p+1)//4,p)
assert sp.isprime(p) and rho*rho%p==2
def mod(v):
    a,b0=coeffs(v)
    return sum(int(q.p)*pow(int(q.q),-1,p)*scale for q,scale in [(a,1),(b0,rho)])%p
def rank(rows):
    pivots={}
    for v in rows:
        a={j:w%p for j,w in v.items()if w%p}
        while a:
            i=min(a)
            if i not in pivots:
                h=pow(a[i],-1,p)
                pivots[i]={k:w*h%p for k,w in a.items()}
                break
            c=a[i]
            for j,w in pivots[i].items():
                n=(a.get(j,0)-c*w)%p
                if n:a[j]=n
                else:a.pop(j,None)
    return len(pivots)
def certify():
    q=cubic_kernel()
    image=rank(({k:mod(v)for k,v in translate(m).items()}for m in mons(6)))
    prod=rank(({tuple(sorted(m+t)):mod(v)for m,v in rel.items()}for rel in q for t in mons(3)))
    assert (len(mons(6)),image,prod)==(210,56,154)
    assert image+prod==len(mons(6))
    print('Reference cubic kernel',len(q),'degree-six image and consequences',image,prod)
    print('Cubic x(H)',abscissa())
    rows=reference_rows()
    print('Rational coordinates 8, cubic rows',len(rows),'max coefficient bits',
          max(abs(int(w)).bit_length() for e in rows.values()for w in e.as_coefficients_dict().values()))
if __name__=='__main__':certify()
