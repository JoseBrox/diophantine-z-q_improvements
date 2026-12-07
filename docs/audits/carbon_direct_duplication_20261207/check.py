from fractions import Fraction as F
from itertools import product
class K(tuple):
 def __new__(cls,a=0,b=0): return tuple.__new__(cls,(F(a),F(b)))
 def __add__(a,b):
  b=b if isinstance(b,K) else K(b); return K(a[0]+b[0],a[1]+b[1])
 __radd__=__add__
 def __neg__(a): return K(-a[0],-a[1])
 def __sub__(a,b): return a+-b if isinstance(b,K) else a+K(-b)
 def __rsub__(a,b): return -a+b
 def __mul__(a,b):
  b=b if isinstance(b,K) else K(b);return K(a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
 __rmul__=__mul__
 def __truediv__(a,b):
  b=b if isinstance(b,K) else K(b);d=b[0]**2-2*b[1]**2;assert d;return a*K(b[0]/d,-b[1]/d)
 def __pow__(a,n):
  if n<0:return (K(1)/a)**(-n)
  r=K(1)
  while n:
   if n&1:r=r*a
   a=a*a;n//=2
  return r
D=K(11,-6);O=None;T=(K(),K());R=(K(1,1),K(0,2))
def add(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and y==-v:return None
 l=(3*x*x-D)/(2*y) if P==Q else (v-y)/(u-x)
 X=l*l-x-u;Y=l*(x-X)-y
 assert Y*Y==X**3-D*X
 return X,Y
pts=[];P=None
for i in range(1,9):
 P=add(P,R);pts += [P,add(P,T)]
count=0
for P in pts:
 x,y=P;s=y/x
 assert add(P,P)[0]==(s**4+4*D)/(4*s*s)
for P,Q in product(pts,repeat=2):
 x,y=P;u,v=Q;s=y/x;t=v/u
 if s*s==t*t:continue
 b=x+D/x;c=u+D/u;A=add(P,Q)
 assert A is not None and A[0]!=K()
 assert A[0]==(b*c+s*s*t*t+4*D)/(2*(s+t)**2)
 assert K(1)/A[0]==(b*c-s*s*t*t-4*D)/(2*D*(s-t)**2)
 assert A[1]/A[0]==(t*b-s*c)/(s*s-t*t)
 assert (t*b-s*c)*(t*b+s*c)==(s*s-t*t)*(s*s*t*t-4*D)
 count+=1
print('duplication',len(pts),'addition',count)
for specified in [False,True]:
 nc,dc=(7,6) if specified else (3,2)
 co=dc+2*(nc+6)
 du=93 if specified else 92
 nu=114 if specified else 113
 cs=dc+max(6+2*du,2*nu)*2
 LO=21*co+124; NO=LO+15+15+43
 LS=3*cs+2*28+2*6; NS=LS+49
 NP=NO+NS; LP=LO+LS
 K0=max(dc+2*max(NP,LP),nc+NP+LP)
 wt=max(2*K0,nc+dc+4*max(NP,LP))+2*max(2*dc+4,2*nc)
 env=2*((wt+3)//4)+42+8+112+(114 if specified else 0)
 guard=38+(7+2+19+6+2*216 if specified else 4+11+6+216)
 deg=(2**(19 if specified else 17))*(1+env+guard)
 print('specified',specified,'weights',NP,LP,wt,env,guard,'degree',deg)
 assert deg==(2909274112 if specified else 608436224)
