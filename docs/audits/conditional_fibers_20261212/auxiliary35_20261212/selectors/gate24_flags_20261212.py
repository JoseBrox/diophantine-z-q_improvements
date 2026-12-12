from itertools import product
from sympy import *
from itertools import product
w,v=3,2
s=sqrt(2)
def bar(x): return x.xreplace({s:-s})
alpha=Rational(1-v*w,1-v*v)
beta=Rational(v-w,1-v*v)
Q=Rational(w+v-2,2*(w-1))
d=alpha*Q
E=Matrix([1,s]);F=alpha*E+beta*bar(E)
C=F+w*bar(E)
A=Matrix([1,*(d*E)])
B=Matrix([-1,*(C-d*E)])
U=Matrix([-1,*(E-d*E)])
V=Matrix([1,*(d*E-F)])
refs=[A,B,-A-B]
movs=[U,V,-U-V]
print(alpha,beta,Q,d)
print(refs,movs)
def status(i,j,k,l):
 M=Matrix.hstack(refs[i],bar(refs[k]),movs[j],bar(movs[l]))
 ns=M.nullspace()
 if len(ns)!=1:return ('RANK',len(ns))
 x,y,z,t=ns[0]
 if x*y*z*t==0:return ('ZERO',tuple(ns[0]))
 r1=simplify(z/x);r2=simplify(t/y)
 W=simplify([1,-1,0][i]*x+[1,-1,0][k]*y)
 H=int(i!=0);J=int(j!=0);K=int(k!=0);L=int(l!=0)
 if W==0:return ('Wzero',r1,r2)
 if r1!=r2:return ('WRONG',r1,r2)
 if H==K and J==L:return ('UNSAFE',r1)
 if H==K:return ('cheap',r1)
 if J==L:return ('excluded',r1)
 u=Rational(K-H,L-J)/r1
 if u!=1:return ('sign',r1)
 return ('good',r1)
for i,j,k,l in product(range(3),repeat=4):
 if (i,j)>(k,l):continue
 print((i,j),(k,l),status(i,j,k,l))
