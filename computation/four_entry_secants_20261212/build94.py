"""Generate the specified 94-coordinate variant of the 98-coordinate table."""
from pathlib import Path
from math import gcd
from hashlib import sha256
from random import Random
import json
import sys
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'sextic_family94_20261212'))
from replay import exact_expansion, eval_mod, parse_expanded

src=(HERE.parent/'sextic_reciprocal_20261212'/'system98.json').read_bytes()
assert sha256(src).hexdigest()=='92f558db6bd8fdd74992f59ebb501ddf4354975fe12a1fc18f2fce69205acb92'
data=json.loads(src)
symbols=sp.symbols(' '.join(data['coordinates']))
old={}
for r in data['residuals']:
    old[r['row']]=sum(t['coefficient']*sp.prod(symbols[j-1] for j in t['monomial'])
                      for t in r['terms'])

rho=sp.sqrt(2)
D=11-6*rho
y,c=sp.symbols('x156 x155')
def el(prefix):
    return sp.Symbol(prefix+'a')+rho*sp.Symbol(prefix+'b')
def bar(z):
    return sp.expand(z).xreplace({rho:-rho})
def parts(z):
    z=sp.expand(z)
    i=z.coeff(rho)
    return sp.expand(z-rho*i),i

def change():
    S=sp.Symbol('x17')+rho*sp.Symbol('x18')
    T=sp.Symbol('x99')+rho*sp.Symbol('x100')
    oldsec=set(range(27,29))|set(range(31,37))|set(range(39,45))|{49,50}
    rows={j:e for j,e in old.items() if j not in oldsec}
    def put(j,z):
        rows[j],rows[j+1]=parts(z)

    substitutions={}
    for i,tag in enumerate('ntz'):
        s=el(tag+'s')
        a,b,q=[el(tag+j) for j in ('F','G','q')]
        P=(q-s)**2+D*(a+b)
        put(27+4*i,D*a**2+a*s**2-1)
        put(29+4*i,a*q**2-b*P)
        e=y*el('E'+str(i))+bar(T)*s
        put(59+2*i,bar(q)*e-S*bar(q*s-D*(a+b)-s**2))
        if i==0:
            put(39,bar(b)*e-S*bar((b-a)*q-b*s))
        # In these four residuals the old h,t occur only in h(h+s+t).
        # Substituting h=1,t=P-1-s evaluates the same expression at P.
        h0=sp.symbols(tag+'ha '+tag+'hb')
        t0=sp.symbols(tag+'ta '+tag+'tb')
        substitutions.update(dict(zip(h0,(1,0))))
        substitutions.update(dict(zip(t0,parts(P-1-s))))
    for j in (57,58,114,115):
        rows[j]=sp.expand(old[j].xreplace(substitutions))
    # Row pair 55 uses the same abscissa.
    for j in (55,56):
        rows[j]=sp.expand(old[j].xreplace(substitutions))
    p=el('VG0')
    m,e=el('H0M'),el('E1')
    put(79,y**2*p-y**3-m**2-2*m*e**2-y*bar(el('tG'))**2-c*el('nF')**2)
    for j in (85,86):
        v=sp.Symbol('VG1'+('a' if j==85 else 'b'))
        rows[j]=old[j].xreplace({v:y*v})
    b0,az=bar(el('nG')),el('zF')
    put(89,y*b0**2+2*b0*az+c*az**2-el('inputerror')**2-el('H2M'))
    rows[77]=old[77]+y-y**3
    # (VG0,correction,VG1) have weights (y,y,1/y) relative to 98.
    # This leaves rows 20-23 and 95-96 unchanged in the new variables.
    used=set.union(*(e.free_symbols for e in rows.values()))
    ordered=[v for v in symbols if v in used]+sorted(used-set(symbols),key=str)
    assert len(ordered)==94 and set(ordered)==used
    return ordered,rows

def compile94():
    variables,rows=change()
    lookup={w:j for j,w in enumerate(variables,1)}
    records=[]
    direct={}
    for j,row in sorted(rows.items()):
        terms=[]
        for t in sp.Add.make_args(sp.expand(row)):
            a,m=t.as_coeff_Mul()
            idx=sorted(lookup[v] for v,k in m.as_powers_dict().items() if v!=1 for _ in range(k))
            assert len(idx)<=3 and a.is_Integer and a*sp.prod(variables[v-1] for v in idx)==t,(j,t,idx)
            terms.append(dict(monomial=idx,coefficient=int(a),parameterPower=0))
        records.append(dict(row=j,terms=terms))
        for t in sp.Add.make_args(sp.expand(row**2)):
            a,m=t.as_coeff_Mul()
            idx=tuple(sorted(lookup[v] for v,k in m.as_powers_dict().items() if v!=1 for _ in range(k)))
            direct[idx]=direct.get(idx,0)+int(a)
    out=dict(variables=94,input=1,coordinates=list(map(str,variables)),residuals=records)
    compiled,poly=exact_expansion(records,1)
    assert poly=={m:a for m,a in direct.items() if a}
    assert max(map(len,poly))==6 and gcd(*poly.values())==1
    assert set.union(*(set(m) for m in poly))==set(range(1,95))
    rng=Random(98094)
    for p in (2,3,7,193,311,359,1009):
        for _ in range(5):
            vals=[None]+[rng.randrange(p) for _ in variables]
            assert eval_mod(poly,vals,p)==sum(eval_mod(r,vals,p)**2 for r in compiled)%p
    text=''.join(f'{a:+d}'+''.join('*x'+str(i) for i in m) for m,a in sorted(poly.items())).lstrip('+')+'\n'
    assert parse_expanded(text)==poly
    census=dict(variables=94,rows=len(rows),cubics=sum(max(map(len,r))==3 for r in compiled),
                degree=6,content=1,monomials=len(poly),max_bits=max(abs(a).bit_length() for a in poly.values()),
                bytes=len(text),sha256=sha256(text.encode('ascii')).hexdigest())
    return {'system94.json':json.dumps(out,separators=(',',':'))+'\n',
            'expanded-specified.txt':text,'census94.json':json.dumps(census,indent=2)+'\n'}

if __name__=='__main__':
    files=compile94()
    for name,payload in files.items():
        if '--refresh' in sys.argv:
            (HERE/name).write_bytes(payload.encode('ascii'))
        assert (HERE/name).read_bytes()==payload.encode('ascii')
    print(files['census94.json'])
