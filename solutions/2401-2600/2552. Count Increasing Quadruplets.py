from typing import List


class Solution:
    def countQuadruplets(self, nums: List[int]) -> int:
        # triples[j] counts completed (i, j, k) with nums[i] < nums[k] < nums[j].
        triples = [0] * len(nums)
        answer = 0
        for right, value in enumerate(nums):
            smaller = 0
            for j in range(right):
                if nums[j] < value:
                    # Use right as the last index and count j for later prefixes.
                    answer += triples[j]
                    smaller += 1
                else:
                    # Use right as the third index. The permutation has no ties.
                    triples[j] += smaller
        return answer
