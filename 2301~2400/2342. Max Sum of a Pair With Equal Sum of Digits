from typing import List

class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        largest = {}
        answer = -1
        for value in nums:
            key = sum(map(int, str(value)))
            if key in largest:
                answer = max(answer, value + largest[key])
                largest[key] = max(largest[key], value)
            else:
                largest[key] = value
        return answer
