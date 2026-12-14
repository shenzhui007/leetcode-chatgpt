from typing import List


class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        start = 0
        answer = []
        for i, x in enumerate(nums):
            if i and x != nums[i - 1] + 1:
                start = i
            if i >= k - 1:
                answer.append(x if i - start + 1 >= k else -1)
        return answer
