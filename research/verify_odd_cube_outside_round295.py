"""Verify the small-prime blocks and outer leading coefficient in round 295."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb, factorial, prod


MOD = 1009
S = 7
SCALES = range(1, S + 1)
COEFFICIENT = {
    ell: (-1)**(S-ell) * comb(S-1, ell-1) * ell**(S-1)
    * pow(factorial(S-1), -1, MOD) % MOD
    for ell in SCALES
}
EXPECTED = [407, 117, 278, 22, 320, 209, 45, 316, 636, 410, 553, 68,
            853, 996, 185, 616, 301, 886]


@cache
def harmonic(index, order):
    if index < 0:
        raise ValueError("Negative harmonic endpoint")
    return sum(pow(j, -order, MOD) for j in range(1, index + 1)) % MOD


@cache
def principal_parts(shifts):
    """Partial fractions of prod_t (n+t)^(-m_t), including negative shifts."""
    multiplicities = Counter(shifts)
    parts = []
    for offset, pole_order in multiplicities.items():
        series = [1] + [0] * (pole_order - 1)
        for other, multiplicity in multiplicities.items():
            if other == offset:
                continue
            factor = [
                (-1)**j * comb(multiplicity+j-1, j)
                * pow(other-offset, -multiplicity-j, MOD) % MOD
                for j in range(pole_order)
            ]
            series = [
                sum(series[i] * factor[j-i] for i in range(j+1)) % MOD
                for j in range(pole_order)
            ]
        parts.extend((offset, pole_order-j, value)
                     for j, value in enumerate(series))
    if sum(value for _, order, value in parts if order == 1) % MOD:
        raise AssertionError("Uncancelled simple residues")
    for n in (23, 37):
        original = prod(pow(n + shift, -1, MOD) for shift in shifts) % MOD
        expanded = sum(value * pow(n + offset, -order, MOD)
                       for offset, order, value in parts) % MOD
        if original != expanded:
            raise AssertionError((shifts, n, original, expanded))
    return parts


@cache
def rational_part(shifts, cutoffs):
    return -sum(COEFFICIENT[ell] * pow(ell, order-S, MOD) * value
                * harmonic(q + ell*offset, order)
                for ell, q in zip(SCALES, cutoffs)
                for offset, order, value in principal_parts(shifts)) % MOD


def determinant(matrix):
    result = 1
    for j in range(len(matrix)):
        pivot = next((i for i in range(j, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            result = -result
        diagonal = matrix[j][j]
        result = result * diagonal % MOD
        inverse = pow(diagonal, -1, MOD)
        for i in range(j+1, len(matrix)):
            ratio = matrix[i][j] * inverse % MOD
            if ratio:
                for k in range(j+1, len(matrix)):
                    matrix[i][k] = (matrix[i][k] - ratio*matrix[j][k]) % MOD
    return result


def block(size_bits, cutoffs):
    def entry(i, j):
        negative = (j & ~i).bit_count()
        positive = (i & ~j).bit_count()
        shifts = (-1,)*negative + (0,)*(S-negative-positive) + (1,)*positive
        return rational_part(shifts, cutoffs)

    size = 1 << size_bits
    return [[entry(i, j) for j in range(size)] for i in range(size)]


def main():
    endpoints = sorted({Fraction(1, 2), Fraction(1)} | {
        Fraction(ell, k) for ell in SCALES for k in range(ell+1, 2*ell)
    })
    products = []
    for left, right in zip(endpoints, endpoints[1:]):
        midpoint = (left + right) / 2
        cutoffs = tuple(ell // midpoint for ell in SCALES)
        values = [determinant(block(k, cutoffs)) for k in range(S)]
        product = prod(values) % MOD
        products.append(product)
        print(f"({left}, {right}): {values} -> {product}")
    if products != EXPECTED:
        raise AssertionError((products, EXPECTED))

    # phi(W)^2 = W^10 (1-W)^10, W is the product of two coordinates.
    outer = sum((-1)**j * comb(10, j)
                * rational_part((0,)*5 + (10+j,)*2, (0,)*S)
                for j in range(11)) % MOD
    if outer != 232:
        raise AssertionError(outer)
    print(f"PASS: {len(products)*S} block determinants, "
          f"outer coefficient {outer} modulo {MOD}")


if __name__ == "__main__":
    main()
