from collections import Counter
from typing import List

class Solution:
    def numTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        def count(squares, factors):
            result = 0
            for value, multiplicity in squares.items():
                square = value * value
                pairs = 0
                for first, frequency in factors.items():
                    second, remainder = divmod(square, first)
                    if remainder == 0:
                        if second == first:
                            pairs += frequency * (frequency - 1) // 2
                        elif second > first:
                            pairs += frequency * factors[second]
                result += multiplicity * pairs
            return result

        first, second = Counter(nums1), Counter(nums2)
        return count(first, second) + count(second, first)
