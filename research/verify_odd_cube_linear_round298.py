"""Exact local and real-place certificates for the linear Gram weights."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial, prod

from verify_odd_cube_projection_round292 import harmonic
from verify_odd_cube_two_direction_round294 import principal_parts
from verify_odd_cube_two_direction_round294 import symbol


def coefficients(m):
    if m == 6:
        return [Q((-1)**(l-1)*comb(5, l-1)*l**5, 120) for l in range(1, 7)]
    assert m == 7
    return [Q((-1)**(7-l)*comb(6, l-1)*l**6, 720) for l in range(1, 8)]


def check_signs():
    assert [sum(c*Q(l)**(r-7) for l, c in enumerate(coefficients(6), 1))
            for r in range(1, 8)] == [Q(1, 720), 0, 0, 0, 0, 0, -1]
    ends = sorted({Q(j, l) for l in range(1, 7) for j in range(l+1)})
    counts = []
    for a, b in zip(ends, ends[1:]):
        x = (a+b)/2
        coeffs = defaultdict(int)
        for l in range(1, 7):
            v = 60//l
            for j in range(l):
                coeffs[v*(int(l*x)+1+j)-1] += (-1)**(l-1)*comb(5, l-1)*v*v
        h = max(coeffs)
        transformed = [sum(c*comb(h-i, j-i) for i, c in coeffs.items() if i <= j)
                       for j in range(h+1)]
        signs = [v > 0 for v in transformed if v]
        counts.append(sum(a != b for a, b in zip(signs, signs[1:])))
    assert counts == [5, 2, 1, 0, 2, 1, 0, 0, 1, 0, 1, 0]
    print("Six stretches, Descartes counts:", counts)


@cache
def pole(cuts, v, r):
    return -sum(c*harmonic(m+l*v, r)/l**(7-r)
                for l, (c, m) in enumerate(zip(coefficients(len(cuts)), cuts), 1))


@cache
def moment(cuts, shifts):
    return sum(a*pole(cuts, v, r)
               for (v, r), a in principal_parts((0,)+shifts).items())


def response(cuts, b, t):
    """h_m of product y_i (1-y_i)^(b+epsilon_i), sum epsilon_i=t."""
    exps = [b+1]*t + [b]*(6-t)
    expansion = defaultdict(int)
    for ns in product(*(range(k+1) for k in exps)):
        expansion[tuple(sorted(n+1 for n in ns))] += (
            (-1)**sum(ns)*prod(comb(k, n) for k, n in zip(exps, ns)))
    value = sum(c*moment(cuts, shifts) for shifts, c in expansion.items())
    assert value
    return value.numerator * pow(value.denominator, -1, 1009) % 1009


def check_blocks():
    # Work in x=D/p. Include all seven choices of t even for absent eigenspaces.
    ends = sorted({Q(j, l) for l in range(1, 7) for j in range(l+1)
                   if Q(1, 6) <= Q(j, l) <= Q(1, 2)}
                  | {Q(j, 10) for j in range(2, 6)})
    results = []
    for a, b in zip(ends, ends[1:]):
        x = (a+b)/2
        cuts = tuple(int(l*x) for l in range(1, 7))
        base = int(10*x)-1
        row = [response(cuts, base, t) for t in range(7)]
        print(a, b, base, row)
        results.extend(row)
    assert all(results)
    print("Six stretches, nonzero rational responses:", len(results))
    ends = [Q(2), Q(7, 3), Q(5, 2), Q(3), Q(7, 2), Q(4), Q(5), Q(6), Q(13, 2), Q(7)]
    original = []
    for a, b in zip(ends, ends[1:]):
        x = 2/(a+b)
        cuts = tuple(int(l*x) for l in range(1, 8))
        if a < Q(13, 2):
            original.append(response(cuts, 2 if a < 4 else 1, 0))
        else:
            original.extend(response(cuts, 0, t) for t in range(7))
    assert original == [133, 295, 768, 687, 986, 940, 944, 776,
                        50, 108, 881, 487, 574, 624, 776]
    print("Seven stretches, original responses:", original)


def check_real():
    e = Q(68, 25)
    assert sum(Q(1, factorial(j)) for j in range(10)) + Q(11, 10*factorial(10)) < e
    assert 4**6 > e**7
    for a, b, den in ((1, 4, 2), (3, 4, 4), (11, 11, 13)):
        assert Q((a+b)**(a+b), a**a*b**b)**6 > e**(7*den)
    for z in (2, 6):
        for a in (z-1, z+1):
            assert Q(11**11, a**a*(11-a)**(11-a))**6 > e**(7*z)
    assert 7*(12-6)+6*(78-12)-18-Q(6, 7) == Q(2934, 7)
    print("Entropy endpoints and budget 2934/7 pass.")


def check_auxiliary():
    # s=3, D=120, p=101. In one residue class the largest displacement
    # is 120 and both 19 and -82 occur, giving a full 9 by 9 block.
    p, D, R, T = 101, 120, 29, 9
    x = Q(D, p)
    cuts = tuple(int(l*x) for l in (1, 2, 3))
    assert cuts == (1, 2, 3) and 3*(x+2+6) < R < 6*(x+2+6)
    assert 3*(x+T-1) < R <= 3*(x+T)
    labels = sorted(product(range(3), repeat=2), key=sum)
    block = []
    for i, row in enumerate(labels):
        line = []
        for j, col in enumerate(labels):
            value = sum((-1)**(a+b)*comb(3, a)*comb(3, b) *
                        symbol(3, cuts, (0, T-3+row[0]-col[0]+a,
                                         T-3+row[1]-col[1]+b))
                        for a, b in product(range(4), repeat=2))
            scaled = value*R**2
            residue = scaled.numerator*pow(scaled.denominator, -1, R) % R
            if i <= j:
                assert residue == (9*pow(2*3*T, -1, R) % R if i == j else 0)
            line.append(value.numerator*pow(value.denominator, -1, p) % p)
        block.append(line)
    det = 1
    for i in range(len(block)):
        pivot = next(j for j in range(i, len(block)) if block[j][i] % p)
        if pivot != i:
            block[i], block[pivot] = block[pivot], block[i]
            det = -det
        det = det*block[i][i] % p
        for j in range(i+1, len(block)):
            r = block[j][i]*pow(block[i][i], -1, p)
            block[j] = [(a-r*b) % p for a, b in zip(block[j], block[i])]
    assert det == 30
    print("Auxiliary prime 29, full 9 by 9 response determinant mod 101:", det)


if __name__ == "__main__":
    check_signs()
    check_real()
    check_blocks()
    check_auxiliary()
