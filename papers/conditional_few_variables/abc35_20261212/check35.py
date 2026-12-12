"""Rebuild the 35-variable sextic from the pinned 37-coordinate table."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import json

script_dir = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("parent", type=Path, nargs="?", default=script_dir / "../../../computation/affine_contact_width_20261209/sextics/system-37.json")
parser.add_argument("--output", type=Path, help="Optional JSON row table destination")
args = parser.parse_args()
raw = args.parent.read_bytes()
assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="77c6665dd5563cb9a3cd52ccc3a5d2b293f5d40e"
source=json.loads(raw)
assert source["variables"]==37 and source["parameter"]=="B" and source["input"]==1
def sparse(row):
    d={(tuple(t["monomial"]),t["parameterPower"]):int(t["coefficient"]) for t in row["terms"]}
    assert len(d)==len(row["terms"]) and all(tuple(sorted(m))==m for m,e in d)
    return d
old={r["name"]:sparse(r) for r in source["residuals"]}
assert len(old)==27
assert {name for name,r in old.items() if any(25 in m for m,e in r)}=={"gate.squareReciprocal","commonScale.product"}
def polys(items):
    return {(tuple(sorted(m)),0):c for m,c in items}
def down(ix):
    assert ix!=25
    return ix-int(ix>25)
assert old["commonScale.product"]==polys([((),7),((25,25,32),-1),((27,28,32),1)])
rows={}
for name,row in old.items():
    if name=="gate.squareReciprocal":
        continue
    if name=="commonScale.product":
        rows["absorbed.product"]=polys([
            ((26,27,31),1), ((30,30,31),-1), ((30,31,31),-2), ((31,31,31),-1),
            ((30,31),12), ((31,31),5), ((30,30),7), ((31,),-1)])
    else:
        rows[name]={(tuple(down(ix) for ix in m),e):c for (m,e),c in row.items()}
assert rows["commonScale.first"]==polys([((25,25),1),((26,26),-1),((28,28,31),-7)])
assert rows["commonScale.second"]==polys([((25,25),1),((27,27),-1),((29,29,31),-7)])
assert rows["sharedD"]==polys([((23,23),1),((23,30),-2),((23,31),-2),((24,24),-2),((31,31),1)])
assert Counter(max(len(m) for m,e in r) for r in rows.values())=={2:10,3:16}

# Replace old X2,X4 by X3, and replace h0 by Y = 2h0 + 7X^2 - X3.
mid=rows
assert {n for n,r in mid.items() if any(set(m)&{1,8,21,22} for m,e in r)}=={
    "pair.differenceReal","height.betaSquare","height.betaFourth","height.M",
    "joint.clearedScale.0","joint.clearedScale.1"}
rows={}
for name,row in mid.items():
    if name=="pair.differenceReal":
        assert row[(8,),0]==1
        new={k:2*c for k,c in row.items()}
        new[(8,),0]=1
        new[(1,1),0]=-7
        new[(21,),0]=1
        rows["pair.shiftedTrace"]=new
        continue
    if name=="height.betaSquare":
        rows["height.betaCube"]=polys([((1,1,1),1),((21,),-1)])
        continue
    if name=="height.betaFourth":
        continue
    if name=="height.M":
        rows[name]={((31,),0):1,((),1):-1,((8,8,8),0):-8,((21,21,21),0):-8}
        continue
    def move(m):
        v=[]
        for i in m:
            if i==22:
                assert name.startswith("joint.clearedScale.")
                v.extend((1,21))
            else:
                v.append(i-int(i>22))
        return tuple(sorted(v))
    rows[name]={(move(m),e):c for (m,e),c in row.items()}
assert Counter(max(len(m) for m,e in r) for r in rows.values())=={2:8,3:17}
assert rows["sharedD"]==polys([((22,22),1),((22,29),-2),((22,30),-2),((23,23),-2),((30,30),1)])
if args.output:
    residuals=[{"name":n,"terms":[dict(coefficient=str(c),monomial=list(m),parameterPower=e) for (m,e),c in sorted(r.items())]} for n,r in rows.items()]
    args.output.write_text(json.dumps(dict(variables=35,input=1,parameter="B",residuals=residuals),indent=2)+"\n")
# Sparse unordered multiplication, then ordered multiplication in exponent vectors.
coeff=defaultdict(int)
second=defaultdict(int)
for row in rows.values():
    for (m,e),(n,f) in combinations_with_replacement(row.keys(),2):
        coeff[tuple(sorted(m+n)),e+f]+=row[m,e]*row[n,f]*(1+int((m,e)!=(n,f)))
    def vec(m,e):
        return tuple(m.count(i) for i in range(1,36))+(e,)
    vecs={vec(m,e):c for (m,e),c in row.items()}
    for a,c in vecs.items():
        for b,d in vecs.items():
            second[tuple(x+y for x,y in zip(a,b))]+=c*d
coeff={k:v for k,v in coeff.items() if v}
assert {vec(m,e):c for (m,e),c in coeff.items()}=={k:v for k,v in second.items() if v}
assert max(len(m) for m,e in coeff)==6
assert [(e,c) for (m,e),c in coeff.items() if m==(1,)*6]==[(0,1)]
print("35 variables, 8 quadratics, 17 cubics, degree 6, coefficient of X^6 = 1")
print(len(coeff),"parameter-separated terms and",len({m for m,e in coeff}),"coordinate profiles")
# Every parameter-dependent profile, and the sharp constant bound.
assert {(m,e):c for (m,e),c in coeff.items() if e}=={
    ((),2):1,((31,),1):-2,((8,8,8),1):16,((21,21,21),1):16}
assert coeff[(),0]==31747108 and coeff[(31,),0]==12127296
assert max(abs(c) for (m,e),c in coeff.items() if m and not e)<=12127296
assert len(coeff)==4178 and len({m for m,e in coeff})==4176
if not args.output:
    table=json.loads((script_dir/"system-35.json").read_text())
    assert (table["variables"],table["input"],table["parameter"])==(35,1,"B")
    assert {r["name"]:sparse(r) for r in table["residuals"]}==rows
for bv in (1,9,65,257):
    spec=defaultdict(int)
    for (m,e),c in coeff.items():
        spec[m]+=c*bv**e
    spec={k:v for k,v in spec.items() if v}
    assert gcd(*spec.values())==1
    assert {ix for m in spec for ix in m}==set(range(1,36))
    print("B",bv,"terms",len(spec),"max",max(map(abs,spec.values())))
def value(name,data):
    ans=0
    for (m,e),c in rows[name].items():
        assert e in (0,1)  # B = 1 in these evaluations
        for i in m:
            c*=data[i]
        ans+=c
    return ans
for u in range(-5,6):
    for ds in range(-5,6):
        for v in range(-7,8):
            w=2*v+3
            L=u+ds
            assert value("absorbed.product",{25:v,26:w,29:ds,30:u})==u*(v*w-(L+1)**2)+7*L**2
# The change of scale on arbitrary common-scale values is an exact identity.
for u in (F(-3,2),F(1,7),F(5,2)):
    for L in (F(1,3),F(-2,3),F(1),F(-1)):
        T=1+1/L
        U,V,W,p,q=map(F,(1,2,-3,4,-5))
        data={24:L*U,25:L*V,26:L*W,27:L*p/u,28:L*q/u,29:L-u,30:u}
        assert value("absorbed.product",data)==u*L**2*(V*W-T**2+7/u)
        assert value("commonScale.first",data)==L**2*(U**2-V**2-7*p**2/u)
        assert value("commonScale.second",data)==L**2*(U**2-W**2-7*q**2/u)
count=0
for j in range(1,100,2):
    for vc in range(-80,81):
        for vj in range(-160,161,2):
            vals=[0,2*j+4*vc,j+vj]
            assert vals.count(min(vals))==1
            count+=1
    for ell in range(-100,j//2+1):
        assert (2*ell-j)%2==1 and 2*ell-j<min(0,2*ell)
print("Foreign valuation profiles checked:",count)
gamma=F(1001,3995)
delta=F(1,666)
lower=(F(3,2)-12*delta-(F(3,2)+delta)*(1+2*gamma)/3)/(1+delta)
assert lower==F(388813,532933)
assert lower-F(5,2)*gamma==F(109959,1065866)

for n in range(-100,101):
    for tr in (-6,-5,0,1,17,100,10001):
        x3=n**3
        y=n**2*(tr+7)-x3
        s=n**9+y**3
        assert s==(x3+y)*(x3*x3-x3*y+y*y)
        assert s>0 or n==0
        assert value("height.betaCube",{1:n,21:x3})==0
        assert value("height.M",{31:8*s+1,8:y,21:x3})==0
