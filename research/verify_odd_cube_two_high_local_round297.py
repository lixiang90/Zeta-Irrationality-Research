"""Round 297. Check the two global columns, actual pole weights and tensor kernels."""

from fractions import Fraction
from itertools import product
from math import comb

from verify_odd_cube_axis_round295 import determinant_mod, residue
from verify_odd_cube_high_tail_local_round296 import bare_constant, nonzero_eigenvalues, rank_mod


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def square_coefficient(start, endpoint_power, exponent, q):
    k = exponent - 2 * start
    return (-1)**(k % 2) * binomial(2 * endpoint_power, k) % q


def check_poles():
    q, degree = 233, 2
    h = Fraction(-397, 3024000)
    for carries, expected in [
        ((q, 0, q, 0, 0, 0), h), ((q, 0, q - 1, 0, 0, 0), 0),
        ((42, 0, 78, 0, 0, 0), 0), ((0,) * 6, 0),
    ]:
        shifts = tuple(sorted([degree + t for t in carries] + [degree]))
        original = q**7 * bare_constant(shifts)
        assert residue(original, q) == residue(Fraction(expected), q)
    print("Original uncompressed harmonic poles at D=2, q=233 verified.")


def kron_sum(left, right, a, b, q):
    indices = list(product(range(len(left)), range(len(right))))
    return [[(a*a * left[i][k] * (j == l) + b*b * right[j][l] * (i == k)) % q
             for k, l in indices] for i, j in indices]


def check_example(degree, q, a, b):
    n = degree + 1
    assert 115 * degree < q < 118 * degree
    two_start = 59 * degree
    end = two_start // 2
    profile = []
    for delta in range(-degree, degree + 1):
        assert square_coefficient(8 * degree, (q - 1) // 2, q + delta, q) == 1
        profile.append(square_coefficient(end, end, q + delta, q))
    companion = [[profile[j - i + degree] for j in range(n)] for i in range(n)]
    assert determinant_mod(companion, q)
    pair_indices = list(product(range(n), repeat=2))
    pair = [[companion[j][l] for k, l in pair_indices] for i, j in pair_indices]
    assert rank_mod(pair, q) == nonzero_eigenvalues(pair, q) == n
    z = n * (n - 1)
    reduced = kron_sum(companion, companion, a, b, q)
    raw_rank = n*n * (2*n*z + rank_mod(reduced, q))
    raw_nonzero = n*n * (2*n*z + nonzero_eigenvalues(reduced, q))
    if degree == 2:
        full_four_axes = kron_sum(pair, pair, a, b, q)
        assert n*n * rank_mod(full_four_axes, q) == raw_rank
        assert n*n * nonzero_eigenvalues(full_four_axes, q) == raw_nonzero
    assert raw_nonzero <= raw_rank <= n*n * (2*n**3 - n*n)
    print(f"D={degree}, q={q}, a={a}, b={b}, N={n**6}, "
          f"rank={raw_rank}, nonzero spectrum={raw_nonzero}")


def check_heights():
    e_upper = Fraction(2718282, 10**6)
    assert 4**70 > e_upper**97
    # H at (8, 115/2) plus the fixed [z(1-z)]^(59D/2) exceeds 55 D in decay.
    assert Fraction(131**131, 16**16 * 115**115) * 4**59 > e_upper**110
    assert 7*Fraction(108) + 6*3 + 7*Fraction(5, 2) + 6*Fraction(1019, 2) + 2*346 == Fraction(9081, 2)
    print("Old and new CRT height margins and the full bound 4540.5 verified.")


if __name__ == "__main__":
    check_heights()
    check_poles()
    check_example(2, 233, 1, 1)
    sqrt_minus_one = next(x for x in range(1, 233) if x*x % 233 == 232)
    check_example(2, 233, 1, sqrt_minus_one)
    check_example(4, 463, 1, 1)
