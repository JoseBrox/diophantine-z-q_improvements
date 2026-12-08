#!/usr/bin/env python3
"""Finite rational checks for the effective Vojta anchor transfer.
Not a check of the conjectures, algebraic-geometry algorithm or inherited arithmetic."""
from fractions import Fraction as Q
from math import gcd

eta = Q(1,10)
delta = Q(1,666)
trace_t = (1+Q(1,3))/(2-eta-eta/3)
trace_d = (1+eta*trace_t)/3
trace_a = (1+trace_d+eta*trace_t)/4
assert (trace_t,trace_d,trace_a) == (Q(5,7),Q(5,14),Q(5,14))
margin8 = Q(347,200)-Q(13,4)*trace_d
margin6 = Q(3,4)-Q(25,2)*delta-(Q(5,4)+delta)*Q(5,16)
assert margin8 == Q(201,350) > Q(1,10)
assert margin6 == Q(7249,21312) > Q(1,10)
# Check disjoint cancellation in the trace-anchor rational expression.
qs = sorted({Q(a,b) for a in range(-9,10) for b in range(1,10)})
n = 0
for x in qs:
    if not x:
        continue
    for t in qs:
        A,D,a,b = abs(x.numerator),x.denominator,t.numerator,t.denominator
        N = a*a+b*b
        g1,g2 = gcd(D**4,N),gcd(A**4,b*b)
        assert gcd(g1,g2)==1
        g=g1*g2
        s=x**4*(t*t+1)
        assert s == Q(A**4*N,D**4*b*b)
        assert (s.numerator,s.denominator)==(A**4*N//g,D**4*b*b//g)
        n+=1
print("Exact trace margins:",margin8,margin6)
print("Trace-anchor gcd fixtures:",n)
