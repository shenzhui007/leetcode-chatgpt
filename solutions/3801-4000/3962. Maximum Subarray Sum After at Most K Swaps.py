from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        from bisect import bisect_left, insort
        best = max(nums)
        if best <= 0:
            return best
        positives = sorted(-x for x in nums if x > 0)
        total = -sum(positives)
        if k >= len(positives):
            return total
        for i in range(len(nums)):
            outside = positives.copy()
            removed = []
            score = -sum(outside[:k])
            for x in nums[i:]:
                score += x
                if x > 0:
                    j = bisect_left(outside, -x)
                    outside.pop(j)
                    if j < k:
                        score -= x
                        if len(outside) >= k:
                            score -= outside[k-1]
                elif k and x < 0:
                    insort(removed, x)
                    score -= x
                    if len(removed) > k:
                        score += removed.pop()
                if score > best:
                    best = score
                    if best == total:
                        return best
        return best
