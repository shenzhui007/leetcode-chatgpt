from typing import List


class Solution:
    def medianOfUniquenessArray(self, nums: List[int]) -> int:
        n = len(nums)
        rank = (n * (n + 1) // 2 + 1) // 2

        def enough(limit):
            counts = {}
            left = total = 0
            for right, x in enumerate(nums):
                counts[x] = counts.get(x, 0) + 1
                while len(counts) > limit:
                    y = nums[left]
                    counts[y] -= 1
                    if not counts[y]:
                        del counts[y]
                    left += 1
                total += right - left + 1
                if total >= rank:
                    return True
            return False

        low, high = 1, len(set(nums))
        while low < high:
            mid = (low + high) // 2
            if enough(mid):
                high = mid
            else:
                low = mid + 1
        return low
