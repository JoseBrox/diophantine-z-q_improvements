from sympy import *
from itertools import product
s=sqrt(2)
def bar(x): return x.xreplace({s:-s})
eps=3+2*s
lam=-s*(1+eps)
c=simplify(1/bar(lam))
A=Matrix([0,-2,s])
B=Matrix([1,s,0])
U=simplify(s*B+s*eps*bar(B))
V=simplify(c*A)
print(A,B,U,V,lam,c)
print(simplify(A+U+lam*(bar(B)+bar(V))))
refs=[A,B,-A-B]
movs=[U,V,-U-V]
t=symbols('t')
for i,j,k,l in product(range(2),repeat=4):
 if (i,j)>(k,l):continue
 M=Matrix.hstack(refs[i],bar(refs[k]),movs[j],bar(movs[l]))
 ns=M.nullspace()
 print((i,j),(k,l),end=' ')
 if len(ns)>1:
  print('rank',M.rank(),[tuple(map(simplify,e)) for e in ns])
 else:
  X,Y,Z,T=map(simplify,ns[0])
  if simplify(X*Y*Z*T)==0:print('zero',X,Y,Z,T)
  else:print('ratios',simplify(Z/X),simplify(T/Y))
