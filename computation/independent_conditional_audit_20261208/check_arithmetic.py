from fractions import Fraction as Q
from math import isqrt
delta=Q(1,666)
for n,gamma,dm,low,margin in [
 (43,Q(1001,5994),Q(3998,8991),Q(4876117,5996997),Q(9489463,23987988)),
 (42,Q(500,1499),Q(1505,4497),Q(2933539,2999499),Q(432289,2999499)),
 (41,Q(1009,5946),Q(498,991),Q(480117,660997),Q(2396389,7931964))]:
 assert (Q(3,2)-12*delta-(Q(3,2)+delta)*dm)/(1+delta)==low
 assert low-Q(5,2)*gamma==margin>0
 print(n,margin)
g=Q(503,3976); lam=Q(1000,497)
assert Q(347,200)-Q(21,16)*Q(1,1000)*lam-Q(5,2)*g==Q(140759,99400)>0
g=Q(10017,19931); lam=Q(59999,19931)
assert Q(347,200)-Q(13,4)*g-Q(3,4)*Q(1,10000)*lam==Q(80821403,797240000)>0
assert Q(347,200)-Q(13,16)==Q(369,400)
hx,hy,dx,dy,dm=Q(1,2),Q(3,2),Q(1,2),Q(1),Q(1,2)
assert hx+hy>=1 and abs(hx-hy)<=1 and dx+dy<=dm+hx+hy-1 and abs(dx-dy)<=dm
assert 6*hx-hy-2*dx-dy==-Q(1,2) and 2*hy-hx-dx-2*dy==0
count=npr=0
for p in range(41,350):
 if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
 npr+=1
 sq={k*k%p for k in range(1,p)}; ss=sq|{0}
 for b in range(1,p):
  if b not in (1,pow(4,-1,p)):
   assert any((1+b*(q-1))%p in sq and (1+b*(q-4))%p in sq for q in ss)
   count+=1
  assert any(b*(q-1)%p in sq and b*(q-4)%p in sq for q in ss)
  count+=1
assert (npr,count)==(58,21148)
print("passed",npr,count)
