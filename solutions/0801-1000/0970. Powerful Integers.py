from typing import List


class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> List[int]:
        def powers(base):
            values = []
            value = 1
            while value < bound:
                values.append(value)
                if base == 1:
                    break
                value *= base
            return values

        return list({a + b for a in powers(x) for b in powers(y) if a + b <= bound})
