from typing import List

class Solution:
    def maxScoreIndices(self, nums: List[int]) -> List[int]:
        score = best = sum(nums)
        indices = [0]
        for split, value in enumerate(nums, 1):
            score += 1 if value == 0 else -1
            if score > best:
                best = score
                indices.clear()
            if score == best:
                indices.append(split)
        return indices
