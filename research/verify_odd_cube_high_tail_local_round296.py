"""Check the round 296 corner and ramified spectrum against the original poles."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial

from verify_odd_cube_axis_round295 import determinant_mod, residue, true_poles


@cache
def harmonic(index, order):
    return sum((Fraction(1, t**order) for t in range(1, index + 1)), Fraction())


@cache
def pole_weight(s, shift, order):
    total = Fraction()
    for ell in range(1, s + 1):
        scale = Fraction((-1)**(s - ell) * comb(s - 1, ell - 1) * ell**(s - 1),
                         factorial(s - 1))
        end = ell * shift + (ell if scale < 0 else 0)
        total -= scale * Fraction(ell)**(order - s) * harmonic(end, order)
    return total


@cache
def bare_constant(sorted_shifts):
    s = len(sorted_shifts)
    return sum((coefficient * pole_weight(s, pole, order)
                for pole, order, coefficient in true_poles(sorted_shifts)), Fraction())


def entry(degree, row, col):
    shifts = [degree + i - j for i, j in zip(row, col)] + [degree]
    return bare_constant(tuple(sorted(shifts)))


def rank_mod(matrix, q):
    reduced = [list(row) for row in matrix]
    current = 0
    for col in range(len(reduced[0])):
        pivot = next((i for i in range(current, len(reduced)) if reduced[i][col] % q), None)
        if pivot is None:
            continue
        reduced[pivot], reduced[current] = reduced[current], reduced[pivot]
        inverse = pow(reduced[current][col], -1, q)
        for i in range(current + 1, len(reduced)):
            factor = reduced[i][col] * inverse % q
            if factor:
                reduced[i] = [(x - factor * y) % q for x, y in zip(reduced[i], reduced[current])]
        current += 1
        if current == len(reduced):
            break
    return current


def multiply(left, right, q):
    columns = list(zip(*right))
    return [[sum(x * y for x, y in zip(row, col)) % q for col in columns] for row in left]


def nonzero_eigenvalues(matrix, q):
    # For an N by N matrix its rank on the stabilized image equals the total
    # algebraic multiplicity of the nonzero roots of its characteristic polynomial.
    exponent = 1
    while exponent < len(matrix):
        matrix = multiply(matrix, matrix, q)
        exponent *= 2
    return rank_mod(matrix, q)


def check_small(s, degree, q):
    dim = s - 1
    k = (q + s - 1) // s - degree
    assert s * degree < q < 2 * s * degree
    n = degree + 1
    top = degree // k
    g = n - top * k
    indices = list(product(range(n), repeat=dim))
    constants = [[entry(degree, i, j) for j in indices] for i in indices]
    depths = [sum(x >= k for x in i) for i in indices]
    lower = [i for i, depth in enumerate(depths) if depth == 0]
    upper = [j for j, index in enumerate(indices) if min(index) >= n - k]
    high_rows = [i for i in range(len(indices)) if i not in lower]
    low_cols = [j for j in range(len(indices)) if j not in upper]
    for evaluation in [0, 1, 2]:
        scaled = [[residue(q**depths[i] * (c + (evaluation if i == j else 0)), q)
                   for j, c in enumerate(row)] for i, row in enumerate(constants)]
        assert all(not scaled[i][j] for i in high_rows for j in upper)
        assert determinant_mod([[scaled[i][j] for j in low_cols] for i in high_rows], q)
        corner = [[scaled[i][j] for j in upper] for i in lower]
        assert bool(determinant_mod(scaled, q)) == bool(determinant_mod(corner, q))

    layers = [sum(x // k for x in index) for index in indices]
    ramified = []
    for i, row in enumerate(constants):
        residues = []
        for j, c in enumerate(row):
            power = dim * top + layers[i] - layers[j]
            quotient, remainder = divmod(power, top + 1)
            ordinary = c * q**quotient
            assert ordinary.denominator % q
            residues.append(0 if remainder else residue(ordinary, q))
        ramified.append(residues)
    actual = nonzero_eigenvalues(ramified, q)
    lower_bound = ((top + 1)**dim - (top + 1)) * g**dim
    assert actual >= lower_bound
    assert (dim * top * actual) % (top + 1) == 0
    print(f"s={s}, D={degree}, q={q}, k={k}, K={top}, "
          f"nonzero spectrum={actual}, guaranteed={lower_bound}")


def check_singular_corner():
    s, degree, q = 7, 24, 181
    k = (q + s - 1) // s - degree
    rows = list(product(range(k), repeat=s - 1))
    cols = list(product(range(degree + 1 - k, degree + 1), repeat=s - 1))
    assert set(rows).isdisjoint(cols)
    corner = [[residue(entry(degree, i, j), q) for j in cols] for i in rows]
    rank = rank_mod(corner, q)
    assert len(corner) == 64 and rank == 59
    assert determinant_mod(corner, q) == 0
    print(f"s={s}, D={degree}, q={q}, k={k}, bare corner rank={rank}/{len(corner)}")


if __name__ == "__main__":
    for prime in [13, 17, 19, 23]:
        check_small(3, 4, prime)
    check_singular_corner()
