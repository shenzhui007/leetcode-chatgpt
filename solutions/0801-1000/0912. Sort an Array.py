from typing import List


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        source = nums[:]
        target = [0] * n
        width = 1
        while width < n:
            for left in range(0, n, 2 * width):
                mid = min(left + width, n)
                right = min(left + 2 * width, n)
                a, b = left, mid
                for out in range(left, right):
                    if b == right or (a < mid and source[a] <= source[b]):
                        target[out] = source[a]
                        a += 1
                    else:
                        target[out] = source[b]
                        b += 1
            source, target = target, source
            width *= 2
        return source
