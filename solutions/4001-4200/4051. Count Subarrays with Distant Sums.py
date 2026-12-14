from typing import List


class Solution:
    def distantSubarrays(self, nums: List[int], goal: int, k: int) -> int:
        from sortedcontainers import SortedList
        seen = SortedList([0])
        total = ans = 0
        for x in nums:
            total += x
            center = total - goal
            ans += len(seen)
            if k:
                ans -= seen.bisect_left(center + k) - seen.bisect_right(center - k)
            seen.add(total)
        return ans
