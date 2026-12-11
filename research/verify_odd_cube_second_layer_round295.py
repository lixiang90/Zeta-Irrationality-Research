"""Check an actual p² lift and two displacements in the same residue class."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from math import comb, lcm

from verify_odd_cube_two_direction_round294 import (
    conic, cutoffs_at, first_point, reduce_fraction, scales, symbol,
)


P = 1009
MOD = P * P
S = 7
DAMPING = 32


@cache
def harmonic_prefix(r, modulus):
    prefix = [0]
    for n in range(1, P):
        prefix.append((prefix[-1] + pow(n, -r, modulus)) % modulus)
    return prefix


@cache
def original_harmonic(v, order):
    """Negative weighted sum of p^r H_(ell*v+b)^(r) modulo p²."""
    total = 0
    for ell, c in scales(S):
        cutoff = ell * v + (ell if c < 0 else 0)
        blocks, tail = divmod(cutoff, P)
        assert blocks < P
        value = harmonic_prefix(order, MOD)[blocks]
        if order == 1:
            # Complete nonzero residue systems sum to zero modulo p.
            value += P * harmonic_prefix(1, P)[tail]
        total -= reduce_fraction(c, MOD) * pow(ell, order - S, MOD) * value
    return total % MOD


@cache
def original_moment(shifts):
    """p^s times the original rational moment at its unscaled poles."""
    assert S * (max(shifts) + 1) < MOD
    poles = Counter(shifts)
    total = 0
    for pole, order in poles.items():
        series = [1] + [0] * (order - 1)
        for other, multiplicity in poles.items():
            if other == pole:
                continue
            gap = other - pole
            scaled = (pow(gap // P, -1, MOD) if gap % P == 0
                      else P * pow(gap, -1, MOD))
            terms = [(-1)**k * comb(multiplicity + k - 1, k)
                     * pow(scaled, multiplicity + k, MOD) for k in range(order)]
            series = [sum(series[h] * terms[k-h] for h in range(k+1)) % MOD
                      for k in range(order)]
        total += sum(a * original_harmonic(pole, order-k)
                     for k, a in enumerate(series) if a)
    return total % MOD


def binomial_direction(power):
    """Coefficients of [x(1-x)]^(5*power), without huge polynomial products."""
    n = 5 * power
    a = 1
    terms = []
    for j in range(n+1):
        coefficient = (-1)**j * a % MOD
        if coefficient:
            terms.append((n+j, coefficient))
        a = a * (n-j) // (j+1)
    return terms


def original_square(a, b):
    one = binomial_direction(P)
    two = binomial_direction(2 * P)
    yield 0, 0, 1
    for direction, coefficient in one:
        yield direction, 0, 2*a*coefficient
        yield 0, direction, 2*b*coefficient
    for direction, coefficient in two:
        yield direction, 0, a*a*coefficient
        yield 0, direction, b*b*coefficient
    units = [(v, c) for v, c in one if c % P]
    for i, ci in one:
        for j, cj in (one if ci % P else units):
            yield i, j, 2*a*b*ci*cj


def original_digits(degree, offsets, a, b):
    values = defaultdict(int)
    for i, j, coefficient in original_square(a, b):
        coefficient %= MOD
        if coefficient == 0:
            continue
        for offset in offsets:
            shifts = (degree+i-offset, degree+i, degree+j, degree+j) + (degree,)*3
            # A pole cluster of size m contributes at most m denominator layers.
            freq = Counter(x % P for x in shifts)
            if max(freq.values()) < S - 1 + (coefficient % P == 0):
                continue
            values[offset] += coefficient * original_moment(tuple(sorted(shifts)))
    assert all(value % P == 0 for value in values.values())
    return [values[offset] // P % P for offset in offsets]


def derivative(degree, a, b, receiver, sender, extra_power=0):
    """Cross term calculated with the original exponents, not the moment lemma."""
    initial = [(0, 0, 1)]
    for j in range(6):
        c = (-1)**j * comb(5, j)
        initial.extend([(5+j, 0, a*c), (0, 5+j, b*c)])
    total = 0
    for j in range(DAMPING+1):
        r = (3 + DAMPING + j + extra_power, 3, 3, 3, 3, 3)
        c = (-1)**j * comb(DAMPING, j)
        for i, k, h in initial:
            powers = tuple(x+y for x, y in zip(r, (i, i, k, k, 0, 0)))
            shifts = [degree + P*x for x in powers] + [degree]
            shifts[0] += sender - receiver
            total += 2*c*h * original_moment(tuple(sorted(shifts)))
    return total % P


def check_lift():
    degree = 156
    assert 6*(degree+1) < P < 7*degree
    a, b = first_point(conic(S, cutoffs_at(S, degree, P), 'six'), P)
    offsets = [-1, 0, 1]
    before = original_digits(degree, offsets, a, b)
    columns = [[derivative(degree, a, b, row, col) for col in offsets]
               for row in offsets]
    k = columns[0][0]
    assert k and all(columns[i][j] == (k if i == j else 0)
                     for i in range(3) for j in range(3))
    digits = [(-value * pow(k, -1, P)) % P for value in before]
    after = [(value + sum(x*y for x, y in zip(row, digits))) % P
             for value, row in zip(before, columns)]
    assert (before[1]**2-before[0]*before[2]) % P != 0
    assert (a, b, before, k, digits) == (1, 593, [696, 74, 313], 487, [674, 379, 335])
    assert after == [0, 0, 0]
    print(f"D={degree}, p={P}, (a,b)=({a},{b}), offsets={offsets}")
    print(f"p^6 C before={before}, derivative={k} I, digits={digits}, after={after}")
    print("The actual principal 2 by 2 block goes from rank 2 to rank 0.")


def check_paired_offsets():
    degree = 700
    assert degree < P < 2*degree
    a, b = first_point(conic(S, cutoffs_at(S, degree, P), 'six'), P)
    offsets = [-609, 400]
    assert offsets[1]-offsets[0] == P
    rows = [[derivative(degree, a, b, row, offsets[0], u) for u in (0, 1)]
            for row in offsets]
    det = (rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]) % P
    assert rows == [[97, 260], [579, 97]] and det == 129
    print(f"D={degree}, p={P}, shared residue, offsets={offsets}, rows={rows}, det={det}")


def check_exterior_scalar():
    values = []
    for k in (5, 10):
        rational = sum((-1)**j * comb(k, j) * symbol(S, (0,)*S, (k+j, k+j)+(0,)*5)
                       for j in range(k+1))
        values.append(reduce_fraction(rational, P))
    scalar = (2*values[0]+values[1]) % P
    assert values == [754, 232] and scalar == 731
    print(f"Exterior moments mod {P} are {values}; the full-rank scalar is {scalar}.")


def check_density_signs():
    """Descartes on (0,1), for the derivative of each of the 17 densities."""
    base = lcm(*range(1, S+1))
    endpoints = sorted({Fraction(ell, k) for ell in range(1, S+1) for k in range(1, ell+1)})
    variations = []
    for left, right in zip(endpoints, endpoints[1:]):
        midpoint = (left+right)/2
        polynomial = defaultdict(int)
        for ell in range(1, S+1):
            v = base // ell
            cutoff = int(ell/midpoint)
            weight = (-1)**(S-ell) * comb(S-1, ell-1) * v
            for k in range(ell):
                polynomial[v*(cutoff+1+k)-1] += weight
        support = {i:c for i, c in polynomial.items() if c}
        lo, hi = min(support), max(support)
        degree = hi-lo
        transformed = [0]*(degree+1)
        # After removing t^lo, substitute t=x/(1+x) and clear (1+x)^degree.
        for i, c in support.items():
            offset = i-lo
            binomial = 1
            for j in range(offset, degree+1):
                transformed[j] += c*binomial
                binomial = binomial*(degree-j)//(j-offset+1)
        signs = [value > 0 for value in transformed if value]
        variations.append(sum(a != b for a, b in zip(signs, signs[1:])))
    assert variations == [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0]
    print(f"Descartes variations on (0,1) for all 17 density types: {variations}")


if __name__ == '__main__':
    check_lift()
    check_paired_offsets()
    check_exterior_scalar()
    check_density_signs()
