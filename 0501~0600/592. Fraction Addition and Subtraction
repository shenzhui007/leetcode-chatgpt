from fractions import Fraction
import re


class Solution:
    def fractionAddition(self, expression: str) -> str:
        parts=re.findall(r"[+-]?\d+/\d+",expression)
        result=sum((Fraction(part) for part in parts),Fraction(0))
        return f"{result.numerator}/{result.denominator}"
