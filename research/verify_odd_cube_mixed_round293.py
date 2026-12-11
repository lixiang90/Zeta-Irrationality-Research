"""Exact replay of the mixed-factor calculations in round 293.

The finite matrix checks start from the rational parts of the original cube
moments. The all-degree assertions use the proofs in the accompanying notes.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial, isqrt, prod

from verify_odd_cube_projection_round292 import harmonic


@cache
def scales(s):
    return tuple(
        (ell, Q((-1)**(s-ell) * comb(s-1, ell-1) * ell**(s-1), factorial(s-1)))
        for ell in range(1, s+1)
    )


def moment_constant(s, shift, cutoffs):
    value = Q(0)
    for (ell, c), q in zip(scales(s), cutoffs, strict=True):
        v = ell * shift
        if v:
            value += c * (harmonic(v, 2) / v**(s-2)
                          + (s-2) * harmonic(v, 1) / v**(s-1))
        value -= c * sum(Q(1, k**(s-2) * (k+v)**2) for k in range(1, q+1))
    return value


def parameters(s):
    m = max(2, s-2)
    q = [int(ell > m) for ell, _ in scales(s)]
    return m, moment_constant(s, 0, q), moment_constant(s, 1, q)


def check_constants():
    for s in (3, 5, 7, 9, 11):
        sigma = (s*harmonic(s, 1) - s*s + 2*s-3) / (s*(s-1)*(s-2)*factorial(s-1))
        assert sigma == moment_constant(s, 1, [0]*s)
        _, h0, h1 = parameters(s)
        assert h0 and h1
    _, h0, h1 = parameters(7)
    assert (h0, h1, h0/h1) == (Q(162287, 720), Q(911310493, 169344000),
                               Q(38169902400, 911310493))
    q = [0, 0, 1, 1, 1, 2, 2]
    t = moment_constant(7, 0, q) / moment_constant(7, 1, q)
    assert t == Q(2093945175, 620605562)
    assert [sum(c for ell, c in scales(7) if ell >= j) for j in (5, 6, 7)] == [
        Q(9011, 90), Q(-162287, 720), Q(117649, 720)]

    # Independent replay of the two fixed-parameter variants.
    s = 7
    q = [0]*6 + [1]
    top_t = moment_constant(s, 0, q) / moment_constant(s, 1, q)
    assert top_t == Q(3953006400, 61768901)
    ends = [Q(1, 7), Q(1, 6), Q(1, 5), Q(1, 4), Q(2, 7),
            Q(1, 3), Q(2, 5), Q(3, 7), Q(1, 2)]
    signs = []
    for left, right in zip(ends, ends[1:]):
        x = (left+right)/2
        q = [int(ell*x) for ell, _ in scales(s)]
        a = int(6*x)
        values = [sum(comb(j, k) * (-top_t)**k * moment_constant(s, k, q)
                      for k in range(j+1)) for j in (a, a+1)]
        signs.append(tuple((v > 0) - (v < 0) for v in values))
    assert signs == [(-1, 0), (-1, 1), (1, -1), (-1, 1), (-1, 1),
                     (1, -1), (-1, 1), (-1, 1)]
    expected_taus = [Q(-3), Q(-2187105, 437701), Q(-27238662493, 3891255755)]
    for s, reference in zip((3, 5, 7), expected_taus):
        sigma = moment_constant(s, 1, [0]*s)
        v = (Q(s-2, s*s) - (harmonic(s, 1)-1)/(s*(s-1))) / factorial(s-1)
        c = scales(s)[-1][1]
        b = 1-Q(1, (s+1)**2)
        assert -(sigma+b*c)/(v+b*c/s) == reference


def primes_between(left, right):
    return [p for p in range(left+1, right)
            if p >= 2 and all(p % k for k in range(2, isqrt(p)+1))]


def reduce_fraction(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def lifted_factor(s, degree, split):
    m, h0, h1 = parameters(s)
    t = h0/h1
    L = m*degree//2
    primes = primes_between(m*(degree+1), (m+1)*degree)
    active = [p for p in primes if not split or 2*p < (2*m+1)*degree]
    base = prod(primes)
    active_mod = prod(active)
    other_mod = base//active_mod
    # CRT projector: 1 at active primes, 0 at the rest.
    projector = other_mod * pow(other_mod, -1, active_mod) if active_mod > 1 else 0
    t_mod = reduce_fraction(t, active_mod) if active_mod > 1 else 0
    coefficients = [1] + [base + projector*comb(L, k)*pow(-t_mod, k, base) % base
                          for k in range(1, L+1)]
    assert all(base <= a < 2*base for a in coefficients[1:])
    square = [0] * (2*L+1)
    for i, left in enumerate(coefficients):
        for j, right in enumerate(coefficients):
            square[i+j] += left*right
    return primes, active, square


def rank_mod(matrix, p):
    a = [[entry % p for entry in row] for row in matrix]
    n = len(a)
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, n) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][col], -1, p)
        for i in range(rank+1, n):
            multiple = a[i][col]*inverse % p
            a[i] = [(v-multiple*w) % p for v, w in zip(a[i], a[rank])]
        rank += 1
    return rank


def original_moments(s, max_shift):
    """Oracle: partial fractions at the actual poles, with exact harmonic sums."""
    sums = {}
    for r in range(1, s+1):
        row = [Q(0)]
        for k in range(1, s*(max_shift+1)+1):
            row.append(row[-1] + Q(1, k**r))
        sums[r] = row

    @cache
    def pole_weight(v, r):
        return -sum(c * Q(1, ell**(s-r)) * sums[r][ell*v+(ell if c < 0 else 0)]
                    for ell, c in scales(s))

    @cache
    def rational_part(exponents):
        poles = Counter(exponents)
        result = Q(0)
        for v, order in poles.items():
            series = [Q(1)] + [Q(0)]*(order-1)
            for w, multiplicity in poles.items():
                if w == v:
                    continue
                factor = [Q((-1)**k * comb(multiplicity+k-1, k), (w-v)**(multiplicity+k))
                          for k in range(order)]
                series = [sum(series[j]*factor[k-j] for j in range(k+1))
                          for k in range(order)]
            result += sum(c*pole_weight(v, order-k) for k, c in enumerate(series))
        return result
    return rational_part


def check_factor(label, s, degree, square, primes, active, rational_part):
    n = degree+1
    K = len(square)-1
    for p in primes:
        assert p > max(2*degree, K)
        q = [(ell*degree+(ell if c < 0 else 0))//p for ell, c in scales(s)]
        center, off_center = (moment_constant(s, k, q) for k in (0, 1))

        def entry(delta):
            v = square[delta]*center if 0 <= delta <= K else Q(0)
            if 0 <= p+delta <= K:
                v += square[p+delta]*off_center
            return reduce_fraction(v, p)

        r = p-K
        missing = 0
        for length in range(1, n+1):
            matrix = [[entry(j-i) for j in range(length)] for i in range(length)]
            nullity = length-rank_mod(matrix, p)
            assert nullity == (max(0, length-r) if p in active else 0)
            missing += (1 if length == n else 2)*nullity
        assert missing == ((n-r)**2 if p in active else 0)
        print(f"{label}, p={p}, rank={n**(s-1)-n**(s-3)*missing}, "
              f"nullity={n**(s-3)*missing}")

        # Original U1, including wrap-around and off-chain entries.
        steps = [(a, b)+(0,)*(s-3) for a, b in [(0, 0), (1, 1), (-4, -4), (2, 1)]]
        if s >= 5:
            steps.append((0, 0, 1)+(0,)*(s-4))
        if 0 < r <= degree:
            steps.append((-r, -r)+(0,)*(s-3))
        for step in steps:
            value = Q(0)
            for k, coefficient in enumerate(square):
                exponents = [degree-delta+(k if j < 2 else 0) for j, delta in enumerate(step)]
                value += coefficient*rational_part(tuple(sorted(exponents+[degree])))
            expected = entry(step[0]) if step[0] == step[1] and not any(step[2:]) else 0
            assert reduce_fraction(p**s*value, p) == expected


def check_matrices():
    degree = 20
    for s in (3, 7):
        m, _, _ = parameters(s)
        rational_part = original_moments(s, (m+2)*degree)
        if s == 7:
            t = Q(2093945175, 620605562)
            K = 5*degree//2
            square = [comb(K, k)*(-t)**k for k in range(K+1)]
            check_factor("s=7 fixed", s, degree, square, [53, 59, 89, 107, 131],
                         [53, 59], rational_part)
        for split in (False, True):
            primes, active, square = lifted_factor(s, degree, split)
            if s == 7:
                assert primes == [107, 109, 113] and (not split or active == [107, 109])
                primes = primes+[131]
            check_factor(f"s={s} split={split}", s, degree, square, primes, active, rational_part)


if __name__ == "__main__":
    check_constants()
    check_matrices()
    print("PASS: exact constants, modular ranks, and original rational moments")
