from collections import defaultdict
from typing import List

class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        previous_indices = defaultdict(list)
        answer = 0
        for i, value in enumerate(nums):
            answer += sum(i * j % k == 0 for j in previous_indices[value])
            previous_indices[value].append(i)
        return answer
