"""Finite checks for delta_selector_20261212.md."""
from itertools import product,combinations_with_replacement
import sympy as sp
import sys
n=1009
rho=439
assert rho*rho%n==2
def inv(x):return pow(int(x),-1,n)
def rref(matrix):
 a=[list(r) for r in matrix]
 w=len(a[0]);h=len(a);i=0
 cols=[]
 for j in range(w):
   k=next((k for k in range(i,h) if a[k][j]%n),None)
   if k is None:continue
   a[i],a[k]=a[k],a[i]
   s=inv(a[i][j])
   a[i]=[(v*s)%n for v in a[i]]
   for k in range(h):
    if k!=i and a[k][j]%n:
     c=a[k][j]%n
     a[k]=[(x-c*y)%n for x,y in zip(a[k],a[i])]
   cols.append(j)
   i+=1
   if i==h:break
 out=[]
 for c in range(w):
   if c in cols:continue
   v=[0]*w;v[c]=1
   for k,j in enumerate(cols):v[j]=-a[k][c]%n
   out.append(v)
 return out
def frame(s):
 B=2+s;C=2-s;D=3+s;P=4+2*s;Q=-B-D
 return [[-1,0,C,5-2*s],[-1,0,0,2-s],[0,0,C,3-s]],[[ 1,0,P,-5+2*s],[1,0,0,0],[0,0,P,-5+2*s]]
def flips(v):return [v[1],v[0],v[3],v[2]]
def project(col):
 w,t,L,T=col
 x=(w+t)*inv(2)%n;y=(w-t)*inv(2*rho)%n
 z=(L+T)*inv(2)%n;h=(L-T)*inv(2*rho)%n
 return [x+3*y+z+2*h,x-y+4*z-h,2*x+y-z+3*h]
def delta(s,l,omega):
 B=2-s;nu=6+s
 return [nu*nu,-B*B,omega+s][l]
def flags(omega):
 A,U=frame(rho);B,V=frame(-rho)
 B,V=[[flips(v) for v in m] for m in (B,V)]
 A,U,B,V=[[project(v) for v in m] for m in (A,U,B,V)]
 counts=[0,0,0]
 for a,b,u,v in product(range(3),repeat=4):
   k=rref(zip(A[a],B[b],U[u],V[v]))
   x,y,z,t=k[0]
   q=(delta(rho,a,omega)*x*x+delta(-rho,b,omega)*y*y)%n
   if (a,b,u,v)==(2,2,2,2):
     assert len(k)==2
     counts[2]+=1
   elif (a,b,u,v) in {(0,1,0,1),(1,0,1,0)}:
     assert len(k)==1 and q==0 and x==z and y==t and all(k[0])
     counts[1]+=1
     print("canonical", (a,b,u,v), k)
   else:
     assert len(k)==1 and q!=0
     counts[0]+=1
 assert counts==[78,2,1]
 minors=0
 for u,v in product(range(3),repeat=2):
   for j in range(3):
     m,n0=[i for i in range(3) if j!=i]
     assert (U[u][m]*V[v][n0]-U[u][n0]*V[v][m])%n!=0
     minors+=1
 print("counts",counts,"nonzero moving minors",minors)

def third():
 import sympy as sp
 A,U=frame(rho);B,V=frame(-rho)
 B,V=[[flips(v) for v in m] for m in (B,V)]
 A,U,B,V=[[project(v) for v in m] for m in (A,U,B,V)]
 k=rref(zip(A[2],B[2],U[2],V[2]))
 q=sp.symbols('q')
 x,y,z,t=[u+q*v for u,v in zip(*k)]
 d=sp.Poly(delta(rho,2,7)*x*x+delta(-rho,2,7)*y*y,q,modulus=n)
 e=sp.Poly(z*y-t*x,q,modulus=n)
 assert d.degree()==2 and d.TC() and d.gcd(e).degree()==0
 print(d,e,d.gcd(e),d.TC(),d.LC())


def symbolic():
    a,b,w,f = sp.symbols("a b w f")
    lm = (2*a+b**2)/(2*b)
    k = 2*a*b
    xx = a+k/f
    raw = xx*(w*w-a-xx)-a*(w+b)**2
    assert sp.cancel(raw*f*f/k-(f*w*(w-f)-lm*f*f-3*a*f-k))==0
    wo,wj,ro,rj,lo,lj,B,C,E,P = sp.symbols("wo wj ro rj lo lj B C E P")
    Q = -B-E
    L = B*wj+C*(wo-lo)+P*(wo-ro)+Q*rj+E*lj
    eta = -C*lo+E*lj-P*ro+Q*rj
    assert sp.expand(L-(C+P)*wo-B*wj-eta)==0
    assert sp.expand(B*wo+E*(wo-lo)+Q*wo+E*lo)==0
    assert sp.expand((wo-lo)*(wo+lo)-wo**2)==-lo**2
    assert sp.expand((wo-lo)**2-(wo-lo)*(wo-lo))==0
    assert sp.expand((C+P)**2*wo**2-B**2*wj**2+2*(C+P)*eta*wo
                     -((C+P)*wo+eta)**2+B**2*wj**2)==sp.expand(-eta**2)
    print("symbolic chord, offsets and leading quadratic pass")

if __name__ == "__main__":
    assert sp.isprime(n)
    symbolic()
    flags(7)
    third()
