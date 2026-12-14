from typing import List


class Solution:
    def rangeWeightedSum(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        sums = [0] * (n + 1)
        weighted = sums.copy()

        def add(i, delta):
            w = i * delta
            while i <= n:
                sums[i] += delta
                weighted[i] += w
                i += i & -i

        def prefix(i, offset):
            total = 0
            while i:
                total += weighted[i] - offset * sums[i]
                i -= i & -i
            return total

        for i, x in enumerate(nums, 1):
            add(i, x)
        ans = []
        for op, a, b in queries:
            if op == 1:
                add(a + 1, b - nums[a])
                nums[a] = b
            else:
                ans.append(prefix(b + 1, a) - prefix(a, a))
        return ans
