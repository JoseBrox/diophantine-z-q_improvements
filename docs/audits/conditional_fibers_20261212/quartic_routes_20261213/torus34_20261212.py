import sympy as s
m,l,n,p,j=s.symbols('m l n p j')
S=[n+l,p-m,m*n+l*p,m*p-j,l*n+j]
X=s.symbols('X Y Z T U')
G=s.groebner([2*m*m-l*l-j,2*n*n-p*p-j],l,p,m,n)
Q=[(X[a]*X[b],G.reduce(s.expand(S[a]*S[b]))[1]) for a in range(5) for b in range(a+1)]
B=[s.Poly(i,l,p,m,n).as_dict() for _,i in Q]
T=sorted(set(ex for t in B for ex in t))
M=s.Matrix([[t.get(ex,0) for t in B] for ex in T])
for v in M.nullspace():
 print(s.factor(sum(q*x for (q,_),x in zip(Q,v))))
