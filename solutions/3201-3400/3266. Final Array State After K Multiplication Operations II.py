from typing import List


class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        from heapq import heapify, heapreplace
        if multiplier == 1:
            return nums
        mod = 1000000007
        high = max(nums)
        heap = [(x, i) for i, x in enumerate(nums)]
        heapify(heap)
        while k and heap[0][0] * multiplier <= high:
            x, i = heap[0]
            heapreplace(heap, (x * multiplier, i))
            k -= 1
        rounds, extra = divmod(k, len(nums))
        factor = pow(multiplier, rounds, mod)
        for j, (x, i) in enumerate(sorted(heap)):
            nums[i] = x * factor * (multiplier if j < extra else 1) % mod
        return nums
