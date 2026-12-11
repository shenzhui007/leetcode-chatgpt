class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        result = num1
        difference = num2.bit_count() - num1.bit_count()
        while difference < 0:
            result &= result - 1
            difference += 1
        while difference > 0:
            # OR with the successor fills the lowest zero bit.
            result |= result + 1
            difference -= 1
        return result
