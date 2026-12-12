"""Exact finite checks for round 300. Run from the repository root."""

from itertools import product
from math import comb, factorial, gcd, lcm, prod
from random import Random

from sympy import Matrix, Rational, ceiling, chebyshevt, diag, eye, floor, symbols, zeros

from verify_odd_cube_high_tail_local_round296 import bare_constant


def indices(D):
    return sorted(product(range(D+1), repeat=2), key=lambda i: (sum(i), i))


def add(i, j):
    return tuple(a+b for a, b in zip(i, j))


def content(C, H, u, witness=None):
    """Expand via charpoly of -HJC, checking all coefficients of H^N det(C+XJ)."""
    N = C.rows
    assert lcm(*(int(x.q) for x in C)) == H
    coeff = (-H*C[::-1, :]).charpoly().all_coeffs()
    values = [int(x)*H**(N-j) for j, x in enumerate(coeff)]
    assert all(x.is_Integer for x in coeff)
    g = gcd(*values)
    assert u*g == H**N
    if witness:
        index, odd = witness
        assert H**N // gcd(H**N, values[index]) % odd == 0
    return len(values)


def hankel(D, h, layers, r, rank_one=False):
    I, K = indices(D), indices(2*D)
    N, m, L = len(I), 2**(h+1), 4**(2*D)
    U = Matrix([[prod(comb(2*a, a-b) if a >= b else 0 for a, b in zip(k, j))
                 for j in K] for k in K])
    original = Matrix([4**sum(k)*Rational(bare_constant(tuple(sorted((*k, D))))) for k in K])
    target = Matrix([int(k == (2*D, 2*D)) + 2**h*int(k == (D, D) or (h and k == (0, 0)))
                     for k in K])
    for q, ell in layers.items():
        if rank_one:
            for idx, k in enumerate(K):
                if sum(k) < ell:
                    denominator = q**(ell-sum(k))
                    target[idx] += Rational(1, denominator) - pow(denominator, -1, m)
            continue
        assert r % ell == 0
        for j in range(ell):
            x = (2*j+1)*(r//ell)-1
            denominator = q**(ell-j)
            num = factorial(j)
            correction = Rational(num, denominator) - (num*pow(denominator, -1, m)) % m
            for k in [(x, 0), (2*D-x, 2*D)]:
                target[K.index(k)] += correction
    inverse = U.inv()
    z0, base = inverse*original, inverse*target
    z = base + m*((z0-base)/m).applyfunc(ceiling)
    assert all(0 <= a < m for a in z-z0)
    z[0] += 2*m*len(K)
    A = dict(zip(K, U*z))
    if rank_one:
        t = next(t for t in range(len(layers)+1)
                 if gcd(int(A[2*D, 2*D])+m*t, prod(layers)) == 1)
        z[-1] += m*t
        A = dict(zip(K, U*z))
        for k, val in A.items():
            for q, ell in layers.items():
                assert (val-Rational(q)**(sum(k)-ell)).q % q != 0
    C = Matrix([[A[add(i, j)]/4**(sum(i)+sum(j)) for j in I] for i in I])
    H = L**2*prod(q**ell for q, ell in layers.items())
    odd = prod(q**(ell if rank_one else r*(ell+1)) for q, ell in layers.items())
    u = L**N*odd//2**(h*(N-1))
    count = content(C, H, u, (2 if rank_one else 2*r, odd))
    print(f"Hankel D={D} h={h} layers={layers} rank_one={rank_one} coefficients={count} OK")


def local_edges():
    # Actual widths, two mirrored 42-row sectors. Compute the leading matrix
    # from sums of indices, without building the much larger full tensor.
    for q, ell, w in [(509, 7, 6), (1013, 6, 7)]:
        r = ell*w
        data = {(2*j+1)*w-1: (ell-j, factorial(j)) for j in range(ell)}
        weight = [max(0, ell-x//w) for x in range(85)]
        B = zeros(r)
        for i, a in enumerate(weight):
            for j, c in enumerate(weight):
                depth, unit = data.get(i+j, (0, 0))
                assert 2*depth <= a+c
                if i < r and j < r and 2*depth == a+c:
                    B[i, j] = unit
        F = Matrix(ell, ell, lambda i, j: 0 if (i+j) % 2 else factorial((i+j)//2))
        leading = int(B.det(method="domain-ge"))**2 % q
        assert leading == pow(int(F.det()), 2*w, q) != 0
        assert 2*sum(weight) == r*(ell+1)
        print(f"q={q} layers={ell} residual={2*sum(weight)} leading_square_mod_q={leading}")


def profile():
    # Small algebraic test. Prime assignments are explicit, not an asymptotic sample.
    D = 4
    I = indices(D)
    N = len(I)
    powers = [1]*N
    powers[-5:] = [3**3, 5**3, 7**3, 3**3, (3*5)**3]
    x = symbols("x")
    P = [1] + [chebyshevt(j, 2*x-1).expand()/2**(2*j-1) for j in range(1, D+1)]
    P[0] = x**0
    polys = Matrix([[prod(P[a].coeff(x, b) for a, b in zip(i, j)) for j in I] for i in I])
    U = diag(*powers)*polys
    for i in range(N):
        assert powers[i] <= 4**sum(I[i])
        for j in reversed(range(i)):
            step = powers[j]*floor(U[i, j]/powers[j]+Rational(1, 2))-U[i, j]
            U[i, :] += step*polys[j, :]
    T = U*diag(*powers).inv()
    assert all(a.is_Integer for a in T) and T.det() == 1
    C = Matrix([[Rational(bare_constant(tuple(sorted((*add(i, j), D))))) for j in I] for i in I])
    E = zeros(N)
    for q in (3, 5):
        j = next(i for i, v in enumerate(powers) if v % q == 0)
        E[j, j] += Rational(1, q)
    W = D**5
    base = U*C*U.T
    rng = Random(300)
    V = U.inv()
    for attempt in range(100):
        Y = Matrix(N, N, lambda i, j: rng.randrange(W))
        Y = Matrix(N, N, lambda i, j: Y[min(i, j), max(i, j)])
        A = (base-E).applyfunc(floor)+3*N*W*eye(N)+Y+E
        if gcd(int(15*A.det(method="domain-ge")), 105) != 1:
            continue
        new = V*A*V.T
        if new[N-3, N-3].q % 7**6:
            continue
        delta = A-base-3*N*W*eye(N)
        assert all(sum(abs(t) for t in delta[i, :]) <= N*W for i in range(N))
        count = content(new, 15*105**6, 15*prod(powers)**2, (N, 15*prod(powers)**2))
        print(f"profile trials={attempt+1} coefficients={count} OK")
        return
    raise AssertionError("no admissible sample")


if __name__ == "__main__":
    for h in (0, 1, 4, 8):
        hankel(2, h, {}, 0)
    for h in (0, 3, 16):
        hankel(4, h, {29: 2, 31: 2, 53: 1}, 2)
        hankel(4, h, {29: 7, 31: 7, 53: 6, 277: 6, 311: 6}, None, rank_one=True)
    local_edges()
    profile()
