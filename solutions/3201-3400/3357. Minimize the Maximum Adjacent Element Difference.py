from typing import List


class Solution:
    def minDifference(self, nums: List[int]) -> int:
        fixed = 0
        edges = []
        gaps = []
        last = -1
        for i, x in enumerate(nums):
            if x == -1:
                continue
            if last == i-1 and last >= 0:
                fixed = max(fixed, abs(x - nums[last]))
            elif i:
                y = nums[last] if last >= 0 else x
                edges.extend((x, y))
                gaps.append((min(x, y), max(x, y), i-last > 2))
            last = i
        if last >= 0 and last < len(nums)-1:
            edges.append(nums[last])
            gaps.append((nums[last], nums[last], False))
        if not edges:
            return fixed
        low, high = min(edges), max(edges)
        left, right = fixed, max(fixed, (high-low+1)//2)
        while left < right:
            d = (left + right) // 2
            ok = all(b <= low + 2*d or a >= high - 2*d or
                     (long and high-low <= 3*d) for a, b, long in gaps)
            if ok:
                right = d
            else:
                left = d + 1
        return left
