from sympy import symbols, expand, cancel, Poly, Matrix
R,D,t,y,k,l=symbols('R D t y k l')
b=1-R*t; w=-t*b; h=(R*t**2+b**2)/2; x=(R*t**2-b**2)/2
P=(R*t**2+(1-2*R*t)/(1+R))**2
Q=(R*t**2-(1-2*R*t)/(1-R))**2
A=4*(y**2+R*k**2)/(1+R)**2
B=4*(R*k**2+D*l**2)/(1-R)**2
c=(1-R**2)/8; F=cancel(P-Q); G=cancel(P+c*t*F)
for d in [h+x-w-t,h-x-R*w-b,h**2-x**2-R*w**2,P-4*h**2/(1+R)**2,Q-4*x**2/(1-R)**2]:
 assert cancel(d)==0
assert cancel(Poly(F,t).LC()+8*R**2/(1-R**2))==0
M=Matrix([[1,-1],[1+c*t,-c*t]])
assert M.det()==1
for d in M*Matrix([A-P,B-Q])-Matrix([A-B-F,A+c*t*(A-B)-G]):assert cancel(d)==0
for expr in [A-B-F,A+c*t*(A-B)-G]:
 p=Poly(cancel(expr),t,y,k,l)
 assert p.total_degree()==3
 print('relative degree',p.total_degree(),'terms',len(p.terms()))
print('normalization, conic, chart, inverse and determinant checks passed')
