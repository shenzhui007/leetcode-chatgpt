from heapq import heapify, heapreplace
from typing import List

class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        length = len(nums)
        n = length // 3
        right_heap = nums[-n:]
        heapify(right_heap)
        right_sum = sum(right_heap)
        suffix = [0] * (n + 1)
        suffix[n] = right_sum
        for i in range(2 * n - 1, n - 1, -1):
            value = nums[i]
            if value > right_heap[0]:
                right_sum += value - heapreplace(right_heap, value)
            suffix[i - n] = right_sum

        left_heap = [-value for value in nums[:n]]
        heapify(left_heap)
        left_sum = -sum(left_heap)
        best = left_sum - suffix[0]
        for i in range(n, 2 * n):
            value = nums[i]
            if value < -left_heap[0]:
                left_sum += value + heapreplace(left_heap, -value)
            best = min(best, left_sum - suffix[i + 1 - n])
        return best
