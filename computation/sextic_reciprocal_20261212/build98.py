"""Generate the specified 98-coordinate variant of the 99-coordinate table."""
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

src=(HERE.parent/'sextic_specified99_20261212'/'system.json').read_bytes()
assert sha256(src).hexdigest()=='11e793e8d7ab9101e24cfa50ac4f14412abcac0fc247a58f32ea1adaaa293bd0'
data=json.loads(src)
symbols=sp.symbols(' '.join(data['coordinates']))
old={}
for r in data['residuals']:
    old[r['row']]=sum(k*sp.prod(symbols[j-1] for j in m) for m,k in r['terms'])

def change():
    t,c,y,a,b=sp.symbols('correction x155 x156 VG0a VG0b')
    s,x,z=sp.symbols('ordinaryS x150 x151')
    n=sp.symbols('nFa nFb')
    U,V,W,p,q=sp.symbols('ordinaryPole_U ordinaryPole_V ordinaryPole_W ordinaryPole_p ordinaryPole_q')
    f=old.copy()
    # The physical first secant reciprocal was c*nF and is now y*nF.
    for j in (27,28,31,32,33,34):
        e=sp.expand(old[j].subs(c,1/y).xreplace({v:y*y*v for v in n}))
        if j in (33,34):
            e=sp.expand(e/y**2)
        f[j]=e.xreplace({1/y:c})
        assert sp.expand(f[j].subs(c,1/y)-e)==0
    assert {j for j,e in old.items() if e.has(*n)}=={27,28,31,32,33,34,77,78}
    k=sp.symbols('exsq0a exsq0b')
    assert {j for j,e in old.items() if e.has(*k)}=={77,78,79,80}
    for j in (79,80):
        f[j]=old[j].xreplace(dict(zip(k,n)))
    f[77]=2*a*t+a*a-2*b*b-y
    del f[78]
    for j in (95,96):
        f[j]=old[j].xreplace({a:a+t})
    f[20]=(s-2*a)*(x*x-2*z*z)-2*y*(a*x-2*b*z)
    f[21]=9*(V*W-s*s)+7*c*(2*a)**2
    assert f[22]==9*(U**2-V**2)-7*c*p**2
    assert f[23]==9*(U**2-W**2)-7*c*q**2
    used=set.union(*(e.free_symbols for e in f.values()))
    ordered=[v for v in symbols if v in used]+[t]
    assert set(ordered)==used and len(ordered)==98 and len(f)==88
    return ordered,f

def compile98():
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
    out=dict(variables=98,input=1,coordinates=list(map(str,variables)),residuals=records)
    compiled,poly=exact_expansion(records,1)
    assert poly=={m:a for m,a in direct.items() if a}
    assert max(map(len,poly))==6 and gcd(*poly.values())==1
    assert set.union(*(set(m) for m in poly))==set(range(1,99))
    rng=Random(138098)
    for p in (2,3,7,193,311,359,1009):
        for _ in range(5):
            vals=[None]+[rng.randrange(p) for _ in variables]
            assert eval_mod(poly,vals,p)==sum(eval_mod(r,vals,p)**2 for r in compiled)%p
    text=''.join(f'{a:+d}'+''.join('*x'+str(i) for i in m) for m,a in sorted(poly.items())).lstrip('+')+'\n'
    assert parse_expanded(text)==poly
    census=dict(variables=98,rows=88,cubics=sum(max(map(len,r))==3 for r in compiled),
                degree=6,content=1,monomials=len(poly),max_bits=max(abs(a).bit_length() for a in poly.values()),
                bytes=len(text),sha256=sha256(text.encode('ascii')).hexdigest())
    return {'system98.json':json.dumps(out,separators=(',',':'))+'\n',
            'expanded-specified.txt':text,'census98.json':json.dumps(census,indent=2)+'\n'}

if __name__=='__main__':
    files=compile98()
    for name,payload in files.items():
        if '--refresh' in sys.argv:
            (HERE/name).write_bytes(payload.encode('ascii'))
        assert (HERE/name).read_bytes()==payload.encode('ascii')
    print(files['census98.json'])
