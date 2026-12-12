"""Independent coefficient, score, substitution and bounded valuation checks."""
from collections import Counter
import json
from hashlib import sha256
from pathlib import Path
from math import prod
import sympy as sp

HERE = Path(__file__).resolve().parent
def load(file):
    d=json.loads((HERE/file).read_text())
    X=[None]+list(sp.symbols(' '.join(d['coordinates'])))
    assert d['input']==1 and str(X[1])=='x1' and len(set(X))==len(X)==d['variables']+1
    rows={}
    for row in d['residuals']:
        assert row['name'] not in rows
        expr=0
        for t in row['terms']:
            m=t['monomial']
            assert 0<=len(m)<=2 and m==sorted(m) and all(0<i<len(X) for i in m)
            assert t['parameterPower'] in (0,2) and int(t['coefficient'])
            expr+=int(t['coefficient'])*C**t['parameterPower']*prod(X[i] for i in m)
        rows[row['name']]=expr
    return d,X,rows

C=sp.Symbol('C')
_,_,prior=load('../sextic_family94_20261212/parent-system.json')
d,X,new=load('system.json')
globals().update({str(x):x for x in X[1:]})
assert len(new)==109 and len(X)==129
changes={'raw.inverse','Hsel','joint.gauge','lo_weight','pZ.a','pZ.b','A',
         'Sshort.a','Sshort.b','Psidef.a','Psidef.b'}
retained=set(new)-changes
assert len(retained)==98 and not any(new[k]!=prior[k] for k in retained)
assert set(prior)-retained==(changes-{'raw.inverse'})|{'csinv','joint.cover_square'}
def equal(x,y):
    assert sp.expand(x-y)==0
def proportional(x,y):
    assert sp.cancel(x/y).is_Rational and x and y
r=sp.sqrt(2)
def K(tag):
    return sp.Symbol(tag+'a')+r*sp.Symbol(tag+'b')
def row(tag):
    return new[tag+'.a']+r*new[tag+'.b']

a,b=sp.Rational(25,16),sp.Rational(9,16)
w,F0,M,u,c,l=cover,F,Hsel,rawinv,raw,ls
equal(new['raw.inverse'],u*c-1)
proportional(new['Hsel'],J*M-w*(w-1))
proportional(new['lo_weight'],x155*u-(w-b-M)**2)
proportional(new['joint.gauge'].subs(M,F0*w*(w-1)),F0*(c*w*(w-1)-(w-a)**2*(w-b)))
equal(new['ls_weight'],cs*u-l**2)
equal(new['ls'],F0*(1-l)-(contact0_root+contact1_root)**2)
pZ,pT,V0,T0=map(K,('pZ','pT','Zratio','Tscaled'))
def absc(prefix):
    return K(prefix+'h')*(K(prefix+'h')+K(prefix+'s')+K(prefix+'t'))
equal(row('pZ'),l*pZ-absc('z'))
equal(row('pT'),pT-absc('t'))
equal(new['A'],prior['A'].subs(pZa,l*pZa))
equal(row('zquot'),C**2*pZ*V0-(x17+r*x18)**2-(11-6*r)*(x15+r*x16))
equal(row('Tscaled'),pT*T0-337**2*cs*pZ)
equal(row('Sshort'),K('Sshort')-c*(x50+2*r*x51)-V0**2-T0**2)
equal(row('Psidef'),u*K('Psi')-(x150+r*x151)*(u+K('Sshort')))
V,T,f=sp.symbols('V T f')
short=c*f**2+(l*V)**2+(c*l*T)**2
equal(1+c*short,1+c**2*f**2+c*l**2*V**2+c**3*l**2*T**2)

# The proof is by residue classes, independently of these finite ranges.
profiles=0
for delta in range(-33,34,2):
    for h in range(-24,25):
        assert len({0,(-2*delta)%4,(-delta+2*h)%4,(-3*delta+2*h)%4})==4
        if delta>0 and h<=0:
            for v in range(-60,61,2):
                if 2*(-2*delta+2*v)>-delta:assert 4*v>3*delta
                if 2*(-delta+2*h+2*v)>-delta:assert 4*v>delta
                if 2*(-3*delta+2*h+2*v)>-delta:assert 4*v>5*delta
                profiles+=1

n=20
squares=Counter()
for rowdata in d['residuals']:
    ts=rowdata['terms']
    for i in ts:
        for j in ts:
            coeff=int(i['coefficient'])*int(j['coefficient'])
            ce=193**(n*(i['parameterPower']+j['parameterPower']))
            squares[tuple(sorted(i['monomial']+j['monomial']))]+=coeff*ce
squares={k:a for k,a in squares.items() if a}
literal=(HERE/'expanded-fixture.txt').read_bytes()
terms=literal.decode('ascii').strip().replace('-','+-').strip('+').split('+')
check={}
for term in terms:
    v,*idx=term.split('*x')
    m=tuple(map(int,idx))
    assert m not in check and len(m)<=4 and tuple(sorted(m))==m
    check[m]=int(v)
assert check==squares and max(map(len,check))==4
assert set().union(*map(set,check))==set(range(1,129))
assert json.loads((HERE/'census.json').read_text())==dict(
    total_variables=128,residuals=109,fixture_exponent=n,monomials=len(check),
    coefficient_bits=max(abs(a).bit_length() for a in check.values()),bytes=len(literal),
    sha256_expanded=sha256(literal).hexdigest())
print(f'128 variables, 109 quadratic rows, {len(check)} coefficients, {profiles} scalar profiles verified')
