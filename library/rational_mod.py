from fractions import Fraction


# 有理数mod
def rational_mod(e: Fraction, mod: int):
    denominator = pow(e.denominator, -1, mod)
    return Fraction(e.numerator * denominator % mod, 1)
