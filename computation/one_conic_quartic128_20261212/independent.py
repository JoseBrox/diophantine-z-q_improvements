#!/usr/bin/env python3
"""Independent row comparison, expansion and 193-unit checks for quartic 128."""

import sys
from hashlib import sha256
from itertools import product
import json
from math import gcd
from pathlib import Path
from random import Random

from sympy import Rational as R, Symbol, cancel, expand, prod

folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent / "sextic_family94_20261212"))
sys.path.insert(0,str(folder.parents[1] / "papers/conditional_few_variables/balanced_quartic41_20261212"))
from replay import exact_expansion, eval_mod, parse_expanded
from independent41 import D, a0, add, inverse, multiply, norm, scale


def load(path):
    obj=json.loads(path.read_text())
    names=('',*obj['coordinates'])
    C=Symbol('C')
    return {row['name']:sum(int(t['coefficient'])*C**t['parameterPower']
                            *prod(Symbol(names[i]) for i in t['monomial']) for t in row['terms'])
            for row in obj['residuals']}


def pair(prefix):
    return Symbol(prefix+'a'),Symbol(prefix+'b')


def check_rows(folder):
    parent,new=[load(folder/i) for i in ('../sextic_family94_20261212/parent-system.json','system.json')]
    modified={'raw.inverse','Hsel','joint.gauge','lo_weight','pZ.a','pZ.b','A',
              'Sshort.a','Sshort.b','Psidef.a','Psidef.b'}
    removed={'joint.cover_square','csinv'}
    assert len(parent)==110 and len(new)==109
    assert set(new)-set(parent)=={'raw.inverse'} and set(parent)-set(new)==removed
    assert all(new[name]==parent[name] for name in set(new)-modified)
    u,c,F,J,M,w,ell,co,cs=map(Symbol,('rawinv','raw','F','J','Hsel','cover','ls','x155','cs'))
    a,b=R(25,16),R(9,16)
    def compare(observed,expected):
        ratio=cancel(observed/expected)
        assert ratio.is_Rational and ratio!=0
    compare(new['raw.inverse'],u*c-1)
    compare(new['Hsel'],J*M-w*(w-1))
    shift = new['joint.gauge'].subs(M,F*w*(w-1))
    compare(shift,F*(c*w*(w-1)-(w-a)**2*(w-b)))
    compare(new['lo_weight'],u*co-(w-b-M)**2)
    xh=add(multiply((Symbol('x17'),Symbol('x18')),(Symbol('x17'),Symbol('x18'))),
           multiply(D,(Symbol('x15'),Symbol('x16'))))
    Qz=pair('pZ')
    Qm=pair('pT')
    z=pair('Zratio')
    t=pair('Tscaled')
    h_m,s_m,t_m=map(pair,('th','ts','tt'))
    h_z,s_z,t_z=map(pair,('zh','zs','zt'))
    C=Symbol('C')
    expected={
      'pT':add(Qm,scale(-1,multiply(h_m,add(h_m,s_m,t_m)))),
      'pZ':add(scale(ell,Qz),scale(-1,multiply(h_z,add(h_z,s_z,t_z)))),
      'zquot':add(scale(C*C,multiply(Qz,z)),scale(-1,xh)),
      'Tscaled':add(multiply(Qm,t),scale(-337**2*cs,Qz)),
      'Sshort':add(pair('Sshort'),scale(-c,(Symbol('x50'),2*Symbol('x51'))),
                   scale(-1,multiply(z,z)),scale(-1,multiply(t,t))),
      'Psidef':add(scale(u,pair('Psi')),scale(-1,multiply((Symbol('x150'),Symbol('x151')),
                                                         add((u,0),pair('Sshort'))))),
    }
    for tag,values in expected.items():
        for j,value in zip('ab',values,strict=True):
            assert expand(new[f'{tag}.{j}']-value)==0
    assert new['A']==parent['A'].subs(Qz[0],ell*Qz[0])
    assert new['ls_weight']==u*cs-ell**2
    return dict(preserved_rows=len(set(new)-modified),modified_or_added_rows=len(modified))


def check_norms():
    y0=(0,2)
    tangent=multiply(add(scale(3,multiply(a0,a0)),scale(-1,D)),inverse(scale(2,y0)))
    xP=add(multiply(tangent,tangent),scale(-2,a0))
    d=(3,-1)
    values=(xP,add(xP,scale(-1,d)),add(xP,d),d)
    expected=(R(41**2,64),R(17**2,64),R(63**2,64),R(7))
    assert tuple(map(norm,values))==expected
    # The translation abscissae are -D/xP, d*(xP+d)/(xP-d),
    # and -d*(xP-d)/(xP+d). Each ratio is a 193-unit in both slots.
    candidates=(xP,multiply(scale(-1,D),inverse(xP)),
                multiply(d,multiply(values[2],inverse(values[1]))),
                multiply(scale(-1,d),multiply(values[1],inverse(values[2]))),d,scale(-1,d))
    for p in (193,):
        roots=[i for i in range(p) if i*i%p==2]
        assert len(roots)==2
        for candidate in candidates:
            ca,cb=map(R,candidate)
            for root in roots:
                residue=(int(ca.p)*pow(int(ca.q),-1,p)+root*int(cb.p)*pow(int(cb.q),-1,p))%p
                assert residue
    return dict(reference_norms=[str(a) for a in expected], checked_193_slot_units=12)


def fixture(folder):
    parent_bytes=(folder/'../sextic_family94_20261212/parent-system.json').read_bytes()
    expected_parent='1fefe5d750509ca70e31cad9d345b4f0c5fd53d80d5e6237e4524492569ba58b'
    assert sha256(parent_bytes).hexdigest()==expected_parent
    data=json.loads((folder/'system.json').read_text())
    expected=json.loads((folder/'census.json').read_text())
    text=(folder/'expanded-fixture.txt').read_text(encoding='ascii')
    rows,squared=exact_expansion(data['residuals'],193**expected['fixture_exponent'])
    assert squared==parse_expanded(text)
    assert text==''.join(f'{v:+d}'+''.join(f'*x{j}' for j in m) for m,v in sorted(squared.items())).lstrip('+')+'\n'
    assert squared[(1,1,1,1)]==gcd(*squared.values())==1
    assert max(map(len,squared))==4 and set.union(*(set(m) for m in squared))==set(range(1,129))
    actual=dict(total_variables=data['variables'],residuals=len(rows),fixture_exponent=expected['fixture_exponent'],
                monomials=len(squared),coefficient_bits=max(abs(v).bit_length() for v in squared.values()),
                bytes=len(text),sha256_expanded=sha256(text.encode('ascii')).hexdigest())
    assert actual==expected and all(max(map(len,row))==2 for row in rows)
    tests=0
    random=Random(40128129)
    for p,_ in product((2,3,5,7,193,337,359,1009),range(5)):
        v=[0]+[random.randrange(p) for _ in range(data['variables'])]
        assert eval_mod(squared,v,p)==sum(eval_mod(row,v,p)**2 for row in rows)%p
        tests+=1
    return dict(status='PASS',**actual,degree=4,content=1,pure_input_coefficient=1,modular_checks=tests)


if __name__=='__main__':
    print(json.dumps(dict(**fixture(folder),**check_rows(folder),**check_norms()),indent=2))
