from typing import List


class Solution:
    def countMatchingSubarrays(self, nums: List[int], pattern: List[int]) -> int:
        m = len(pattern)
        prefix = [0] * m
        j = 0
        for i in range(1, m):
            while j and pattern[i] != pattern[j]:
                j = prefix[j - 1]
            if pattern[i] == pattern[j]:
                j += 1
            prefix[i] = j

        # Feed consecutive comparisons directly into the KMP matcher.
        j = total = 0
        for i in range(1, len(nums)):
            a, b = nums[i - 1], nums[i]
            sign = (b > a) - (b < a)
            while j and sign != pattern[j]:
                j = prefix[j - 1]
            if sign == pattern[j]:
                j += 1
            if j == m:
                total += 1
                j = prefix[j - 1]
        return total
