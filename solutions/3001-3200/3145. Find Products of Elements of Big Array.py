from typing import List


class Solution:
    def findProductsOfElements(self, queries: List[List[int]]) -> List[int]:
        def prefix(length):
            # Skip whole blocks with fixed high bits and all possible low bits.
            number = fixed_sum = total = 0
            for bit in reversed(range(length.bit_length())):
                size = 1 << bit
                half = size // 2
                terms = number.bit_count() * size + bit * half
                if terms <= length:
                    length -= terms
                    total += fixed_sum * size + bit * (bit - 1) // 2 * half
                    number += size
                    fixed_sum += bit

            # The remaining terms are the lowest set bits of one integer.
            while length:
                low = number & -number
                total += low.bit_length() - 1
                number -= low
                length -= 1
            return total

        return [pow(2, prefix(right + 1) - prefix(left), mod)
                for left, right, mod in queries]
