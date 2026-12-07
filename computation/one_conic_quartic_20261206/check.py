"""Verify the one-conic physical equations, branch tests and every fixture coefficient."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, prod
from pathlib import Path
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "three_label_abscissa_20261206"
C, rho = sp.Symbol("C"), sp.sqrt(2)
A_Y = 105 * 3**2 * 7**4 * 2**20
F_COEFFICIENT = 42 * 337 * 193
GAMMA_COEFFICIENT = sp.Rational(3*193,32*3**2*7**6)


def expressions(system):
    names = [None] + [sp.Symbol(k) for k in system["coordinates"]]
    rows = {}
    for r in system["residuals"]:
        assert r["name"] not in rows
        assert all(len(t["monomial"])<=2 for t in r["terms"])
        rows[r["name"]] = sum(int(t["coefficient"]) * C**t["parameterPower"] *
                              prod(names[i] for i in t["monomial"]) for t in r["terms"])
    return rows


def equal_row(observed, expected):
    lhs,rhs = (sp.expand(e).as_coefficients_dict() for e in (observed,expected))
    if lhs.keys()!=rhs.keys():
        return False
    unit = next(lhs[key]/rhs[key] for key in rhs)
    return unit!=0 and all(lhs[m]==unit*rhs[m] for m in rhs)


def check_physics(system):
    previous = json.loads((BASE/"system.json").read_text())
    base,actual = expressions(previous),expressions(system)
    assert len(actual)==111 and system["variables"]==len(set(system["coordinates"]))==130
    assert system["coordinates"][0]=="x1" and system["input"]==1 and system["parameter"]=="C=193^N"
    deleted={"Rinv","scalar.depressed.reciprocal","scalar.depressed.linearized","ScNorm","ScS",
             "eqquot.a","eqquot.b","ScW.a","ScW.b","scalarPole_p","scalarPole_q","scalarPole_x",
             "scalarPole_uv","scalarPole_ratio","ordinaryPole.norm"}
    assert base.keys()-actual.keys()==deleted
    v=sp.Symbol
    def K(name):
        return v(name+"a")+rho*v(name+"b")
    def re(e):
        return sp.expand(e).coeff(rho,0)
    def im(e):
        return sp.expand(e).coeff(rho,1)
    expected={}
    def field_eq(name,e):
        expected[name+".a"]=re(e)
        expected[name+".b"]=im(e)

    X,X2=v("x1"),v("x37")
    Y=2401+A_Y*X2
    Y2,F,J=v("Y2"),v("F"),v("J")
    g=1+2*(X2-X)
    r=Y*(Y-1)*(32*Y+343)
    # Independently expand the cubic and then replace Y^2 with its stored square.
    y=sp.Symbol("y")
    r_wire=sp.expand(y*(y-1)*(32*y+343)).subs(y**3,y*Y2).subs(y**2,Y2).subs(y,Y)
    assert sp.expand(r_wire.subs(Y2,Y**2)-r)==0
    expected.update(Y2=Y2-Y**2,F=F-F_COEFFICIENT*r_wire,J=J*F-1)
    S=v("x17")+rho*v("x18")
    # N=gamma*s_n-4S and gamma-1=const*rg.
    field_eq("inputerror", J*(K("inputerror")-K("ns")+4*S) -
             GAMMA_COEFFICIENT/F_COEFFICIENT*g*K("ns"))
    f=v("x15")+rho*v("x16")
    xH=S*S+(11-6*rho)*f
    field_eq("zquot",K("pZ")*C**2*K("Zratio")-xH)
    xN=K("nh")*(K("nh")+K("ns")+K("nt"))
    expected["A"]=2*v("A")-re(xN+K("pT")+K("pZ"))
    expected["aggregate"]=v("x68")-v("x2")-(16+F+J+v("A")**2)
    weights=json.loads((BASE/"weights.json").read_text())
    assert all(weights[k]==0 for k in ("nh","ns","nt","pT","pZ","Zratio"))

    w,ww,inv,co=v("cover"),v("cover_square"),v("rawinv"),v("x155")
    roots=[]
    for j,slope in enumerate((v("x2"),v("x68"))):
        label=f"joint.list{j}."
        h,d,b=(v(f"contact{j}_{k}") for k in ("square","root","partial"))
        roots.append(d)
        first,second,third=(h-i**2*F for i in (25,24,39))
        expected[label+"square"]=J*h-(25*slope)**2
        e1=d*b-second*third
        e2=(w-j)*d-first*b
        expected[label+"partial"],expected[label+"factorized_cover"]=e1,e2
        G=prod(25*slope-sign*i for i in (25,24,39) for sign in (-1,1))
        assert sp.expand((first*e1+d*e2).subs(h,F*(25*slope)**2)-
                         ((w-j)*d**2-F**3*G))==0

    a,m=sp.Rational(25,16),sp.Rational(9,16)
    H,L,L2,cs,ci=(v(k) for k in ("Hsel","ls","u2","cs","csinv"))
    expected.update(Hsel=(w-m)*H-F*(ww-w),lo_weight=inv*co-(1-H)**2,
                    u2=L2-sum(roots)**2,ls=F*(L-1)+L2*(L+1),
                    ls_weight=inv*cs-L**2,csinv=cs*ci-1)
    expected["joint.gauge"]=inv*(ww-2*a*w+a**2)-J*H
    raw= (w-a)**2*(w-m)/(w*(w-1))
    mask= F*w*(w-1)/(w-m)
    assert sp.cancel(expected["Hsel"].subs({ww:w**2,H:mask}))==0
    assert sp.cancel(expected["joint.gauge"].subs({ww:w**2,J:1/F,H:mask,inv:1/raw}))==0
    for value in (0,1):
        # H=0, then rawinv=0, incompatible with the ordinary weight equation.
        assert mask.subs(w,value)==0 and (value-a)**2!=0
        assert expected["lo_weight"].subs({H:0,inv:0})==-1
    assert a!=m and a*(a-1)*m*(m-1)!=0
    assert mask.subs(w,a)!=0

    physical_T=337**2*K("pZ")/K("pT")
    scaled_T=K("Tscaled")
    field_eq("Tscaled",K("pT")*scaled_T-337**2*cs*K("pZ"))
    V=K("Zratio")
    f2=v("x50")+2*rho*v("x51")
    field_eq("Sshort",K("Sshort")-cs*f2-V**2-scaled_T**2)
    O=v("x150")+rho*v("x151")
    product=K("Psi")
    field_eq("Psidef",ci*(product-O)-O*K("Sshort"))
    assert sp.cancel((1+cs*(cs*f2+V**2+scaled_T**2)).subs(scaled_T,cs*physical_T)-
                     (1+cs**2*f2+cs*V**2+cs**3*physical_T**2))==0
    n,s=v("ordinaryNorm"),v("ordinaryS")
    expected[n.name]=n-re(product)**2+2*im(product)**2
    expected["ordinaryPole.s"]=(s-inv)*n-2*v("x157")*re(product)
    true_product=co**2*product
    trace=1/true_product+1/true_product.xreplace({rho:-rho})
    assert sp.cancel(trace-2*re(product)/(co**2*(re(product)**2-2*im(product)**2)))==0
    assert sp.cancel((1/raw)/(1/raw+sp.Symbol("theta"))**2-
                     raw/(1+raw*sp.Symbol("theta"))**2)==0
    for tag in ("ordinaryPole.p","ordinaryPole.q","ordinaryPole.uv"):
        expected[tag]=base[tag].subs(co,inv)
    assert actual.keys()-base.keys()<=expected.keys()
    for name,obs in actual.items():
        assert equal_row(obs,expected[name] if name in expected else base[name]),name
    return len(actual)-len(expected),len(expected)


def valuation(value,p):
    def at(n):
        k=0
        while n%p==0:
            n//=p
            k+=1
        return k
    assert value
    return at(value.numerator)-at(value.denominator)


def check_inputs():
    def cubic(x):
        y=2401+A_Y*x*x
        return y*(y-1)*(32*y+343)
    # For integral x, the coefficient's known divisibilities at 2,3,7
    # keep the leading unit fixed at small modulus; the residues suffice.
    for p,power,expected in ((2,9,{6}),(3,3,{4}),(5,5,{2,4}),(7,3,{8})):
        seen=set()
        for x in range(p**power):
            value=F_COEFFICIENT*cubic(x)
            order=valuation(value,p)
            seen.add(order)
            assert order%2==0
            unit=value//p**order
            assert (unit%8==1 if p==2 else pow(unit,(p-1)//2,p)==1)
            gamma=1+Fraction(3*193*cubic(x)*(1+2*x*(x-1)),32*3**2*7**6)
            assert gamma.denominator==1 and gamma%4==0 and (gamma-1)%7==0 and (gamma-1)%193==0
        assert seen==expected,(p,seen)
    assert all(cubic(x)%193 for x in range(193))
    # Representative nonintegral values on every denominator-depth branch;
    # the uniform valuation proof is in the arithmetic note.
    for p in (2,3,5,7,193,337):
        for e in range(1,13):
            for unit in range(1,min(p*p,30)):
                if unit%p==0:
                    continue
                x=Fraction(unit,p**e)
                gamma=1+Fraction(3*193,32*3**2*7**6)*cubic(x)*(1+2*x*(x-1))
                assert valuation(gamma,p)<0


def check_literal(system):
    spec=spec_from_file_location("independent_literal_parser",HERE.parent/"joint_contact_pole_20261206/check.py")
    parser=module_from_spec(spec)
    spec.loader.exec_module(parser)
    polynomial=Counter()
    for r in system["residuals"]:
        terms=[(tuple(t["monomial"]),int(t["coefficient"])*193**(20*t["parameterPower"])) for t in r["terms"]]
        for left,x in terms:
            for right,y in terms:
                polynomial[tuple(sorted(left+right))]+=x*y
    polynomial={m:c for m,c in polynomial.items() if c}
    content=(HERE/"expanded-fixture.txt").read_bytes()
    assert parser.parse_literal(content.decode("ascii"))==polynomial
    assert max(map(len, polynomial))==4 and polynomial[(1,1,1,1)]==1
    assert set().union(*map(set, polynomial))==set(range(1,131))
    census={"total_variables":130,"residuals":len(system["residuals"]),"fixture_exponent":20,
            "monomials":len(polynomial),"coefficient_bits":max(abs(c).bit_length() for c in polynomial.values()),
            "bytes":len(content),"sha256_expanded":sha256(content).hexdigest()}
    assert census==json.loads((HERE/"census.json").read_text())
    return census


if __name__=="__main__":
    system=json.loads((HERE/"system.json").read_text())
    inherited,changed=check_physics(system)
    check_inputs()
    print(f"Verified {inherited} inherited and {changed} reconstructed physical quadrics, the paired masks and the scalar input.")
    print(json.dumps(check_literal(system)))
