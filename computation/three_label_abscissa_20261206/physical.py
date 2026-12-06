"""Physical quadratic-field rows before the reversible ordinary c rescaling.

PARAM denotes 193**N. C is the separate common ordinary contact weight.
The two embeddings are represented in the basis (1, sqrt(2)).
"""
import sympy as s
C = s.Symbol('cu')
E = {}
var = {}
fieldnames = []

def scalar(n):
    if n not in var:
        var[n] = s.Symbol(str(n))
    return var[n]

class K:

    def __init__(self, a, b=0):
        self.a = a
        self.b = b

    def __add__(a, b):
        if not isinstance(b, K):
            b = K(b)
        return K(a.a + b.a, a.b + b.b)
    __radd__ = __add__

    def __neg__(a):
        return K(-a.a, -a.b)

    def __sub__(a, b):
        return a + -b

    def __rsub__(a, b):
        return b + -a

    def __mul__(a, b):
        if not isinstance(b, K):
            return K(a.a * b, a.b * b)
        return K(a.a * b.a + 2 * a.b * b.b, a.a * b.b + a.b * b.a)
    __rmul__ = __mul__

    def __pow__(a, n):
        if n == 2:
            return a * a
        raise ValueError

    def bar(a):
        return K(a.a, -a.b)

    def norm(a):
        return a.a * a.a - 2 * a.b * a.b

    def tr(a):
        return 2 * a.a

def kval(n):
    a, b = (scalar(n + 'a'), scalar(n + 'b'))
    fieldnames.append((a, b))
    return K(a, b)

def eq(n, x):
    if isinstance(x, K):
        eq(n + '.a', x.a)
        eq(n + '.b', x.b)
    else:
        E[n] = s.expand(x)

def pin(n, x):
    q = kval(n) if isinstance(x, K) else scalar(n)
    eq(n, q - x)
    return q

def old(i):
    return scalar('x' + str(i))

def ext(i, fac=1):
    return K(old(i), fac * old(i + 1))
D = K(11, -6)
f = ext(15)
S = ext(17)
Th = ext(99)
f2 = ext(50, 2)
b0sq = ext(19, 2)
r = old(86)
I = scalar('rinv')
x = old(1)
PARAM = s.Symbol('param')
input_scale = 7 * 193
g = 1 + 2 * (old(37) - x)
# I is the scaled reciprocal C^2/R.
eq('Rinv', I * r - PARAM ** 2)
# Three instances of the complete transported finite-difference chart.
pa = []
# The historical t register names now denote the difference index t-z.
for k in ['n', 't', 'z']:
    a, b, F, G, h, d = [kval(k + i) for i in ['s', 't', 'F', 'G', 'h', 'd']]
    pi = h + a + b
    eq(k + 'd1', d - pi * F)
    eq(k + 'd2', d - G * h)
    eq(k + 'sum', D * (F + G) - (a - b) * h + b * b)
    eq(k + 'unit', 1 - d * (a - b) + D * F * G)
    pa.append((a, b, F, G, h, pi))
pT = pin('pT', pa[1][4] * pa[1][5])
pZ = pin('pZ', pa[2][4] * pa[2][5])
xH = S ** 2 + D * f
Z = kval('Zratio')
ez = kval('Zerror')
eq('zquot', pZ * Z - xH)
scaled_multiplier = PARAM * 2 ** 26 * 3 ** 4 * 7 ** 2
eq('eqquot', pT * ez - I * scaled_multiplier * pZ)
# Cleared local comparisons and homogeneous Pell discrepancy.
es = []
for i, (a, b, *_) in enumerate(pa):
    es.append(pin('E' + str(i), S * b.bar() - Th.bar() * a))
num = kval('inputerror')
eq('inputerror', (num-pa[0][0]+4*S)*(1-input_scale*I) - 193 * 3 * s.Rational(45441143, 13824*32) * pa[0][0] * g)
L = kval('Lt')
eq('Lt', pa[1][0] * L - (pa[1][0] + 2 * S) * pa[2][0] - 2 * S * pa[1][0])
gs = kval('gS')
eq('gS', pa[0][0] * gs - 4 * S ** 2)
H = pin('H', L ** 2 - pa[2][0] ** 2 + 4 * S ** 2 - 4 * gs * L)
A1, B1, A2, B2, A3, B3 = [q for pair in pa for q in pair[2:4]]

def sq(n, x):
    return pin(n, x ** 2)

def hyper(n, A, B):
    plus = kval(n + 'P')
    minus = kval(n + 'M')
    eq(n + 'sum', plus + minus - 2 * A ** 2)
    eq(n + 'diff', plus - minus - 2 * B ** 2 * C)
    return plus * minus
# Pair the first and third terms with opposite signs.
paired0 = hyper('hzero', num*C, es[0]*C)
paired1 = hyper('hone', es[1]*C, H*C)
e2 = pin('ee2', (es[2]*C) ** 2 + A3 * C)
W = []
W.append(pin('W0', 1 + paired0 * C + B1.bar() ** 2 * C ** 2 + f2 ** 2 * C ** 4))
W.append(pin('W1', 1 + paired1 * C + A2 ** 2 * C ** 2))
W.append(pin('W2', 1 + e2 ** 2 * C + (B3.bar() ** 2 - 2 * e2 * A3) * C ** 2))
W.append(pin('W3', 1 + A1 ** 2 * C + b0sq.bar() * C ** 2 + B2.bar() ** 2 * C ** 3))
W01 = pin('W01', W[0] * W[1])
W23 = pin('W23', W[2] * W[3])
eq('Wfinal', ext(150) * C ** 2 - W01 * W23)
# The stored scalar is C^2 R W, positive in both real embeddings.
wc = pin('ScW', PARAM ** 2 * (r + Z ** 2 + ez ** 2) + f2 * I)
den = pin('ScDen', wc.norm() + PARAM ** 2 * wc.tr())
ratio = scalar('ScRatio')
eq('ScRatio', ratio * den - den + PARAM ** 2 * wc.tr())
br = scalar('ScB')
eq('ScB', 9 * PARAM ** 2 * r * br - 7 * ratio ** 2)
e, p, u, v, q = [scalar('native' + t) for t in 'epuvq']
p2 = pin('nativep2', p * p)
q2 = pin('nativeq2', q * q)
eq('native1', e * e + br * p2 - 1)
eq('native2', u * v - e * (1 - br))
eq('native3', u * u - v * v - br * q2)
# These two coordinates are the unscaled physical ordinary slopes.
eq('aggregate', 2 * (old(2) - old(68)) + 32 + (pa[0][4] * pa[0][5]).a + pT.a + pZ.a)
