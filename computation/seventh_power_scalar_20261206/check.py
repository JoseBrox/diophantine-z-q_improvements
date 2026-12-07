"""Independent complete Laurent-row comparison, scalar residue and coefficient checks."""
from collections import Counter
from fractions import Fraction as Q
import importlib.util
from itertools import product
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/"fifth_power_scalar_20261206"
spec=importlib.util.spec_from_file_location("fifth_independent",PARENT/"check.py")
fifth=importlib.util.module_from_spec(spec)
spec.loader.exec_module(fifth)


def remove(i):
    return i-(i>80)-(i>87)


def weights(n):
    w={i:3 for i in (11,12,13,14,79,81,82,83)}
    if n==161:
        w.update({i:1 for i in (5,6,10,109,110)})
    else:
        for e,indices in [(4,(65,73)),(2,(3,5,6,7,9,67,75)),(1,(4,8,10,66,74))]:
            w.update({i:e for i in indices})
    return w


def symbolic_row(row, n, predecessor):
    # Separate powers of the nonzero rational R and of the fixed parameter C.
    # Every Laurent row can be multiplied by a unit R^j without changing its zeros.
    idx=weights(n)
    out=Counter()
    for t in row["terms"]:
        factors=[]; r=0
        for i in t["monomial"]:
            if predecessor:
                if i==87:r+=2
                elif i==88:r+=1
                elif i==80:r+=3; factors.append(remove(86))
                else:r+=idx.get(i,0);factors.append(remove(i))
            elif i==remove(88):r+=1
            else:factors.append(i)
        out[(r,t["parameterPower"],tuple(sorted(factors)))]+=int(t["coefficient"])
    out={key:v for key,v in out.items() if v}
    lowest=min(r for r,_,_ in out)
    return {(r-lowest,p,m):v for (r,p,m),v in out.items()}


def valuation(n,p):
    z=0
    while n%p==0:
        n//=p
        z+=1
    return z


def scalar_checks():
    e=Q(45441143,13824)
    def r(y):return y*(y-1)*(32*y+343)
    assert 13824==2**9*3**3 and 45441143==11*37*311*359
    for y in (0,1,2,3):
        W=96*y+311
        assert W**3-388947*W+90882286 == 27648*r(y)
    # Four exact arguments certify the degree-three polynomial identity.
    assert 27648*e==90882286
    emod=e.numerator*pow(e.denominator,-1,193)%193
    assert emod==109
    assert all(r(2401+5145*2**20*x*x)%193 not in (0,emod) for x in range(193))
    r0=r(2401)
    assert valuation(r0,2)==5 and r0//32%8==5
    assert (27*512*r0-45441143)*pow(27,-1,8)%8==3
    assert 193%8==1 and (7*193)%8==7
    assert 193**108>2**810 and 7*193**143<2**1150
    d=193*311*359
    assert d<2**25 and 2**237*d*26 < 2**270
    assert 3000*2**270+1000*(1150+50)<193**108


def verify(certificate):
    n=certificate["total_variables"]+2
    integrated=HERE.parent/"projective_contacts_20261126"/("quartic161.json" if n==161 else "quadrics.json")
    src=json.loads(integrated.read_text())
    rows={r["name"]:r for r in src["residuals"] if not r["name"].startswith(
        ("shared.partial_pair.","new.det0.factor3.","amplified.det0.product3."))}
    for name,p in fifth.expected_mixed(n).items():
        rows[name]=dict(name=name,terms=[dict(parameterPower=0,monomial=list(m),coefficient=str(v))
                                          for m,v in p.items()])
    skip={"v82.scalar.input","unit.R_square","scalar.depressed.reciprocal","scalar.depressed.linearized"}
    new=json.loads((HERE/f"system{n-2}.json").read_text())
    target={r["name"]:r for r in new["residuals"]}
    assert set(rows)-skip==set(target)-skip and len(target)==certificate["residuals"]
    for name,row in rows.items():
        if name not in skip:
            assert symbolic_row(row,n,True)==symbolic_row(target[name],n,False),name
    # Reassemble the scalar rows as ordinary polynomials, with four formal variables.
    # All displayed terms involve C only via K=1351*C^2 so three integer C-values suffice.
    one={():1}; t={ (76,):1}; x2={ (37,):1}; r={ (86,):1}
    w=fifth.add(fifth.scaled(one,230807),fifth.scaled(x2,517912657920))
    for c in (1,2,3):
        k=1351*c*c
        reciprocal=fifth.add(fifth.times(w,t),{():-1})
        combined=fifth.add(fifth.times(fifth.add(w,fifth.scaled(t,-388947)),fifth.add(r,{():-k})),
                           fifth.scaled(fifth.times(t,t),-90882286*k))
        assert reciprocal==fifth.read_row(target["scalar.depressed.reciprocal"],c)
        assert combined==fifth.read_row(target["scalar.depressed.linearized"],c)
    factor=193**certificate["exponent"]
    pp=[fifth.read_row(row,factor) for row in target.values()]
    expanded=fifth.add(*(fifth.times(p,p) for p in pp))
    label="fixture" if n==161 else "specified"
    txt=(HERE/f"expanded{n-2}-{label}.txt").read_text()
    assert fifth.read_literal(txt)==expanded
    assert len(txt)==certificate["bytes"] and len(expanded)==certificate["monomials"]
    assert expanded[(1,1,1,1)]==1 and max(map(len,expanded))==4
    print(f"Verified all {len(target)} symbolic rows and {len(expanded)} expanded terms for {n-2} variables.")


if __name__=="__main__":
    scalar_checks()
    for cert in json.loads((HERE/"census.json").read_text()):verify(cert)
