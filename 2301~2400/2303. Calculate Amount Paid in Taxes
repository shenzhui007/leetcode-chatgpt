from typing import List

class Solution:
    def calculateTax(self, brackets: List[List[int]], income: int) -> float:
        lower = total = 0
        for upper, rate in brackets:
            taxable = min(income, upper) - lower
            total += taxable * rate
            if income <= upper:
                break
            lower = upper
        return total / 100
