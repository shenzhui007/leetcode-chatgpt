from typing import List


class Solution:
    def countStaircase(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            rank = {}
            freq = {}
            need = 0
            for j in range(i, len(nums)):
                x = nums[j]
                if x not in rank:
                    rank[x] = len(rank) + 1
                    freq[x] = 0
                    need += rank[x]
                freq[x] += 1
                if freq[x] > rank[x]:
                    break
                need -= 1
                ans += need == 0
        return ans
