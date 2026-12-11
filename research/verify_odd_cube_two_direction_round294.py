"""Exact certificates for the two mixed directions and the six prime bands."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb, prod

from verify_odd_cube_mixed_round293 import primes_between, rank_mod, reduce_fraction, scales
from verify_odd_cube_projection_round292 import harmonic


@cache
def principal_parts(shifts):
    """Expand the original rational function at every distinct pole."""
    poles = Counter(shifts)
    result = {}
    for v, order in poles.items():
        series = [Q(1)]+[Q(0)]*(order-1)
        for w, multiplicity in poles.items():
            if w == v:
                continue
            local = [Q((-1)**k*comb(multiplicity+k-1, k), (w-v)**(multiplicity+k))
                     for k in range(order)]
            series = [sum(series[j]*local[k-j] for j in range(k+1)) for k in range(order)]
        for k, coefficient in enumerate(series):
            result[v, order-k] = coefficient
    return result


@cache
def pole_sum(s, cutoffs, v, r):
    return -sum(c*harmonic(q+ell*v, r)/ell**(s-r)
                for (ell, c), q in zip(scales(s), cutoffs))


@cache
def symbol(s, cutoffs, shifts):
    return sum(a*pole_sum(s, cutoffs, v, r)
               for (v, r), a in principal_parts(tuple(sorted(shifts))).items())


def multiply(f, g):
    result = defaultdict(int)
    for (i, j), a in f.items():
        for (k, l), b in g.items():
            result[i+k, j+l] += a*b
    return {k:v for k, v in result.items() if v}


def conic(s, cutoffs, family):
    if family == 'six':
        coeffs = [(-1)**j*comb(5, j) for j in range(6)]
        basis = [{(0, 0):1}, {(5+i, 0):a for i, a in enumerate(coeffs)},
                 {(0, 5+i):a for i, a in enumerate(coeffs)}]
    else:
        basis = [{(0, 0):1}, {(1, 1):1}, {(1, 2):1}]
        if family == 'damped':
            basis[1][1, 2] = -1
            basis[2][1, 3] = -1

    def value(u, v):
        active = (u, u, v, v) if family == 'six' else (u, v)
        return symbol(s, cutoffs, active+(0,)*(s-len(active)))

    return [[sum(a*value(u, v) for (u, v), a in multiply(f, g).items()) for g in basis]
            for f in basis]


def determinant(matrix):
    (a, b, c), (_, d, e), (_, _, f) = matrix
    return a*(d*f-e*e)-b*(b*f-c*e)+c*(b*e-c*d)


def check_symbol_tables():
    tables = {'plain':[860, 170, 89, 155, 595], 'damped':[332, 246, 877, 493, 788, 858]}
    for family, expected in tables.items():
        for s, residue in zip(range(3, 15, 2), expected):
            h = conic(s, (0,)*(s-1)+(1,), family)
            assert reduce_fraction(determinant(h), 1009) == residue
            if s == 7 and family == 'damped':
                assert [[reduce_fraction(a, 1009) for a in row] for row in h] == [
                    [847, 554, 346], [554, 685, 326], [346, 326, 785]]
    expected = [262, 89, 73, 168, 102, 262, 523, 292, 525,
                193, 463, 100, 464, 425, 486, 273, 582]
    endpoints = sorted({Q(ell, j) for ell in range(1, 8) for j in range(1, ell+1)})
    residues = []
    for left, right in zip(endpoints, endpoints[1:]):
        x = (left+right)/2
        q = tuple(int(ell/x) for ell in range(1, 8))
        h = conic(7, q, 'six')
        residues.append(reduce_fraction(determinant(h), 1009))
        check_local_digit(h, 1009)
    assert residues == expected
    print("Conic determinants checked in both two-coordinate families and all 17 six-band types.")


def first_point(h, p):
    (a, b, c), (_, d, e), (_, _, f) = [[reduce_fraction(v, p) for v in row] for row in h]
    for x in range(1, p):
        for y in range(1, p):
            if (a+2*b*x+2*c*y+d*x*x+2*e*x*y+f*y*y) % p == 0:
                assert (b+d*x+e*y) % p or (c+e*x+f*y) % p
                return x, y
    raise AssertionError(f"No affine point off the two axes at {p}")


def check_local_digit(h, p):
    x, y = first_point(h, p)
    (a, b, c), (_, d, e), (_, _, f) = h

    def value(u, v):
        return a+2*b*u+2*c*v+d*u*u+2*e*u*v+f*v*v

    dx = reduce_fraction(2*(b+d*x+e*y), p)
    dy = reduce_fraction(2*(c+e*x+f*y), p)
    assert dx or dy
    assert reduce_fraction((value(x+p, y)-value(x, y))/p, p) == dx
    assert reduce_fraction((value(x, y+p)-value(x, y))/p, p) == dy


def factor_residues(degree):
    primes = primes_between(6*(degree+1), 7*degree)
    modulus = prod(primes)
    h = conic(7, (0, 0, 0, 0, 0, 0, 1), 'damped')
    result = []
    for p in primes:
        assert reduce_fraction(determinant(h), p)
        a, b = first_point(h, p)
        cofactor = modulus//p
        lift = lambda v: cofactor*(v*pow(cofactor, -1, p) % p)
        result.append((p, lift(a), lift(b)))
        print(f"D={degree}, outer p={p}, local coefficients=({a},{b})")
    return result


def square_mod(coefficients, p):
    poly = defaultdict(int, {(0, 0):1})
    for r, a, b in coefficients:
        for k in range(r+1):
            c = (-1)**k*comb(r, k)
            poly[r, r+k] += a*c
            poly[r, 2*r+k] += b*c
    reduced = {k:v % p for k, v in poly.items() if v % p}
    return {k:v % p for k, v in multiply(reduced, reduced).items() if v % p}


def cutoffs_at(s, degree, p):
    return tuple((ell*degree+(ell if c < 0 else 0))//p for ell, c in scales(s))


def entries_by_displacement(s, degree, p, square):
    q = cutoffs_at(s, degree, p)
    entries = defaultdict(int)
    for (i, j), coefficient in square.items():
        a, b = (v % p if v % p <= degree else v % p-p for v in (i, j))
        if min(a, b) < -degree:
            continue
        shifts = ((i-a)//p, (j-b)//p)+(0,)*(s-2)
        entries[a, b] += coefficient*reduce_fraction(symbol(s, q, shifts), p)
    return {k:v % p for k, v in entries.items() if v % p}


@cache
def scaled_original_pole(s, p, v, r):
    # p^r H_M^(r) modulo p, at the original shifts ell*v+b_ell.
    return -sum(c*harmonic((ell*v+(ell if c < 0 else 0))//p, r)/ell**(s-r)
                for ell, c in scales(s))


@cache
def direct_moment(s, p, shifts):
    assert s*(max(shifts)+1) < p*p
    value = 0
    for (v, r), a in principal_parts(shifts).items():
        factor = reduce_fraction(p**(s-r)*a, p)
        if factor:
            value += factor*reduce_fraction(scaled_original_pole(s, p, v, r), p)
    return value % p


def check_matrices():
    s, degree = 7, 16
    n = degree+1
    coefficients = factor_residues(degree)
    outer = [p for p, _, _ in coefficients]
    assert outer == [103, 107, 109]
    indices = [(i, j) for i in range(n) for j in range(n)]
    for p in [79, 89]+outer:
        square = square_mod(coefficients, p)
        entries = entries_by_displacement(s, degree, p, square)
        if p in outer:
            assert not entries
        else:
            h0 = Q(-9011, 90) if p == 79 else Q(162287, 720)
            assert entries[0, 0] == reduce_fraction(h0, p)
            assert all((i < 0 if p == 79 else i > 0) for i, j in entries if (i, j) != (0, 0))
        matrix = [[entries.get((k-i, l-j), 0) for k, l in indices] for i, j in indices]
        rank = rank_mod(matrix, p)
        assert rank == (0 if p in outer else n*n)
        # Independently use the actual poles of the unmoved rational function.
        steps = {(0, 0), (1, 0), (-1, 0)}
        if len(entries) > 1:
            steps.add(next(k for k in entries if k != (0, 0)))
        for a, b in steps:
            value = 0
            for (i, j), c in square.items():
                shifts = tuple(sorted((degree-a+i, degree-b+j)+(degree,)*(s-2)))
                value += c*direct_moment(s, p, shifts)
            assert value % p == entries.get((a, b), 0)
        print(f"p={p}, rank in the two active coordinates={rank}/{n*n}")


def check_guards():
    for s, q, expected in [(3, (0, 1, 2), Q(-17, 16)), (3, (0, 1, 1), Q(-1, 2)),
                           (5, (0, 0, 1, 1, 1), Q(-29, 8)),
                           (5, (0, 0, 0, 1, 1), Q(133, 8))]:
        assert symbol(s, q, (0,)*s) == expected
    # Both directions act at the same prime in the variant preserving all of the old inner band.
    q = (0, 0, 0, 0, 0, 0, 1)
    h0, hw, hv = conic(7, q, 'plain')[0]
    a, b = -h0/(2*hw), -h0/(2*hv)
    assert a and b and h0+a*hw+b*hv == 0
    print(f"Full-inner-band variant: outer linear coefficients {a}, {b}")


if __name__ == "__main__":
    check_symbol_tables()
    check_guards()
    check_matrices()
    print("PASS: exact symbols, outer cancellation, inner triangular ranks, and original moments")
