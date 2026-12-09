"""Weighted total-degree replay for the signed quadratic anchor. Standard Python."""
from fractions import Fraction


def difference(first, second):
    # The fixed reference step has weight zero. Each varying slope of
    # weight s has reciprocal abscissa of weight 2s in its point algebra.
    s, t = first, second
    f, g = 2*s, 2*t
    k = max(s, t)
    reciprocal = max(f+g, f+2*t, g+2*s), 2*k
    slope = max(s+t+k, g+s, f+t), 2*k
    return reciprocal, slope


def check():
    (hn, hd), (hs, ht) = difference(1, 0)
    (un, ud), (us, ut) = difference(1, 2)
    raw = [(8, 2), (4+hn+un, 2+hd+ud), (2, 0),
           (max(1+us+ht, hs+ut), ht+ut)]
    assert raw == [(8, 2), (12, 8), (2, 0), (8, 6)]
    exponents = [1, 1, 2, 2]
    P, Q = max(2*6, 8), 8+6
    factors = [max(Q+m*d, P+m*n) for (n,d),m in zip(raw,exponents)]
    N = sum(factors)
    L = sum(Q+m*d for (_,d),m in zip(raw,exponents))
    norm, trace = 2*max(N,L), N+L
    J = norm+max(P+12,Q)
    K = max(Q+J, 2*P+12+trace)
    terminal_pair = max(2*Q, 2*P+4)
    radicand = max(2*K,P+Q+2*J) + 2*terminal_pair
    envelope = 2*((radicand+3)//4)
    separator = envelope + 6*(1+1+2)
    guard = 4+8+P+Q
    degree = 1+128*max(separator,1+guard)
    assert (factors,N,L,J,K,radicand,envelope,separator,degree) == (
        [20,24,16,28],88,78,200,214,484,242,266,34049)
    margin = Fraction(93,500)-Fraction(24,485)
    assert margin > 0
    # The two coordinate changes and pole identity hold off the scalar guard.
    for X,T,z,v,P,Q in [(1,-5,9,0,3,7), (-3,2,-5,3,-4,9),
                         (Fraction(3,5),Fraction(-4,7),2,-1,7,-2)]:
        a = 38+X**2+T
        x,y = a-z,a+z
        assert Fraction(x+y,2)-38-X**2 == T and Fraction(y-x,2)==z
        scale=Fraction(7*P,Q)
        assert Q**2*(scale*v)**4-49*P**2 == scale**2*(49*P**2*v**4-Q**2)
    print(f"raw={raw}, factors={factors}, N={N}, L={L}, J'={J}, K={K}, "
          f"radicand={radicand}, separator={separator}, degree={degree}, margin={margin}")


if __name__ == "__main__":
    check()
