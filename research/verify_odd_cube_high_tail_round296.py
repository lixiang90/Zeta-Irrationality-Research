"""Finite moment tests and carry-block determinants for the large-prime tail."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, log, prod, sqrt

from verify_odd_cube_outside_round295 import MOD, determinant, rational_part
from verify_odd_cube_two_direction_round294 import symbol


def symmetric_expansion(k, probe, mixed):
    """Coefficients at ordered pole multisets of J_k times a probe times 1 or phi(W)."""
    coefficients = defaultdict(int)
    for increments in product(range(k+1), repeat=6):
        a = prod((-1)**j * comb(k, j) for j in increments)
        shifts = [1+k+j for j in increments]
        if probe is not None:
            shifts[probe] += 1
        if not mixed:
            coefficients[tuple(sorted([0]+shifts))] += a
            continue
        for j in range(6):
            active = shifts.copy()
            active[0] += 5+j
            active[1] += 5+j
            coefficients[tuple(sorted([0]+active))] += a * (-1)**j * comb(5, j)
    return coefficients


def check_compact_columns():
    endpoints = sorted({Fraction(ell, j) for ell in range(1, 8)
                        for j in range(1, ell+1) if 2*j <= ell})
    expected = [
        [419, 529, 184, 773, 871, 362, 491, 471],
        [695, 670, 537, 450, 178, 870, 464, 40],
        [1008, 218, 271, 250, 611, 295, 949, 249],
    ]
    for k in (1, 2, 3):
        expansions = [symmetric_expansion(k, probe, mixed)
                      for probe, mixed in ((None, False), (0, False), (None, True),
                                           (0, True), (2, True))]
        dets = []
        for lo, hi in zip(endpoints, endpoints[1:]):
            midpoint = (lo+hi)/2
            cutoffs = tuple(int(ell/midpoint) for ell in range(1, 8))
            a, b, c, d, e = [sum(v*rational_part(poles, cutoffs) for poles, v in expansion.items()) % MOD
                             for expansion in expansions]
            dets.append(determinant([[a, b, b], [c, d, e], [c, e, d]]))
        assert dets == expected[k-1]
        print(f"Compact 3-column determinants at k={k} mod {MOD}: {dets}")


def check_binomial_blocks():
    assert symbol(7, (0,)*7, (1, 1, 0, 0, 0, 0, 0)) == Fraction(-397, 3024000)
    assert symbol(7, (0,)*7, (1, 1, 1, 1, 1, 1, 0)) == Fraction(122397791, 13063680000000)
    # q=1009, D=12, m=10p for the inner prime p=79.
    degree, m = 12, 790
    assert m+degree < MOD < 2*m
    a, b = MOD-m, 2*m-MOD
    ratios = []
    numerator = denominator = 1
    for i in range(degree+1):
        if i:
            numerator = numerator*(m+i)*i % MOD
            denominator = denominator*(a+i)*(b+i) % MOD
        ratios.append(comb(m, a) * numerator * pow(denominator, -1, MOD) % MOD)
        block = [[comb(m, a+j-l) % MOD if 0 <= a+j-l <= m else 0
                  for j in range(i+1)] for l in range(i+1)]
        assert determinant(block) == prod(ratios) % MOD != 0
    print("All 13 actual chain sizes give unit binomial determinants, exterior moments checked.")


def check_fractional_cutoffs():
    """Removing floor(D/p) just shifts the derivative numerator by 420*b powers."""
    endpoints = sorted({Fraction(j, ell) for ell in range(1, 8) for j in range(ell+1)})
    changes = []
    for left, right in zip(endpoints, endpoints[1:]):
        x = (left+right)/2
        coeffs = defaultdict(int)
        for ell in range(1, 8):
            v = 420//ell
            weight = (-1)**(7-ell) * comb(6, ell-1) * v
            for j in range(ell):
                coeffs[v*(int(ell*x)+1+j)-1] += weight
        support = {i:a for i, a in coeffs.items() if a}
        lo, hi = min(support), max(support)
        transformed = [0]*(hi-lo+1)
        for i, value in support.items():
            for j in range(i, hi+1):
                transformed[j-lo] += value * comb(hi-i, j-i)
        nonzero = [a > 0 for a in transformed if a]
        changes.append(sum(a != b for a, b in zip(nonzero, nonzero[1:])))
    assert changes == [5, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]
    print(f"Descartes counts for the fractional part of D/p: {changes}")


def check_budget_constants():
    # Strict integer tests for the two extreme CRT heights using e < 2.72.
    e_upper = Fraction(68, 25)
    assert 11**11 > e_upper**7 * 5**5 * 6**6
    assert 4**35 > e_upper**48
    assert 4**36 > e_upper**49
    assert 7*(118-7) + 6*(630-118) + 2*(976-630) == 4541
    # log(x) = 2*atanh((x-1)/(x+1)); use rational endpoints throughout.
    def log_interval(x, terms=32):
        t = (x-1)/(x+1)
        lower = 2*sum((t**(2*j+1)/(2*j+1) for j in range(terms)), Fraction())
        error = 2*t**(2*terms+1)/((2*terms+1)*(1-t*t))
        return lower, lower+error

    m_lower, m_upper = log_interval(Fraction(4))
    sqrt_two_upper = Fraction(1414214, 1000000)
    assert sqrt_two_upper**2 > 2
    _, log_upper = log_interval(1+sqrt_two_upper)
    target = Fraction(13337, 10000)
    assert 6*m_lower > 4*target
    assert (6*m_lower-4*target)**2 > 3*m_upper*(4*log_upper-m_lower)
    assert target > 6*m_upper-7 > Fraction(1317766, 1000000)
    sqrt_two_lower = Fraction(1414213562373, 10**12)
    sqrt_two_fine_upper = sqrt_two_lower+Fraction(1, 10**12)
    assert sqrt_two_lower**2 < 2 < sqrt_two_fine_upper**2
    cap_lower = 4*log_interval(1+sqrt_two_lower)[0]
    cap_upper = 4*log_interval(1+sqrt_two_fine_upper)[1]

    def binomial_floor(cap, theta):
        tails = [sum(comb(6, j)*theta**j*(1-theta)**(6-j) for j in range(k, 7))
                 for k in range(1, 7)]
        return cap*sum(tail**2 for tail in tails)/4

    lower = binomial_floor(cap_lower, m_lower/cap_upper)
    upper = binomial_floor(cap_upper, m_upper/cap_lower)
    assert Fraction(149799674353, 10**11) < lower < upper < Fraction(149799674354, 10**11)
    m, cap = log(4), 4*log(1+sqrt(2))
    spectral = (6*m-sqrt(3*m*(cap-m)))/4
    assert 6*log(5)-7 > 2.6566
    print(f"Entry lower={6*log(5)-7:.9f}; spectral bounds={spectral:.9f}, {float(lower):.11f}; full high upper=4541")


if __name__ == '__main__':
    check_fractional_cutoffs()
    check_compact_columns()
    check_binomial_blocks()
    check_budget_constants()
