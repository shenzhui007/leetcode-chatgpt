from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        from bisect import bisect_left
        if not hasattr(Solution, "pal"):
            pal = [[], []]
            for i in range(1, 100001):
                s = str(i)
                for p in (int(s + s[-2::-1]), int(s + s[::-1])):
                    pal[p % 2].append(p)
            for group in pal:
                group.sort()
            Solution.pal = pal
        ans = 0
        for x in nums:
            group = Solution.pal[x % 2]
            j = bisect_left(group, x)
            gap = group[j] - x
            if j:
                gap = min(gap, x - group[j - 1])
            ans += gap // 2
        return ans
