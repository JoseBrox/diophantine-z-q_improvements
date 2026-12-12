"""Rebuild the 48-coordinate ordinary-abc quartic in README.md, with exact finite checks."""
from collections import defaultdict
from functools import reduce
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import argparse
import json
import sympy as sp

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--parent", type=Path, help="Optional 49-coordinate parent quadrics.json")
parser.add_argument("--output", type=Path, help="Optional path for the full parametric quadratic list")
args = parser.parse_args() if __name__ == "__main__" else parser.parse_args([])
xs = sp.symbols("x1:49")
B, rho = sp.symbols("B rho")
X, H0, X2, X4 = xs[0], xs[7], xs[26], xs[27]
Tp,P0,Q0,p0,q0,L0,U0,V0,Ds,u,M,z,rx,ry,sx,sy,F,Hy = xs[30:]
S,T,A,s,t,Y,Z,h,d,L,P,Q,Ws = (xs[i-1]+rho*xs[i] for i in [2,4,6,9,11,13,15,17,19,21,23,25,29])
a,b = 1+rho,4-2*rho
delta,D = -23+17*rho,11-6*rho
def bar(w):
    return sp.sympify(w).subs(rho,-rho)
def split(w):
    v = sp.Poly(w, rho, domain="EX").rem(sp.Poly(rho**2-2,rho,domain="EX"))
    return tuple(sp.expand(v.nth(i)) for i in (0,1))
def re(w):
    return split(w)[0]
def norm(w):
    z0,z1 = split(w*bar(w))
    assert z1 == 0
    return z0
assert split(a-b*b-delta) == split(a*delta-D) == (0,0)
assert norm(D) == 49
Br,Er,Vr,p = A+S+T,-A-T-b,S+A+b,h+s+t
C,I = s-S,t-T
rows = {}
def one(name, w):
    assert name not in rows
    rows[name] = sp.expand(w)
def field(name, w):
    for i, wi in enumerate(split(w)):
        one(f"{name}.{i}",wi)
field("reference.product",A*Br-a)
field("reference.inverse",Er*Vr-delta)
one("pair.differenceReal",H0-re(h*p))
field("joint.firstProduct",A*d-p*Y)
field("joint.secondProduct",Br*d-h*Z)
field("joint.secant",(23+17*rho)*(delta*(Br*Y+A*Z)-(s-t)*h+t**2))
field("joint.scale",X4-d*(s-t)+delta*Y*Z)
one("height.betaSquare",X2-X**2)
one("height.betaFourth",X4-X2**2)
field("primaryComparison",u*P-C**2)
field("alternateComparison",u*Q-bar(I)**2)
field("primarySum",D*(L-P**2)-Er*Y)
field("receiver",49*(u*Ws-u**2-u*L-Q**2)-3*D*bar(Er*Z))
one("sharedD",2*Ds*re(Ws)-norm(Ws-u))
one("gate",(Tp-u)*(u+Ds)-u)
one("projective.P",p0**2-7*u*P0)
one("projective.Z",q0**2-7*u*Q0)
one("projective.L",L0-1+P0*Q0)
one("projective.UV",U0*V0-Tp**2+7*u)
one("projective.ratio",(L0+P0-Q0)*U0-(L0-P0+Q0)*V0)
def g(r,s):
    return s**2-130*r*s+5073*s-55120*r+50176
def G(w):
    return sp.prod(w**2-r**2 for r in (1,4,7,8))
w = sp.Symbol("w")
assert sp.expand(G(w)-g(w**2,w**4)) == 0
x,y = M+16-z,M+16+z
one("height.M",M-B-8*(X4**2+4*H0**2))
one("contact.leftSquare",rx-x**2)
one("contact.rightSquare",ry-y**2)
one("contact.leftFourth",sx-rx**2)
one("contact.rightFourth",sy-ry**2)
one("contact.leftScaledValue",u*F-g(rx,sx))
one("contact.rightValue",Hy*sy-g(ry,sy))
one("contact.harmonic",F*Hy-Hy**2-3*u*F)
assert len(rows) == 38
assert set().union(*(row.free_symbols for row in rows.values())) == set(xs+(B,))
def sparse(poly):
    terms = {}
    for powers,c in sp.Poly(poly,*xs,B,domain="ZZ").terms():
        monomial = tuple(i+1 for i,e in enumerate(powers[:-1]) for _ in range(e))
        terms[monomial,powers[-1]] = int(c)
    return terms
def serial(pol):
    return [dict(monomial=m,parameterPower=e,coefficient=str(c)) for (m,e),c in sorted(pol.items())]
srows = {name:sparse(row) for name,row in rows.items()}
assert all(max(len(m) for m,e in row) == 2 for row in srows.values())
if args.output:
    args.output.write_text(json.dumps(dict(variables=48,parameter="B",input=1,
        residuals=[dict(name=n,terms=serial(r)) for n,r in srows.items()]), indent=2)+"\n")
if args.parent:
    old = json.loads(args.parent.read_text())
    assert old["variables"] == 49
    verified = 0
    for i,oldrow in enumerate(old["residuals"]):
        if i not in (*range(13),15,16,23,*range(26,34),36,38): continue
        def reindex(ix):
            assert ix != 40
            return xs[ix-1-(ix>40)]
        source = sum(int(t["coefficient"])*B**t["parameterPower"]*sp.prod(map(reindex,t["monomial"]))
                     for t in oldrow["terms"])
        ratio = sp.cancel(source/rows[oldrow["name"]])
        assert ratio.is_Rational and ratio != 0, (i, ratio)
        verified += 1
    assert verified == 26
    print("Retained parent rows verified up to nonzero rational factors:", verified)
full = defaultdict(int)
for row in srows.values():
    for (m,e),(n,f) in combinations_with_replacement(row.keys(),2):
        full[tuple(sorted(m+n)),e+f] += (1+int((m,e)!=(n,f)))*row[m,e]*row[n,f]
full = {key:val for key,val in full.items() if val}
sympy_full = sp.expand(sum(row**2 for row in rows.values()))
assert sparse(sympy_full) == full
assert max(len(m) for m,e in full) == 4
assert [(e,c) for (m,e),c in full.items() if m==(1,)*4] == [(0,1)]
print(f"{len(xs)} variables, {len(rows)} quadratic residuals, degree 4, coefficient of X^4 = 1")
print(f"{len(full)} parameter-separated terms, {len({m for m,e in full})} coordinate profiles")
for bv in (1,9,65):
    spec = defaultdict(int)
    for (m,e),a0 in full.items(): spec[m] += a0 * bv**e
    spec = {m:a0 for m,a0 in spec.items() if a0}
    assert sparse(sympy_full.subs(B,bv)) == {(m,0):k for m,k in spec.items()}
    assert set().union(*(set(m) for m in spec)) == set(range(1,49))
    assert reduce(gcd,spec.values()) == 1
    print(f"B={bv} fixture, {len(spec)} terms, maximum absolute coefficient {max(map(abs,spec.values()))}")
rat = sp.Rational
assert rat(347,200)-rat(13,4)*rat(501,997) == rat(20309,199400)
# Any lower local minimum must be unique, even including the constant 1.
cases = 0
for j in range(1,100,2):
    for dep in range(1,125):
        for ej in (-4*dep,0,4*dep):
            for ec in (-dep,-dep+1,0,3*dep,10**5):
                vals = (0,3*j+4*ec,j+ej)
                assert vals.count(min(vals)) == 1
                cases += 1
        if dep > j:
            assert 3*j-4*dep < j-2*dep < 0
            cases += 1
print(f"Verified {cases} foreign-position depth profiles.")
# Check the claimed small-prime sieve densities and the collision class bound.
a_test = 17
numerator = sp.Poly(G(a_test+w)**2+3*(a_test+w)**8*G(a_test-w),w)
assert numerator.LC() == 4 and numerator.degree() == 16
coeff = tuple(map(int,numerator.all_coeffs()))
def eval_form(n,v,r):
    return sum(c*pow(n,16-i,r)*pow(v,i,r) for i,c in enumerate(coeff))%r
tested=0
for r in sp.primerange(5,70):
    for cs in [(0,1,3),(-1,0,2,3)]:
        chi = (-1)**((r-1)//2)
        expected = r*(r+(r-1)*chi)+(r-1)*(len(cs)-1)*(r-chi)
        actual = sum((a0*a0+b0*b0+c0*w0*w0)%r==0
                     for w0 in range(1,r) for a0 in range(r) for b0 in range(r) for c0 in cs)
        actual += sum((a0*a0+b0*b0)%r==0 for a0 in range(r) for b0 in range(r))
        assert actual==expected
    for sign in (-1,1):
        for ci in (0,-1,3):
            pairs = [(a0,b0) for a0 in range(r) for b0 in range(r)
                     if ((a0+sign)**2+b0*b0)%r==0 and (a0*a0+b0*b0)%r != 0]
            count = sum(eval_form(a0*a0+b0*b0-ci*w0*w0,w0*w0,r)==0
                        for a0,b0 in pairs for w0 in range(r))
            assert count <= 4*16*r
            tested+=1
print(f"Verified {tested} samples of the additional collision bound.")
