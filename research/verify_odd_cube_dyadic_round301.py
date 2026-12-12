"""Round 301. SymPy does exact arithmetic. A linear program suggests atom indices only."""

from functools import cache
from math import cos, gcd, lcm, pi
from random import Random

import numpy as np
from scipy.optimize import linprog
from sympy import Matrix, Poly, Rational, ceiling, diag, eye, floor, symbols, zeros

from verify_odd_cube_high_tail_local_round296 import bare_constant


x = symbols("x")


@cache
def cheb(j):
    if j == 0:
        return Poly(1, x)
    if j == 1:
        return Poly(x-2, x)
    if j == 2:
        return Poly((x-2)**2-2, x)
    return Poly(x-2, x)*cheb(j-1) - cheb(j-2)


def original(D, modes):
    """s=3 with the simultaneous +1 shift, using u=4y in each free axis."""
    p = [(cheb(D//4)*cheb(i), cheb(D-i)) for i in modes]
    q = [(cheb(D-D//4-i), cheb(i)) for i in modes]
    functions = p+q
    R, K = zeros(len(functions)), zeros(len(functions))
    for i, (a, b) in enumerate(functions):
        for j, (c, d) in enumerate(functions[:i+1]):
            for (l,), v in (a*c).terms():
                for (r,), u in (b*d).terms():
                    coeff = v*u*4**(l+r)
                    shifts = tuple(sorted([l+1, r+1, D+1]))
                    R[i, j] += coeff*Rational(bare_constant(shifts))
                    if l == r == D:
                        K[i, j] += coeff
            R[j, i], K[j, i] = R[i, j], K[i, j]
    return R, K, functions


def lift(T, Y, k, lam):
    m, L = T.rows, 2**lam
    C = 2**(k-1)*T
    A = Matrix.vstack(eye(m).row_join(C), C.row_join(C*C+2**(2*k)*Y))
    J = Matrix.vstack(zeros(m).row_join(eye(m)), eye(m).row_join(zeros(m)))
    assert Y % 2 == eye(m) and T == T.T and Y == Y.T
    assert A % 2 == diag(eye(m), zeros(m))
    assert ((J*A)**2) % 2**k == zeros(2*m)
    assert lcm(*(int(entry.q) for entry in A/L)) == L
    coeff = [int(c) for c in (-J*A).charpoly().all_coeffs()]
    assert all(c % 2**(k*i) == 0 for i, c in enumerate(coeff))
    assert coeff[-1] % 2**(2*k*m+1) == 2**(2*k*m)
    scaled = [c*L**(2*m-i) for i, c in enumerate(coeff)]
    assert gcd(*scaled) == 2**(2*k*m)
    # Polynomial identity of degree 2m, using 2m+1 distinct exact evaluations.
    for z in range(-m, m+1):
        lhs = sum((c//2**(k*i))*z**(2*m-i) for i, c in enumerate(coeff))
        assert lhs == (-1)**m*(Y-z*T-z**2*eye(m)).det(method="domain-ge")
    return A, J


def atoms(W, functions, D, k):
    """Find a small rational certificate W = sum weights * v v^T."""
    n = W.rows
    index = [(i, j) for i in range(n) for j in range(i+1)]
    rng = Random(301)
    cols, points = [], []
    floats = [([float(c) for c in f.all_coeffs()], [float(c) for c in g.all_coeffs()])
              for f, g in functions]

    def value(p, z):
        r = 0.
        for c in p:
            r = z*r+c
        return r

    for _ in range(2500):
        angle = (2*rng.randrange(D//4)+1)*2*pi/D + rng.uniform(-1, 1)/(D*2**k)
        u = round((2+2*cos(angle))*2**25)
        t = rng.randrange(1, 2**18)
        pts = (Rational(u, 2**25), Rational(t, 2**16))
        points.append(pts)
        a, b = map(float, pts)
        v = [value(f, a)*value(g, b)*(2**k if i < n//2 else 1)
             for i, (f, g) in enumerate(floats)]
        cols.append([v[i]*v[j] for i, j in index])
    rhs = Matrix([W[i, j] for i, j in index])
    lp = linprog(np.ones(len(cols)), A_eq=np.array(cols).T,
                 b_eq=np.array(list(map(float, rhs))), method="highs")
    assert lp.success
    chosen = np.flatnonzero(lp.x > 1e-10)
    assert len(chosen) == len(index)
    contributions = []
    for h in chosen:
        a, b = points[h]
        assert 0 < a < 4 and 0 < b < 4
        v = Matrix([f.eval(a)*g.eval(b)*(2**k if i < n//2 else 1)
                    for i, (f, g) in enumerate(functions)])
        contributions.append(v*v.T)
    basis = Matrix([[R[i, j] for R in contributions] for i, j in index])
    weights = basis.inv()*rhs
    assert all(w > 0 for w in weights)
    assert sum((w*R for w, R in zip(weights, contributions)), zeros(n)) == W
    return len(chosen)


def projection(D, modes, k):
    R, K, functions = original(D, modes)
    m = len(modes)
    w0 = -R[0, m]/2**k
    t = floor(-2*w0+Rational(1, 2))
    y = 2*ceiling((w0*t+w0**2)/2)+1
    assert 1 <= y-w0*t-w0**2 < 3
    A, J = lift(t*eye(m), y*eye(m), k, 4*D)
    assert K == 2**(4*D)*J
    E = diag(eye(m), eye(m)/2**k)
    W = E*(A-R)*E
    assert all(W[:i, :i].det() > 0 for i in range(1, 2*m+1))
    count = atoms(W, functions, D, k)
    print(f"s=3 D={D} m={m} k={k} t={2*k*m} exact positive atoms={count}")


def rational_calibration(B, c, V):
    """A model rational argument, not an evaluation of zeta."""
    k, lam = 10, 32
    W = V.T*V
    m = W.rows
    assert W.det() == 1 and W % 2 == eye(m)
    assert (W+c*c*eye(m)) % B == zeros(m)
    T = (-pow(c, -1, B)*(W+c*c*eye(m))/B) % B
    Y = (W+c*B*T+c*c*eye(m))/B**2
    A, J = lift(T, Y, k, lam)
    w = Rational(c, B)
    assert B**(2*m)*(A+2**k*w*J).det() == 2**(2*k*m)
    print(f"odd denominator={B} m={m} t={2*k*m} cleared integer=1")


def check_buffer(p):
    """One-axis congruence in section 6 and a full tensor determinant at p=5."""
    D = (p*p-5)//2
    n = D+1
    U = [(cheb(i+1)-cheb(i+1).eval(0)).exquo(Poly(x, x)) for i in range(n)]
    K = Matrix(n, n, lambda i, j: (U[i]*U[j]).nth(D))
    R = Matrix([[int(i+j == D)-int(i+j == D+1) for i in range(n)] for j in range(n)])
    assert (K-R) % p == zeros(n)
    # p=5 is only a modular check, without the small-beta assumption.
    if p == 5:
        from sympy import kronecker_product
        v = Matrix([(-1)**(i+1) for i in range(n)])
        T = eye(n)+2*v*v.T
        B = kronecker_product(T, T)+2*(kronecker_product(R, R)-kronecker_product(K, K))/p
        assert B % 2 == eye(n*n)
        h = 4
        A = (2**h*B).as_mutable()
        A[-1, -1] += 1
        det = int(A.det(method="domain-ge"))
        assert (det & -det) == 2**(h*(n*n-1))
    print(f"buffer p={p} D={D} congruence OK")


if __name__ == "__main__":
    projection(12, [1], 6)
    projection(16, [1, 2], 8)
    rational_calibration(1, 2, eye(2))
    rational_calibration(3, 2, Matrix([[1, 4], [-2, -7]]))
    rational_calibration(5, 2, eye(2))
    check_buffer(5)
    check_buffer(11)
    rng = Random(301)
    for m in range(1, 9):
        S = Matrix(m, m, lambda i, j: rng.randint(-30, 30))
        V = Matrix(m, m, lambda i, j: rng.randint(-30, 30))
        for k in (2, 7, 32):
            lift(S+S.T, eye(m)+2*(V+V.T), k, 64)
    print("24 additional pencils: all coefficients OK")
