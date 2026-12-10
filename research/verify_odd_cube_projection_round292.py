"""Exact rational certificates for weight seven and every common endpoint power L.

The detailed table is for L=3D. The two additional families cover L<=6D
and L>6D. Use --show-constants to print the rational witnesses.
"""

import argparse
from fractions import Fraction
from functools import cache
from math import comb, factorial, prod


WEIGHT = 7
DIMENSIONS = WEIGHT - 1
SCALES = range(1, WEIGHT + 1)
COEFFICIENT = {
    ell: Fraction((-1) ** (WEIGHT - ell) * comb(DIMENSIONS, ell - 1)
                  * ell ** DIMENSIONS, factorial(DIMENSIONS))
    for ell in SCALES
}


@cache
def harmonic(index, order):
    return sum((Fraction(1, n**order) for n in range(1, index + 1)),
               Fraction(0))


def pole_multiplicities(a, raised):
    # Of the six A_j, 'raised' are a+1 and the rest are a.
    return (WEIGHT,) + (DIMENSIONS,) * a + ((raised,) if raised else ())


@cache
def principal_parts(multiplicities):
    """Coefficients of (n+u)^(-r) for the unscaled rational summand."""
    numerator = prod(k**m for k, m in enumerate(multiplicities) if k)
    result = {}
    for u, pole_order in enumerate(multiplicities):
        series = [Fraction(numerator)] + [Fraction(0)] * (pole_order - 1)
        for v, multiplicity in enumerate(multiplicities):
            if u == v:
                continue
            displacement = v - u
            factor = [
                Fraction((-1)**j * comb(multiplicity + j - 1, j),
                         displacement ** (multiplicity + j))
                for j in range(pole_order)
            ]
            series = [
                sum(series[i] * factor[j - i] for i in range(j + 1))
                for j in range(pole_order)
            ]
        for j, coefficient in enumerate(series):
            result[u, pole_order - j] = coefficient
    return result


def positive_summand(n, ell, multiplicities):
    return Fraction(1, n**WEIGHT) * prod(
        Fraction(ell * k, n + ell * k) ** m
        for k, m in enumerate(multiplicities) if k
    )


def expansion(multiplicities, cutoffs):
    # f_ell(n) = ell^(-7) f_1(n/ell).  Subtract the harmonic numbers
    # through q_ell+ell*u in each partial fraction.  At order one the
    # common divergent sum cancels within each individual scale.
    parts = principal_parts(multiplicities)
    residues = [Fraction(0) for _ in range(WEIGHT + 1)]
    for (_, order), coefficient in parts.items():
        residues[order] += coefficient
    if residues[1] != 0:
        raise AssertionError("Uncancelled sum of simple residues")
    zeta_coefficients = [Fraction(0) for _ in range(WEIGHT + 1)]
    rational_term = Fraction(0)
    for ell, q_ell in zip(SCALES, cutoffs):
        weights = [COEFFICIENT[ell] / ell ** (WEIGHT - order)
                   for order in range(WEIGHT + 1)]
        for order in range(1, WEIGHT + 1):
            zeta_coefficients[order] += weights[order] * residues[order]
        for (u, order), coefficient in parts.items():
            rational_term -= (weights[order] * coefficient
                              * harmonic(q_ell + ell * u, order))
    return zeta_coefficients, rational_term


def check_examples():
    for a, raised in [(0, 0), (0, 1), (2, 3), (5, 6)]:
        multiplicities = pole_multiplicities(a, raised)
        parts = principal_parts(multiplicities)
        for ell, q in [(1, 0), (3, 1), (7, 5)]:
            for n in [q + 1, q + 2, q + 7]:
                expanded = sum(
                    coefficient / (ell ** (WEIGHT - order)
                                   * (n + ell * u) ** order)
                    for (u, order), coefficient in parts.items()
                )
                if expanded != positive_summand(n, ell, multiplicities):
                    raise AssertionError("Partial fraction check failed")
            partial_sum = sum(
                positive_summand(n, ell, multiplicities)
                for n in range(q + 1, q + 5)
            )
            harmonic_sum = sum(
                coefficient / ell ** (WEIGHT - order)
                * (harmonic(q + 4 + ell * u, order)
                   - harmonic(q + ell * u, order))
                for (u, order), coefficient in parts.items()
            )
            if partial_sum != harmonic_sum:
                raise AssertionError("Cutoff check failed")
    cutoffs = (0, 0, 0, 0, 0, 0, 1)
    if expansion((WEIGHT,), cutoffs)[1] != -COEFFICIENT[7]:
        raise AssertionError("Empty-product reference value failed")


def breakpoints():
    return sorted({Fraction(1), Fraction(WEIGHT)} | {
        Fraction(ell, k) for ell in SCALES for k in range(1, ell)
    })


def modular_uncut_check(mult, expected):
    """Recover the uncut rational by summation and interpolation, without residues."""
    prime = 65537
    width = WEIGHT * (len(mult) - 1)
    if not width:
        if expected:
            raise AssertionError("Nonzero uncut value for the empty product")
        return
    degree = WEIGHT * width
    inverse = [0] + [pow(k, -1, prime) for k in range(1, degree + width + 3)]
    coeffs = {ell: c.numerator * pow(c.denominator, -1, prime) % prime
              for ell, c in COEFFICIENT.items()}
    # H(n) is the combined summand minus n^-7. Its pole coefficients of
    # each order sum to zero, so H(n)=G(n)-G(n+1) for a proper rational G.
    # B(n)=((n)_width)^7 clears G; its numerator has degree < degree(B).
    denominator = pow(factorial(width), WEIGHT, prime)
    pref = difference = 0
    for step in range(degree + 1):
        n = step + 1
        difference += (-1)**(degree - step) * comb(degree, step) * denominator * pref
        difference %= prime
        scale_sum = -1
        for ell, coeff in coeffs.items():
            term = coeff
            for k in range(1, len(mult)):
                term *= pow(k * ell * inverse[n + k * ell], mult[k], prime)
                term %= prime
            scale_sum += term
        pref = (pref + pow(inverse[n], WEIGHT, prime) * scale_sum) % prime
        denominator = denominator * pow((n + width) * inverse[n], WEIGHT, prime) % prime
    # The leading coefficient of B is 1; Delta^degree of B is degree!.
    candidate = difference * pow(factorial(degree), -1, prime) % prime
    if (candidate * expected.denominator - expected.numerator) % prime:
        raise AssertionError(("independent telescoping check", mult))


def certify_all_endpoint_orders(points, show_constants):
    intervals = list(zip(points, points[1:]))
    cutoffs = [tuple(ell // ((left + right) / 2) for ell in SCALES)
               for left, right in intervals]
    inside = outside = 0
    # For L<=6D and p>D we have floor(2L/p)<12.
    for a in range(12):
        for raised in range(DIMENSIONS + 1):
            mult = pole_multiplicities(a, raised)
            coeff, uncut = expansion(mult, (0,) * WEIGHT)
            if coeff != [0] * WEIGHT + [1]:
                raise AssertionError(("uncut coefficient", a, raised, coeff))
            modular_uncut_check(mult, uncut)
            prefix = {}
            for ell in SCALES:
                values = [Fraction(0)]
                for n in range(1, ell + 1):
                    values.append(values[-1] + COEFFICIENT[ell]
                                  * positive_summand(n, ell, mult))
                prefix[ell] = values
            for (left, right), cut in zip(intervals, cutoffs):
                term = uncut - sum(prefix[ell][q] for ell, q in zip(SCALES, cut))
                if term == 0:
                    raise AssertionError(("interior zero", left, right, a, raised))
                if show_constants:
                    print(f"interior ({left},{right}) a={a} raised={raised}: {term}")
                inside += 1
            # For L>6D select max(L,7(D+1))<p<=2L. Then a=1 and all cutoffs vanish.
            if a == 1:
                if uncut == 0:
                    raise AssertionError(("exterior zero", raised))
                if show_constants:
                    print(f"exterior a=1 raised={raised}: {uncut}")
                outside += 1
    print(f"All endpoint orders: {inside} nonzero interior and "
          f"{outside} nonzero exterior rational certificates.")


def check_seven_scale_cancellation(points):
    # For L=0 every off-center entry loses its highest pole for p>D.
    # The only coefficient parameter left after eliminating zeta(2),...,zeta(6)
    # gives a central residue that is affine in t.
    cancelled_width = {}
    for left, right in zip(points, points[1:]):
        x = (left + right) / 2
        terms = [COEFFICIENT[ell] * harmonic(ell // x, WEIGHT) for ell in SCALES]
        intercept = sum(terms)
        slope = sum(term / ell for ell, term in zip(SCALES, terms))
        if slope:
            root = -intercept / slope
            cancelled_width[root] = cancelled_width.get(root, Fraction(0)) + right - left
        elif not intercept:
            raise AssertionError(("identically zero interval", left, right))
    root = Fraction(-162287, 29849)
    if cancelled_width[root] != 1 or max(cancelled_width.values()) != 1:
        raise AssertionError("Incorrect maximum cancelled interval width")
    print("Seven fixed dilations at L=0: maximum cancelled width = 1 out of 6.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show-constants", action="store_true")
    args = parser.parse_args()
    check_examples()
    points = breakpoints()
    checked = nonzero = 0
    print("interval  a  signs at raised=0,1,2,3,4,5,6")
    for left, right in zip(points, points[1:]):
        x = (left + right) / 2
        a = DIMENSIONS // x
        cutoffs = tuple(ell // x for ell in SCALES)
        terms = []
        for raised in range(DIMENSIONS + 1):
            coefficients, term = expansion(pole_multiplicities(a, raised),
                                           cutoffs)
            if coefficients != [0] * WEIGHT + [1]:
                raise AssertionError((left, right, raised, coefficients))
            terms.append(term)
            checked += 1
            nonzero += bool(term)
        signs = " ".join("+" if term > 0 else "-" if term < 0 else "0"
                         for term in terms)
        print(f"({left}, {right})  {a}  {signs}")
        if args.show_constants:
            for raised, term in enumerate(terms):
                print(f"  raised={raised}  {term}")
    print(f"{len(points)-1} intervals, {checked} rational terms, "
          f"{nonzero} nonzero; formal zeta coefficient vector (0,...,0,1)")
    if nonzero != checked:
        raise SystemExit("A rational term vanished")
    certify_all_endpoint_orders(points, args.show_constants)
    check_seven_scale_cancellation(points)


if __name__ == "__main__":
    main()
