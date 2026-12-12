"""Rebuild the 128-variable family from its pinned 129-variable input."""
from collections import Counter
from hashlib import sha256
from itertools import combinations_with_replacement
from math import gcd, prod
from pathlib import Path
from random import Random
import json
import sys
import sympy as sp

HERE = Path(__file__).resolve().parent
raw = (HERE / '../sextic_family94_20261212/parent-system.json').read_bytes()
assert sha256(raw).hexdigest() == '1fefe5d750509ca70e31cad9d345b4f0c5fd53d80d5e6237e4524492569ba58b'
src = json.loads(raw)
X = [None] + list(sp.symbols(' '.join(src['coordinates'])))
globals().update({str(x):x for x in X[1:]})
c,C = sp.symbols('raw C')
u,ell,M,w = rawinv,ls,Hsel,cover
a,b = sp.Rational(25,16),sp.Rational(9,16)
base = {}
for r in src['residuals']:
    base[r['name']] = sum(sp.Integer(t['coefficient'])*C**t['parameterPower']*
                           prod(X[k] for k in t['monomial']) for t in r['terms'])
assert len(base)==110

def transform():
    rows = base.copy()
    assert rows.pop('joint.cover_square') == cover_square-w**2
    assert rows.pop('csinv') == cs*csinv-1
    rows['raw.inverse'] = u*c-1
    rows['Hsel'] = J*M-w*(w-1)
    q,r = sp.div((w-a)**2*(w-b),w*(w-1),w)
    rows['joint.gauge'] = c*M-q*M-F*r
    assert sp.expand(rows['joint.gauge'].subs(M,F*w*(w-1))
                     - F*(c*w*(w-1)-(w-a)**2*(w-b)))==0
    rows['lo_weight'] = x155*u-(w-b-M)**2
    for j,k in [('pZ.a',pZa),('pZ.b',pZb),('A',pZa)]:
        rows[j] = rows[j].subs(k,ell*k)
    for slot,L,V in [('a',x50,x150),('b',2*x51,x151)]:
        key = 'Sshort.'+slot
        assert rows[key].coeff(cs)==-L
        rows[key] = rows[key].subs(cs,c)
        key = 'Psidef.'+slot
        rows[key] = rows[key].subs(csinv,u)
        assert rows[key].coeff(u) == (Psia if slot=='a' else Psib)-V
    assert rows['ls']==F*(1-ell)-(contact0_root+contact1_root)**2 or sp.expand(
        rows['ls']-F*(1-ell)+(contact0_root+contact1_root)**2)==0
    assert rows['ls_weight']==u*cs-ell**2
    return rows

def canonical(f):
    terms = sp.Add.make_args(sp.expand(f))
    den = sp.ilcm(*(t.as_coeff_Mul()[0].q for t in terms))
    return sp.expand(den*f).as_content_primitive()[1]

def build(n=20):
    rows = {name:(canonical(f) if name in ('Hsel','joint.gauge','lo_weight') else sp.expand(f))
            for name,f in transform().items()}
    kept = [v for v in X[1:] if v not in (cover_square,csinv)]+[c]
    assert set(kept)==set.union(*(v.free_symbols for v in rows.values()))-{C}
    assert len(kept)==128 and kept[0]==x1 and len(rows)==109
    names = {v:i for i,v in enumerate(kept,1)}
    records, expanded = [], Counter()
    for name,row in rows.items():
        terms, fixed = [], Counter()
        for term in sp.Add.make_args(row):
            a0,t = term.as_coeff_Mul()
            assert a0 and a0.is_Integer
            powers = t.as_powers_dict()
            power = int(powers.get(C,0))
            ids = sorted(names[v] for v,k in powers.items() if v in names for _ in range(k))
            assert 0<=power<=2 and len(ids)<=2
            assert term==a0*C**power*prod(kept[k-1] for k in ids)
            terms.append(dict(coefficient=str(a0),parameterPower=power,monomial=ids))
            fixed[tuple(ids)] += int(a0)*193**(n*power)
        terms.sort(key=lambda t:(t['monomial'],t['parameterPower']))
        records.append(dict(name=name,terms=terms))
        for (m,g),(h,j) in combinations_with_replacement(fixed.items(),2):
            expanded[tuple(sorted(m+h))] += (1 if m==h else 2)*g*j
    poly = {k:v for k,v in sorted(expanded.items()) if v}
    assert poly[(1,1,1,1)]==1 and max(map(len,poly))==4
    assert set.union(*(set(k)for k in poly))==set(range(1,129))
    assert gcd(*poly.values())==1
    d = dict(variables=128,input=1,parameter='C=193^N',
             coordinates=list(map(str,kept)),residuals=records)
    fixture = ''.join(f'{v:+d}'+''.join('*x'+str(i) for i in k) for k,v in poly.items()).lstrip('+')+'\n'
    rng=Random(129128)
    for p in (2,3,7,193,311,337,359,1009):
        for _ in range(5):
            arg = [None]+[rng.randrange(p) for _ in kept]
            def ev(t):
                return int(t['coefficient'])*pow(193,n*t['parameterPower'],p)*prod(arg[i] for i in t['monomial'])
            left=sum(sum(map(ev,r['terms']))**2 for r in records)%p
            right=sum(v*prod(arg[i] for i in k) for k,v in poly.items())%p
            assert left==right
    census = dict(total_variables=128,residuals=109,fixture_exponent=n,monomials=len(poly),
                  coefficient_bits=max(abs(v).bit_length() for v in poly.values()),
                  bytes=len(fixture),sha256_expanded=sha256(fixture.encode('ascii')).hexdigest())
    return {'system.json':json.dumps(d,separators=(',',':'))+'\n',
            'expanded-fixture.txt':fixture,'census.json':json.dumps(census,indent=2)+'\n'}

if __name__=='__main__':
    data=build()
    for file,payload in data.items():
        if '--refresh' in sys.argv:
            (HERE/file).write_bytes(payload.encode('ascii'))
        assert (HERE/file).read_bytes()==payload.encode('ascii')
    print(data['census.json'])
