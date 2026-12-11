"""Check the compact masks, probe minors and budget for the two free seeds."""

from fractions import Fraction
from math import ceil, factorial

from verify_odd_cube_high_tail_round296 import symmetric_expansion
from verify_odd_cube_outside_round295 import MOD, determinant, rational_part


def check_probe_minors():
    endpoints = sorted({Fraction(ell, j) for ell in range(1, 8)
                        for j in range(1, ell+1) if 2*j <= ell})
    expected = {
        4: [139, 384, 385, 205, 680, 148, 369, 422],
        5: [643, 430, 573, 612, 779, 65, 611, 430],
    }
    for k in (4, 5):
        expansions = [
            symmetric_expansion(k, probe, mixed)
            for probe, mixed in (
                (None, False), (0, False), (None, True), (0, True), (2, True)
            )
        ]
        determinants = []
        for lo, hi in zip(endpoints, endpoints[1:]):
            midpoint = (lo+hi)/2
            cutoffs = tuple(int(ell/midpoint) for ell in range(1, 8))
            a, b, c, d, e = [
                sum(value * rational_part(poles, cutoffs) for poles, value in coeffs.items()) % MOD
                for coeffs in expansions
            ]
            determinants.append(determinant([[a, b, b], [c, d, e], [c, e, d]]))
        assert determinants == expected[k] and all(determinants)
        print(f"Compact 3-column determinants at k={k} mod {MOD}: {determinants}")


def check_sizes():
    e_upper = Fraction(68, 25)
    for v, length in ((2, 3), (3, 4), (4, 5)):
        u = length-v
        inverse_norm = Fraction(4**v * length**length, v**v * u**u)
        assert inverse_norm**3 >= 108**length
    assert 108**27 > e_upper**125
    assert 108**15 > e_upper**70
    assert 4**51 > e_upper**70
    for r, left in ((20, Fraction(1)), (10, Fraction(6, 5)), (4, Fraction(8, 5))):
        inverse_norm = Fraction((10+r)**(10+r), 5**5*(5+r)**(5+r))
        assert inverse_norm**left.numerator > e_upper**(13*left.denominator)
    assert 4**10 > e_upper**13
    assert 4**85 > e_upper**76
    refined_e = Fraction(27183, 10000)
    assert sum(Fraction(1, factorial(k)) for k in range(11)) + Fraction(1, 10*factorial(10)) < refined_e
    assert 4**70 > refined_e**97
    for lo, hi in zip((Fraction(1), Fraction(16, 15), Fraction(10, 9)),
                      (Fraction(16, 15), Fraction(10, 9), Fraction(7, 6))):
        mid = (lo+hi)/2
        total = 21+2*(ceil(Fraction(27, 10)*mid)+ceil(Fraction(15, 2)*mid))
        assert total / lo-1 <= 42
    assert Fraction(137, 5)+17*Fraction(6, 7) < 42
    for exponent in range(4, 9):
        right = min(Fraction(2), Fraction(15, 2*(exponent-1)))
        assert (14+2*exponent)*right-1 <= 44
    assert 7*(141-7-3)+6*(630-141)+2*(Fraction(1929, 2)-630) == 4520
    assert 7*(140-118) == 154
    print("Mask norms, seed heights, correction boxes 42D/44D, full upper 4520 and adjacent fee 154 pass.")


if __name__ == "__main__":
    check_sizes()
    check_probe_minors()
