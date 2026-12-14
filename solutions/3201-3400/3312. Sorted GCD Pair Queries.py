from typing import List


class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        from bisect import bisect_right
        from itertools import accumulate
        m = max(nums)
        freq = [0] * (m + 1)
        for x in nums:
            freq[x] += 1
        exact = [0] * (m + 1)
        for d in range(m, 0, -1):
            count = sum(freq[d::d])
            exact[d] = count * (count - 1) // 2 - sum(exact[2*d::d])
        prefix = list(accumulate(exact))
        return [bisect_right(prefix, q) for q in queries]
