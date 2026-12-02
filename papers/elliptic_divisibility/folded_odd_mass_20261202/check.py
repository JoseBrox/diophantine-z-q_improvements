from itertools import product,combinations
from random import Random
O=[[int(x) for x in r] for r in ['01111','10110','11011','11100','10100']]
pr=[(0,1,1,0),(0,0,1,0),(0,1,0,0),(0,0,0,1),(1,1,1,1),(1,0,1,1),(0,0,0,0)]+[(0,0,0,0)]*9
s,l,t,phi=map(list,zip(*pr));n=len(pr)
u=[1]+[0]*4+[1,0]+[1]*9;v=[0]*5+[1,1]+[1]*5+[0]*4
free=[(i,j) for i in [1,2,3,4,6] for j in range(7,16)]+[(i,j) for i in range(8,12) for j in range(12,16)]+[(5,6)]
m=len(free)

def mat(e,g,w):
 W=[[0]*n for _ in range(n)]
 def edge(i,j,b):W[i][j]=b;W[j][i]=b^(s[i]&s[j])
 for i in range(1,n):edge(0,i,phi[i])
 for i in range(4):edge(i+1,5,e[i]);edge(i+1,6,g[i])
 for i in range(7,n):edge(5,i,1)
 for i,j in combinations(range(5),2):edge(7+i,7+j,O[i][j])
 for i,j in combinations(range(1,5),2):edge(11+i,11+j,O[i][j])
 for j in range(1,5):edge(7,11+j,O[0][j])
 for k,(i,j) in enumerate(free):edge(i,j,(w>>k)&1)
 return [sum(x<<j for j,x in enumerate(r)) | ((sum(r)%2)<<i) for i,r in enumerate(W)]

def dot(x,y):return (x&y).bit_count()%2
ui=sum(x<<i for i,x in enumerate(u));vi=sum(x<<i for i,x in enumerate(v))

def residual(K):
 return sum((dot(K[i],ui)^(l[i]&v[i])^l[i]^t[i])<<i for i in range(n)) | sum((dot(K[i],vi)^(s[i]&v[i])^t[i])<<(n+i) for i in range(n))

def rank(K):
 d={}
 for x in K:
  while x:
   i=x.bit_length()-1
   if i not in d:d[i]=x;break
   x^=d[i]
 return len(d)

zero=(0,)*4
base=residual(mat(zero,zero,0));cols=[residual(mat(zero,zero,1<<i))^base for i in range(m)]
piv={};null=[]
for j,x in enumerate(cols):
 w=1<<j
 while x:
  i=x.bit_length()-1
  if i not in piv:piv[i]=(x,w);break
  y,z=piv[i];x^=y;w^=z
 else:null.append(w)
assert n==16 and m==62 and len(piv)==26 and len(null)==36
assert sum(s)%2==0 and sum(l)%2==1 and sum(t)%2==0
assert sum((a^b)*c for a,b,c in zip(s,l,v))%2==1
assert sum(a*(b^c) for a,b,c in zip(s,u,v))%2==0
assert sum((a^b)*c for a,b,c in zip(s,t,u))%2==sum(a*b for a,b in zip(t,v))%2
rng=Random(20261202); records=[]
for e in product(range(2),repeat=4):
 if sum(e)%2:continue
 for g in product(range(2),repeat=4):
  b=residual(mat(e,g,0));w=0
  while b:
   i=b.bit_length()-1
   assert i in piv,(e,g)
   y,z=piv[i];b^=y;w^=z
  for k in range(5000):
   K=mat(e,g,w)
   assert residual(K)==0
   if rank(K)==n-1 and rank([x|(l[i]<<n) for i,x in enumerate(K)])==n:
    assert all(x.bit_count()%2==0 for x in K)
    assert all(((K[i]>>j)^(K[j]>>i))&1 == (s[i]&s[j])^(s[i] if i==j else 0) for i in range(n) for j in range(n))
    records.append((e,g,w));break
   w^=null[rng.randrange(len(null))]
  else:raise AssertionError((e,g,'rank'))
assert len(records)==128
print('PASS: 128 sixteen-vertex graphs; exact target equations and ranks (15,16)')

# Four-bit folding: the only invisible nonzero raw pattern is prohibited
# by the odd scalar / square scale alternative. Suffix 1 = odd growth weight.
allowed=[]
for r,a,b,g in product(range(2),repeat=4):
 if r*a*b:continue
 f=(r^g,a^g,b^g)
 if sum(f)==2:continue
 if f==(0,0,0):assert (r,a,b,g)==(0,0,0,0)
 if f==(1,1,1):assert (r,a,b,g)==(0,0,0,1)
 if r:assert f in ((1,0,0),(0,1,0),(0,0,1))
 if g:assert f!=(0,0,0)
 allowed.append(((r,a,b,g),f))
assert len(allowed)==8
print('PASS: eight surviving raw/cover parity cases')

# At odd J depth d, clip(A) has valuation max(2v(A),-d).
# The raw gate is clipped, multiplied by a fixed suppression factor,
# and mapped to a nonnegative gate. Its power 2k+1 handles inactive tests.
for d in range(-19,20,2):
 for a,g in product(range(-20,21),repeat=2):
  ca=max(2*a,-d); cg=max(2*g,-d)
  for k in (1,2,16,528):
   for e in (0,2):
    G=cg+e; gate=max(0,2*G-d)
    w=min(0,(1-4*k)*d+2*((2*k+1)*gate+ca))
    if d+2*w>=0 and e==0 and g<=0:
     assert d>0 and a>=k,(d,a,g,k)
    if d==1 and (e==2 or g>0 or a>=k):
     assert w==0,(d,a,g,k,e)
print('PASS: 268960 local gate/tag valuation instances')
