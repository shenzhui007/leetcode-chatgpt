from typing import List


class Solution:
    def countOppositeParity(self, nums: List[int]) -> List[int]:
        counts = [0, 0]
        ans = []
        for x in reversed(nums):
            ans.append(counts[1-x%2])
            counts[x%2] += 1
        return ans[::-1]
