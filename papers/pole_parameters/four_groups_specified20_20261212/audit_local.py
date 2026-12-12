"""Finite samples of exact local formulas in the variable multiplier argument."""
from collections import Counter
from itertools import product
from math import gcd


def norm(a,b): return a*a+b*b


def val2(a):
    assert a
    return (a&-a).bit_length()-1


for a in [1,5,9,13]:
    for add_a,add_b in product(range(8),repeat=2):
        x,y=a+add_a*16,4+add_b*16
        assert norm(x,y)%32==norm(a,4)%32
        assert val2(norm(x+1,y))==2
        assert val2(norm(x-1,y)) in {4,5}
    assert (a,4) not in {(x%16,y%16) for x,y in [(a,-4),(-a,4),(4,a),(-4,-a)]}
assert {norm(a,4)%32 for a in [1,5,9,13]}=={1,9,17,25}

for p in range(3,256,2):
    if any(p%d==0 for d in range(2,p)): continue
    chi=(-1)**((p-1)//2)
    norms=Counter(norm(a,b)%p for a,b in product(range(p),repeat=2))
    assert norms[0]==p+(p-1)*chi
    assert all(norms[t]==p-chi for t in range(1,p))
    lifts=Counter(norm(a,b)%p for a,b in product(range(p),repeat=2)
                  if (norm(a-1,b)*norm(a+1,b))%p)
    assert all(norms[t]-lifts[t] <= 4 for t in range(1,p))
    assert {t for t in range(1,p) if lifts[t]}==({1,4} if p==5 else set(range(1,p)))

# Unequal norm multipliers. Each indexing triple denotes [multiplier, shift].
data=[(2,1),(3,-2),(5,5),(11,6),(13,-1)]
for p in [17,19,23,29,31]:
    k=len(data)
    chi=(-1)**((p-1)//2)
    norms=Counter(norm(a,b)%p for a,b in product(range(p),repeat=2))
    shifted=Counter(norm(a,b)%p for a,b in product(range(p),repeat=2) if norm(a+1,b)%p==0)
    nu0=norms[0]
    for i,j in product(range(k),repeat=2):
        if i==j: continue
        cone=union=self_union=collision=0
        for w,N in product(range(p),repeat=2):
            T=[((N-c*w*w)*pow(m,-1,p))%p for m,c in data]
            count=norms[T[i]]*norms[T[j]]
            cone += count
            collision += shifted[T[i]]*shifted[T[j]]
            if 0 in T:
                union += count
                self_union += norms[T[i]]
        assert cone == p**4
        assert union == (p-1)*(p-chi)*(2*nu0+(k-2)*(p-chi))+nu0**2
        assert self_union == (k-1)*p**2+(p-k+1)*nu0
        assert collision<= (4*p**2 if chi==1 else 2)
print("Gaussian lifts through 251, all dyadic lifts modulo 128, and 100 unequal coefficient cone samples checked.")
