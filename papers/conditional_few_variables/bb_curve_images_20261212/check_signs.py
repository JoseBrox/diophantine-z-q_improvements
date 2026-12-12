"""Exact algebra and sign enumeration for the aligned BB projective surface."""

from itertools import combinations

from sympy import Matrix, cancel, symbols


def signs():
    indices = set('hxywkl')
    order = 'hxywkl'
    rows = Matrix([[1, 1, -1], [1, 0, -1], [0, 1, -1],
                   [0, 1, 0], [1, 0, 0], [0, 0, 1]])
    tau = set('hxy')

    def name(signs):
        if len(signs) > 3 or (len(signs) == 3 and 'h' in signs):
            signs = indices - signs
        return ''.join(char for char in order if char in signs)

    def det(I):
        return rows[[order.index(c) for c in I], :].det()

    surviving = set()
    for chosen in combinations(order, 3):
        I = set(chosen)
        dets = [abs(det(I)), abs(det(indices-I))]
        assert all(d in (0, 1, 2) for d in dets)
        if all(dets):
            surviving.add(name(tau ^ I))
    assert surviving == {'', 'hw', 'hk', 'hl', 'xl', 'yl'}
    for first, second in combinations(sorted(surviving-{''}), 2):
        assert name(set(first) ^ set(second)) not in surviving
    return sorted(surviving)


def identities():
    p, q, R, T = symbols('p q R T')
    D = T**2-R
    x = (p*q-R)/(p+q)
    y = (p*q+R)/(p+q)
    h2 = (p**2+R)*(q**2+R)/(p+q)**2
    k = (p-q)/(p+q)
    l2 = (p**2-R)*(q**2-R)/D/(p+q)**2
    assert cancel(h2-x**2-R) == 0
    assert cancel(h2-y**2-R*k**2) == 0
    assert cancel(y**2-R-D*l2) == 0
    assert cancel(x**2-R*k**2-D*l2) == 0
    # All rows in homogeneous form before dehomogenizing one coordinate.
    x, y, h, k, w, l = symbols('x y h k w l')
    x2, y2, h2 = R*k**2+D*l**2, R*w**2+D*l**2, R*(k**2+w**2)+D*l**2
    tests = [
        R*(y2-D*l**2)*(x2+y2-D*l**2)-R**2*h2*w**2,
        R*(x2-D*l**2)*(x2+y2-D*l**2)-R**2*h2*k**2,
        D*(x2+R*w**2)*(y2-R*w**2)-D**2*h2*l**2,
        D*(h2-R*w**2)*(y2-R*w**2)-D**2*x2*l**2,
        D*(h2-R*k**2)*(x2-R*k**2)-D**2*y2*l**2,
        (x2+R*w**2)*(y2-R*w**2)-x2*y2+R**2*k**2*w**2,
        x2-y2-R*(k**2-w**2)
    ]
    assert all(cancel(test) == 0 for test in tests)


if __name__ == '__main__':
    identities()
    print('PASS. Surviving classes', signs())
