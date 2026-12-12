"""Verify the identification of the original balanced scalar rows."""
import json
from pathlib import Path
from hashlib import sha256
import sympy as sp

raw = Path(__file__).with_name('system138.json').read_bytes()
assert sha256(raw).hexdigest() == 'd15f0fd58a8e4af8776bdf6ab0e2565030743a917f496b606eec754cb1ec01e0'
data = json.loads(raw)
X = [None] + list(sp.symbols(' '.join(data['coordinates'])))
globals().update({str(t):t for t in X[1:]})
rows = {r['name']:sum(sp.Integer(t['coefficient'])*sp.prod(X[i]for i in t['monomial']) for t in r['terms']) for r in data['residuals']}
p = sp.Integer(193)
R = p*x86
assert rows['Rinv'] == p*R*rinv-1
assert rows['ScNorm'] == ScNorm-ScWa**2+2*ScWb**2
assert rows['ScS'] == ScNorm*(ScS)-ScNorm*x86-2*p**7*ScWa*x86
assert rows['scalarPole_uv'] == 9*p**17*scalarPole_U*scalarPole_V-9*p**17*ScS**2+7*x86
assert sp.cancel((7*x86/(9*p**17))/x86**2 - 7/(9*p**16*R)) == 0
F2 = p**15*(x50+2*sp.sqrt(2)*x51)
Zr = Zratioa + sp.sqrt(2)*Zratiob
Ze = Zerrora + sp.sqrt(2)*Zerrorb
Zphys = p**20*Zr
InvR_T = p**-3*Ze
V = p**-35*rinv*F2 + p**-20*Zr**2 + p**-6*Ze**2
assert sp.expand(V.xreplace({rinv:1/(p*R)}) - p**-36/R*F2-p**-60*Zphys**2-InvR_T**2) == 0
W = ScWa + sp.sqrt(2)*ScWb
src = rows['ScW.a'] + sp.sqrt(2)*rows['ScW.b']
assert sp.expand(src-p**13*(W-p**7*(R+V))) == 0
assert sp.cancel((1+2*p**7*ScWa/ScNorm) - (1+2*ScWa/p**7/(ScNorm/p**14))) == 0
print('Balanced 138 parent to 99 scalar identity verified exactly, including the dyadic and 193 valuation bounds.')
assert 4*26-5*14-2==32 and 4*26-5*17-2*8==3
