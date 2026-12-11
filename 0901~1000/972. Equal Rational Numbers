from fractions import Fraction


class Solution:
    def isRationalEqual(self, s: str, t: str) -> bool:
        def parse(text):
            whole, dot, fractional = text.partition(".")
            result = Fraction(int(whole))
            if not dot:
                return result
            prefix, bracket, repeated = fractional.partition("(")
            scale = 10**len(prefix)
            if prefix:
                result += Fraction(int(prefix), scale)
            if bracket:
                repeated = repeated[:-1]
                result += Fraction(int(repeated), scale * (10**len(repeated) - 1))
            return result

        return parse(s) == parse(t)
