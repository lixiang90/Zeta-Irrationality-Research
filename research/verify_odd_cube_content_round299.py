"""Integer checks for the common-content bounds and the corner mechanisms."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, lcm

from sympy import Matrix, Rational, primerange

from verify_odd_cube_high_tail_local_round296 import bare_constant, rank_mod
from verify_odd_cube_linear_round298 import coefficients, moment


def check_rates():
    e = F(68, 25)
    assert sum(F(1, factorial(i)) for i in range(10)) + F(11, 10*factorial(10)) < e
    # For y^(a/4)(1-y)^((44-a-k)/4)|1-2y|^(k/4) the smaller
    # critical point is the maximum on [0,1/2], hence on [0,1] if 2a+k<=44.
    for a, k, ten_rate in [(16, 0, 425), (18, 0, 435), (16, 4, 471),
                           (20, 4, 491), (16, 6, 480), (17, 6, 500)]:
        assert 2*a+k <= 44
        lo, hi = F(0), F(1, 2)
        for _ in range(32):
            mid = (lo+hi)/2
            if 88*mid**2 - (44+k+2*a)*mid + a > 0:
                lo = mid
            else:
                hi = mid
        fourth = hi**a*(1-lo)**(44-a-k)*(1-2*lo)**k
        assert fourth**15 * e**ten_rate < 1
    assert 5**63 > e**100
    assert 5**399 > e**640
    for a, b, threshold, r in [(6, 4, 233, 3), (10, 8, 702, 5)]:
        t = F(1, r)
        base = F((a+b)**(a+b), a**a*b**b) / (r**2*(1+F(4,5)*t)**2*(1+t)**(b+2))
        assert base**100 > e**threshold
    assert 108**800 > e**(4200-466)
    assert 7*(12-6)+6*(78-12) == 438
    assert 5+3+18+F(6, 7) == F(188, 7)
    assert 438-F(188, 7) == F(2878, 7)
    assert moment((0,)*6, (1,)*6) == F(164954041, 5598720000000)
    print("Entropy, orthogonality costs, rational moment and common factor rates pass.")


def valuation(x, p):
    assert x
    count = 0
    while x % p == 0:
        x //= p
        count += 1
    return count


def check_actual_content():
    # s=3, D=2, q=67, z=23. beta=19 is the lower corner of the top box.
    # Calculate actual rational moments, then take gcd over every coefficient.
    indices = list(product(range(3), repeat=2))
    def entry(i, j):
        value = sum(bare_constant(tuple(sorted([2]+[2+u-v+b for u, v in zip(i, j)])))
                    for b in (0, 19))
        return Rational(value.numerator, value.denominator)
    C = Matrix([[entry(i, j) for j in indices] for i in indices])
    H = lcm(*(int(x.q) for x in C))
    q = 67
    assert valuation(H, q) == 2
    M = H*C
    assert [(i, j) for i in range(9) for j in range(9) if M[i, j] % q] == [(8, 0)]
    coeffs = [int(a)*H**(9-j) for j, a in enumerate((-M).charpoly().all_coeffs())]
    g = gcd(*coeffs)
    u = lcm(*(int(x.q) for x in (-C).charpoly().all_coeffs()))
    assert g*u == H**9 and valuation(g, q) >= 8
    print("All ten coefficients of the 9 by 9 polynomial, q=67, v(H),v(g),v(u):",
          *(valuation(x, q) for x in (H, g, u)))


def check_probes(D):
    B = 11*D
    a = 2*(B-1)//5
    b = B-1-2*a
    f = [0]*(B+D+1)
    for i, j in product(range(a+1), range(b+1)):
        f[a+i+j] += (-1)**i*comb(a, i)*(-2)**j*comb(b, j)
    for q in primerange(6*D+7, 11*D):
        mat = [[f[q+j-i] for i in range(D+2)] for j in range(D+1)]
        assert rank_mod(mat, q) == D+1
        assert any(rank_mod([[r[i]+z*r[i+1] for i in range(D+1)]
                            for r in mat], q) == D+1 for z in range(D+2))
    slopes = coefficients(6)
    count = 0
    for q in primerange(12*D+7, 69*D):
        def V(e):
            return sum(c/l * sum(F(1, j**6) for j in range(1, (l*e+(l if c < 0 else 0))//q+1))
                       for l, c in enumerate(slopes, 1))
        weights = [V(e) for e in range(13*D+1)]
        jumps = [e for e in range(D, 13*D) if weights[e+1] != weights[e]]
        l = 2 if q < 24*D else 4 if q < 36*D else 6
        e0 = (q+l-1)//l-2
        assert e0 in jumps and len(jumps) < 40
        delta = next(v for v in (0, -1) if f[e0-D+v] % q)
        # Interpolate on jump nodes and compute the unsimplified Euler difference.
        def value(r):
            if not 0 <= r < B or not f[r]:
                return 0
            num = f[r]**6
            for t in jumps:
                if t != e0:
                    num = num*(r-t+D-delta)*pow(e0-t, -1, q) % q
            return num % q
        def mod(x):
            return x.numerator*pow(x.denominator, -1, q) % q
        got = sum(mod(weights[e])*(value(e-D+delta)-value(e-D+delta-1))
                  for e in range(D+1, 13*D+1)) % q
        want = mod(weights[e0]-weights[e0+1])*f[e0-D+delta]**6 % q
        assert got == want != 0
        count += 1
    print("D =", D, "inner rectangular rank and", count, "Euler jump checks pass.")


if __name__ == "__main__":
    check_rates()
    check_actual_content()
    for degree in (12, 20):
        check_probes(degree)
