"""Check the two independent strip controls and the exact coefficient multiplier."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, lcm, prod

from sympy import Matrix, Rational, eye, primerange

from verify_odd_cube_axis_round295 import SCALES, residue, true_poles
from verify_odd_cube_high_tail_local_round296 import entry
from verify_odd_cube_two_direction_round294 import symbol


def moment(g_power, h_power, y_power=0, extra_w=0):
    """h_0(G^i H^j Y^t W^w) with the original seven partial-fraction slopes."""
    total = Fraction()
    for i, j in product(range(g_power+1), range(h_power+1)):
        w = g_power+i+y_power+extra_w
        v = h_power+j+y_power
        shifts = (w, w, v, v, y_power, y_power, 0)
        total += (-1)**(i+j)*comb(g_power, i)*comb(h_power, j)*symbol(7, (0,)*7, shifts)
    return total


def control_constants():
    ell, m, e = moment(1, 0), moment(2, 0), moment(1, 1)
    a = -6*ell/(5*m+4*e)
    b = 2*a
    u, v = ell+m*a+e*b, ell+e*a+m*b
    tangent_square = m*(v*v+u*u)-2*e*u*v

    def evaluate(x, y):
        diagonal = 2*ell*(x+y)+m*(x*x+y*y)+2*e*x*y
        shift = 2*(v*(ell+m*x+e*y)-u*(ell+e*x+m*y))
        return diagonal, shift

    def with_s(i, j):
        return moment(i, j, 1)-moment(i, j, 1, 1)

    response = with_s(0, 0)+a*with_s(1, 0)+b*with_s(0, 1)
    values = [ell, m, e, a, b, u, v, tangent_square, response]
    assert [residue(x, 1009) for x in values] == [338, 673, 375, 953, 897, 361, 826, 86, 119]
    assert evaluate(a, b) == (0, 0)
    assert u+v
    intercept = -2*ell/m
    for point, expected in [((0, 0), 541), ((intercept, 0), 96), ((0, intercept), 517)]:
        c, d = evaluate(*point)
        assert not c and residue(d, 1009) == expected
    assert residue(evaluate(1, 1)[0], 1009) == 421
    print("Independent strip equations, both axes, Jacobian and Hensel pivot checked exactly.")
    return a, b, u, v, evaluate


@cache
def unit_prefix(end, prime):
    return sum(pow(j, -1, prime) for j in range(1, end+1)) % prime


@cache
def original_scaled(shifts, prime, precision):
    """q^7 times the original rational part, to one or two digits."""
    assert precision in (1, 2)
    modulus = prime**precision
    total = 0
    for pole, order, coefficient in true_poles(tuple(sorted(shifts))):
        scaled = residue(coefficient * prime**(7-order), modulus)
        for ell, weight in SCALES:
            index = ell*pole + (ell if weight < 0 else 0)
            assert index < prime**2
            harmonic = sum(pow(j, -order, modulus) for j in range(1, index//prime+1))
            if precision == 2 and order == 1:
                # Every completed residue block has zero reciprocal sum mod q.
                harmonic += prime*unit_prefix(index % prime, prime)
            total -= scaled*residue(weight, modulus)*pow(ell, order-7, modulus)*harmonic
    return total % modulus


def check_original_entries(constants):
    a, b, u, v, evaluate = constants
    degree, offset = 8, 6
    # G(y^q), H(y^q) are the exact first residues of G(y)^q, H(y)^q.
    primes = list(primerange(115*degree+1, 118*degree))
    assert primes == [929, 937, 941]
    offsets = [(0, 0, 0, 0, t, 0) for t in (-offset, -1, 0, 1, offset-1, offset, offset+1)]
    offsets += [(1, 1, 0, 0, 0, 0), (0, 0, -1, -1, offset, 0)]
    for q in primes:
        for x, y in [(a, b), (1, 1), (0, 0), (a, 0)]:
            terms = {(0, 0, 0): 1}
            for j, sign in [(1, 1), (2, -1)]:
                terms[j, 0, 0] = sign*x
                terms[0, j, 0] = sign*y
                terms[j, 0, 1] = sign*v
                terms[0, j, 1] = -sign*u
            square = defaultdict(Fraction)
            for pos, first in terms.items():
                for other, second in terms.items():
                    square[tuple(i+j for i, j in zip(pos, other))] += first*second
            c, d = evaluate(x, y)
            for delta in offsets:
                actual = 0
                for (w, vpower, move), coeff in square.items():
                    powers = [q*w, q*w, q*vpower, q*vpower, move*offset, 0]
                    shifts = tuple(degree+k-j for k, j in zip(powers, delta))+(degree,)
                    actual += residue(coeff, q)*original_scaled(shifts, q, 1)
                expected = c if not any(delta) else d if delta == (0, 0, 0, 0, offset, 0) else 0
                assert actual % q == residue(expected, q)
    print("D=8, q=929,937,941: all 108 raw entries agree with the diagonal and shift formula.")


def check_second_digit(constants):
    # A local integral representative of the proven first residue. Its second
    # digit is computed from the original large poles, without the reduced symbol.
    degree, q, half_shift = 8, 929, 6
    a, b, u, v, _ = constants
    local = {(0,)*6: 1}
    for power, sign in [(1, 1), (2, -1)]:
        for move, cw, cv in [(0, a, b), (half_shift, v, -u)]:
            local[power*q, power*q, 0, 0, move, 0] = sign*residue(cw, q)
            local[0, 0, power*q, power*q, move, 0] = sign*residue(cv, q)

    def next_digits():
        square = defaultdict(int)
        for left, first in local.items():
            for right, second in local.items():
                square[tuple(x+y for x, y in zip(left, right))] += first*second
        result = []
        for delta in [-half_shift, 0, half_shift]:
            value = 0
            for powers, coefficient in square.items():
                shifts = [degree+k for k in powers]+[degree]
                shifts[4] -= delta
                value += coefficient*original_scaled(tuple(shifts), q, 2)
            value %= q*q
            assert value % q == 0
            result.append(value//q)
        return result

    def with_s(i, j):
        return moment(i, j, 1)-moment(i, j, 1, 1)

    pivot = residue(2*(with_s(0, 0)+a*with_s(1, 0)+b*with_s(0, 1)), q)
    spill = residue(2*(v*with_s(1, 0)-u*with_s(0, 1)), q)
    before = next_digits()
    corrections = []
    for idx, delta in enumerate([-half_shift, 0, half_shift]):
        value = before[idx]+(spill*corrections[-1] if corrections else 0)
        digit = -value*pow(pivot, -1, q) % q
        corrections.append(digit)
        local[q, q, q, q, q+delta, q] = q*digit
        local[2*q, 2*q, q, q, q+delta, q] = -q*digit
    assert next_digits() == [0, 0, 0]
    print(f"q=929 second digit at offsets -6,0,6: {before}, lifts {corrections}, after [0, 0, 0].")


def valuation_integer(value, prime):
    assert value
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return order


def compare_multipliers(matrix, prime_bound):
    size = matrix.rows
    power = size+1
    common = lcm(*(int(x.q) for x in matrix))
    primes = list(primerange(prime_bound+1))
    mark = prod(primes)
    scaled = -common*matrix
    encoded = int((mark*common**power*eye(size) - scaled**power).det())
    coefficients = (-matrix).charpoly().all_coeffs()
    actual = lcm(*(int(x.q) for x in coefficients))
    recovered = {p: size*valuation_integer(common, p)-valuation_integer(encoded, p)//power for p in primes}
    assert actual == prod(p**v for p, v in recovered.items())
    return {p: v for p, v in recovered.items() if v}


def check_full_denominator():
    # Both off-diagonal entry denominators disappear in this characteristic polynomial.
    triangular = Matrix([[1, Rational(1, 7), 0], [0, 1, Rational(1, 11)], [0, 0, -2]])
    assert not compare_multipliers(triangular, 11)
    indices = list(product(range(3), repeat=2))
    original = Matrix([[Rational(entry(2, i, j)) for j in indices] for i in indices])
    values = compare_multipliers(original, 15)
    assert values.get(7, 0) and values.get(11, 0)
    print(f"Raw weight 3, D=2, order 9: all primitive exponents from both methods {values}.")


if __name__ == "__main__":
    constants = control_constants()
    check_original_entries(constants)
    check_second_digit(constants)
    check_full_denominator()
