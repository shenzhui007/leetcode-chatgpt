from typing import List


class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        from collections import Counter
        result = []
        for i in range(len(nums) - k + 1):
            counts = Counter(nums[i:i+k])
            top = sorted(counts, key=lambda v: (counts[v], v), reverse=True)[:x]
            result.append(sum(v * counts[v] for v in top))
        return result
