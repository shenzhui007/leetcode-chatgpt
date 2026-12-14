from typing import List


class Solution:
    def shadowPairs(self, nums: List[int]) -> int:
        from sortedcontainers import SortedList
        def count(l, r):
            if r - l < 2:
                return 0
            mid = (l + r) // 2
            ans = count(l, mid) + count(mid, r)
            active = SortedList()
            expiry = []
            for i in range(mid - 1, l - 1, -1):
                x = nums[i]
                j = active.bisect_right(x)
                if j < len(active):
                    expiry.append((active[j], x))
                active.add(x)
            expiry.sort(reverse=True)
            seen = SortedList()
            queries = []
            for y in nums[mid:r]:
                j = seen.bisect_left(y)
                queries.append((y, seen[j - 1] if j else 0))
                seen.add(y)
            for y, low in sorted(queries):
                while expiry and expiry[-1][0] < y:
                    active.remove(expiry.pop()[1])
                ans += active.bisect_left(y) - active.bisect_left(low)
            return ans

        return count(0, len(nums))
