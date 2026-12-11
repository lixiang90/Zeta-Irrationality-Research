"""Verify the round 295 axis certificate and an original-pole example modulo p²."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from math import comb, factorial

DEGREE = 7
SCALES = [(ell, Fraction((-1) ** (7 - ell) * comb(6, ell - 1) * ell**6, factorial(6)))
          for ell in range(1, 8)]
BASIS = [{(0, 0): 1},
         {(5 + i, 0): (-1)**i * comb(5, i) for i in range(6)},
         {(0, 5 + i): (-1)**i * comb(5, i) for i in range(6)}]
MONOMIALS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
PAIRS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
MINOR_ROWS = [0, 2, 5, 6, 8, 1, 7, 4, 10, 9, 3, 12, 13, 14, 15]
MINOR_VALUES = [734, 200, 1008, 105, 282, 486, 302, 266, 29,
                739, 411, 660, 368, 161, 105, 1001, 652]


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def product(left, right):
    result = defaultdict(int)
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            result[i + k, j + l] += a * b
    return result


def affine_polynomial(a, b):
    result = {(0, 0): 1}
    result.update({k: a * v for k, v in BASIS[1].items()})
    result.update({k: b * v for k, v in BASIS[2].items()})
    return result


@cache
def harmonic_mod(n, order, modulus):
    return sum(pow(k, -order, modulus) for k in range(1, n + 1)) % modulus


@cache
def reduced_poles(shifts, modulus):
    """Taylor coefficients at the small poles, over the indicated residue ring."""
    counts = Counter(shifts)
    terms = []
    for pole, degree in counts.items():
        series = [1] + [0] * (degree - 1)
        for other, multiple in counts.items():
            if other == pole:
                continue
            inverse = pow(other - pole, -1, modulus)
            factor = [(-1)**k * comb(multiple + k - 1, k) * pow(inverse, multiple + k, modulus)
                      for k in range(degree)]
            series = [sum(series[k - j] * factor[j] for j in range(k + 1)) % modulus
                      for k in range(degree)]
        terms.extend((pole, degree - k, coeff) for k, coeff in enumerate(series))
    return terms


@cache
def pole_weight(cutoffs, pole, order, modulus):
    return -sum(residue(c, modulus) * pow(ell, order - DEGREE, modulus)
                * harmonic_mod(q + ell * pole, order, modulus)
                for (ell, c), q in zip(SCALES, cutoffs)) % modulus


def symbol(poly, cutoffs, modulus, axis=None):
    total = 0
    for (u, v), coefficient in poly.items():
        shifts = [u, u, v, v, 0, 0, 0]
        if axis is not None:
            shifts.pop(axis)
        total += coefficient * sum(c * pole_weight(cutoffs, pole, order, modulus)
                                   for pole, order, c in reduced_poles(tuple(sorted(shifts)), modulus))
    return total % modulus


def quadratic(cutoffs, modulus, axis=None):
    return [((1 if i == j else 2) * symbol(product(BASIS[i], BASIS[j]), cutoffs, modulus, axis))
            % modulus for i, j in PAIRS]


def determinant_mod(rows, p):
    rows = [row[:] for row in rows]
    det = 1
    for col in range(len(rows)):
        pivot = next((i for i in range(col, len(rows)) if rows[i][col] % p), None)
        if pivot is None:
            return 0
        if pivot != col:
            rows[pivot], rows[col] = rows[col], rows[pivot]
            det = -det
        entry = rows[col][col] % p
        det = det * entry % p
        inverse = pow(entry, -1, p)
        for i in range(col + 1, len(rows)):
            factor = rows[i][col] * inverse % p
            rows[i] = [(a - factor * b) % p for a, b in zip(rows[i], rows[col])]
    return det % p


def check_minors():
    p = 1009
    bounds = sorted({Fraction(ell, j) for ell in range(1, 8) for j in range(1, ell + 1)})
    columns = [(i, j) for i in range(5) for j in range(5 - i)]
    values = []
    for left, right in zip(bounds, bounds[1:]):
        z = (left + right) / 2
        cutoffs = tuple(int(ell / z) for ell in range(1, 8))
        rows = []
        for axis in (None, 0, 2):
            coeffs = quadratic(cutoffs, p, axis)
            for i, j in MONOMIALS:
                row = [0] * 15
                for (u, v), c in zip(MONOMIALS, coeffs):
                    row[columns.index((i + u, j + v))] = c
                rows.append(row)
        values.append(determinant_mod([rows[i] for i in MINOR_ROWS], p))
    assert values == MINOR_VALUES
    print("17 specified quartic minors modulo 1009:", values)


def cutoffs_at(degree, p):
    return tuple((ell * degree + (ell if c < 0 else 0)) // p for ell, c in SCALES)


def first_point(cutoffs, p):
    h = quadratic(cutoffs, p)
    for a in range(1, p):
        for b in range(1, p):
            value = sum(c * a**i * b**j for c, (i, j) in zip(h, MONOMIALS))
            if value % p == 0:
                return a, b
    raise AssertionError("No conic point with two active directions")


@cache
def true_poles(shifts):
    """Exact unscaled principal parts, computed by polynomial division of Taylor series."""
    counts = Counter(shifts)
    result = []
    for pole, degree in counts.items():
        denominator = [1] + [0] * (degree - 1)
        for other in shifts:
            if other != pole:
                denominator = [denominator[k] * (other - pole) + (denominator[k-1] if k else 0)
                               for k in range(degree)]
        inverse = []
        for k in range(degree):
            lower = sum(denominator[j] * inverse[k - j] for j in range(1, k + 1))
            inverse.append((int(k == 0) - lower) * Fraction(1, denominator[0]))
        result.extend((pole, degree - k, c) for k, c in enumerate(inverse))
    return result


def scaled_harmonic(n, order, p):
    # Multiples of p are summed in the original indices, with the p^order factor removed.
    assert n < p * p
    value = harmonic_mod(n // p, order, p * p)
    if order == 1:
        value += p * harmonic_mod(n % p, 1, p)
    return value % (p * p)


@cache
def true_pole_weight(pole, order, p):
    modulus = p * p
    return -sum(residue(c, modulus) * pow(ell, order - DEGREE, modulus)
                * scaled_harmonic(ell * pole + (ell if c < 0 else 0), order, p)
                for ell, c in SCALES) % modulus


def true_scaled_constant(shifts, p):
    modulus = p * p
    return sum(residue(p**(DEGREE - order) * c, modulus) * true_pole_weight(pole, order, p)
               for pole, order, c in true_poles(tuple(sorted(shifts)))) % modulus


def actual_square(a, b, p):
    modulus = p * p

    def terms(exponent):
        return [(exponent + k, (-1)**k * comb(exponent, k) % modulus)
                for k in range(exponent + 1)]

    one = terms(5 * p)
    two = terms(10 * p)
    square = defaultdict(int)
    square[0, 0] = 1
    for k, value in one:
        square[k, 0] += 2 * a * value
        square[0, k] += 2 * b * value
    for k, value in two:
        square[k, 0] += a * a * value
        square[0, k] += b * b * value
    units = [(k, value) for k, value in one if value % p]
    for k, first in one:
        for l, second in (one if first % p else units):
            square[k, l] += 2 * a * b * first * second
    return {key: value % modulus for key, value in square.items() if value % modulus}


def direct_entry(square, degree, p, delta):
    value = 0
    for (u, v), coefficient in square.items():
        shifts = [degree - r + e for r, e in zip(delta, (u, u, v, v, 0, 0))]
        shifts.append(degree)
        largest_group = max(Counter(w % p for w in shifts).values())
        if largest_group + int(bool(coefficient % p)) < DEGREE:
            continue
        value += coefficient * true_scaled_constant(shifts, p)
    return value % (p * p)


def check_unscaled_entries():
    degree, p = 24, 157
    q = cutoffs_at(degree, p)
    a, b = first_point(q, p)
    model = affine_polynomial(a, b)
    squared = product(model, model)
    true = actual_square(a, b, p)
    diag = symbol(squared, q, p * p)
    assert diag % p == 0
    entries = {(0,) * 6: diag // p}
    for r in (1, -1, 3, -3):
        for axis in (0, 2, 4):
            delta = tuple(r if j == axis else 0 for j in range(6))
            entries[delta] = -symbol(squared, q, p, axis) * pow(r, -1, p) % p
        entries[(r,) * 6] = symbol(squared, cutoffs_at(degree - r, p), p, 6) * pow(r, -1, p) % p
        for pair, factor in enumerate((a, b)):
            shift = int(r < 0)
            correction = {(5 + i + shift, 0) if pair == 0 else (0, 5 + i + shift):
                          (-1)**i * comb(4, i) for i in range(5)}
            delta = tuple(r if j // 2 == pair else 0 for j in range(6))
            entries[delta] = -10 * factor * symbol(product(model, correction), q, p) * pow(r, -1, p) % p
    entries[(1, -1, 0, 0, 0, 0)] = 0
    entries[(0, 0, 0, 0, 1, -1)] = 0
    axis = next(j for j in (0, 2) if symbol(squared, q, p, j))
    axis_value = symbol(squared, q, p, axis)
    half = (degree + 1) // 2
    cauchy = []
    for i in range(half):
        row = []
        for j in range(half, 2 * half):
            delta = tuple(j - i if k == axis else 0 for k in range(6))
            value = -axis_value * pow(j - i, -1, p) % p
            entries[delta] = value
            row.append(value)
        cauchy.append(row)
    cauchy_det = determinant_mod(cauchy, p)
    assert cauchy_det
    for delta, expected in entries.items():
        value = direct_entry(true, degree, p, delta)
        assert value == p * expected, (delta, expected, value)
    # The principal example uses only this prime. Independent second digits vary the diagonal.
    assert any(derivative % p for derivative in
               (2 * symbol(product(model, BASIS[axis]), q, p) for axis in (1, 2)))
    print(f"Direct unscaled poles at D={degree}, p={p}, (a,b)=({a},{b}): "
          f"{len(entries)} entries of p^7 C mod p² agree, diagonal/p={diag//p}, "
          f"axis {axis+1} has K={axis_value}, {half}-row Cauchy determinant={cauchy_det}.")


if __name__ == "__main__":
    check_minors()
    check_unscaled_entries()
