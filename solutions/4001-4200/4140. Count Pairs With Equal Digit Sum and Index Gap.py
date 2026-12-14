from typing import List


class Solution:
    def countPairs(self, nums: List[int], d: int) -> int:
        freq = [0] * 82
        velunorika = [sum(map(int, str(x))) for x in nums]
        ans = 0
        for j in range(d, len(nums)):
            freq[velunorika[j - d]] += 1
            ans += freq[velunorika[j]]
        return ans
