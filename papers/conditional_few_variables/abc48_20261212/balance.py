"""Generate and validate the low-height 48-variable coefficient prescription."""
from collections import defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
import json
import sys
import sympy as sp

from check48 import B, rows, xs

S = sp.Symbol("S")
T = 9*S
X = (None,) + xs
left, right = 2*T**2*X[41], sp.Rational(2, 3)*T**2*X[42]
rx, ry = 2*T**2*X[43], sp.Rational(4, 27)*T**2*X[44]
kx, ky = 2*T**2*X[45], 4*T**2*X[46]
changes = {8:T*X[8], 28:T*X[28], 40:S*X[40],
           41:(left+right)/2-16, 42:(right-left+8)/2,
           43:rx+16, 44:ry+16, 45:kx+65*rx+256, 46:ky+65*ry+256,
           47:18*T*X[47], 48:3*T**2*X[48]}
sub = {X[i]: value for i, value in changes.items()}
sub[B] = T**4-16
pulled = {name:sp.expand(r.xreplace(sub)) for name, r in rows.items()}
balanced = {}
for name, r in pulled.items():
    if name in ('contact.leftScaledValue', 'contact.rightValue'):
        side = 'left' if 'left' in name else 'right'
        k = kx if side == 'left' else ky
        r = sp.expand(r+4225*pulled[f'contact.{side}Fourth'])
        multiplier = S*X[40]*sub[X[47]] if side == 'left' else sub[X[48]]*sub[X[46]]
        assert sp.expand(r-multiplier+k*(k-720)) == 0
    q = sp.Poly(r, *xs, S, domain="QQ")
    delta = min(m[-1] for m in q.monoms())
    q = sp.Poly(sp.cancel(r/S**delta), *xs, S, domain="QQ")
    content, prim = q.primitive()
    assert sp.expand(prim.as_expr()*content*S**delta-r) == 0
    balanced[name] = prim.as_expr()

def coeffs(p):
    for exps, v in sp.Poly(p, *xs, S, domain='ZZ').terms():
        yield tuple(i for i, count in enumerate(exps[:-1],1) for _ in range(count)), exps[-1], int(v)

terms = defaultdict(int)
out = []
for name, p in balanced.items():
    row = list(coeffs(p))
    assert max(len(m) for m,e,c in row) == 2
    for (m,e,c),(n,f,d) in combinations_with_replacement(row,2):
        terms[tuple(sorted(m+n)),e+f] += c*d*(1 if (m,e)==(n,f) else 2)
    out.append(dict(name=name,terms=[dict(monomial=m,parameterPower=e,coefficient=str(c)) for m,e,c in row]))
other = {(m,e):v for m,e,v in coeffs(sum(r**2 for r in balanced.values()))}
assert {k:v for k,v in terms.items() if v} == other
cs = defaultdict(lambda: sp.Integer(0))
for (m,e),v in other.items():
    cs[m] += v*S**e
assert cs[1,1,1,1] == 1
assert set().union(*map(set,cs)) == set(range(1,49))
print(len(cs), len(other), cs[()])
bound = 9*T**4+5
assert cs[()] == bound
for m, c in cs.items():
    for sign in (-1,1):
        poly = sp.Poly((bound+sign*c).subs(S,S+3),S)
        assert all(v>=0 for v in poly.all_coeffs()), (m,c)
data = dict(variables=48, input=1, parameter='S', parent_B='(9*S)^4-16', residuals=out)
path = Path(__file__).with_name('system-48.json')
if '--write' in sys.argv:
    path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text()) == json.loads(json.dumps(data))
print("Verified primitive degree 4, exact maximum 9B+149 on the odd ray S >= 3.")
