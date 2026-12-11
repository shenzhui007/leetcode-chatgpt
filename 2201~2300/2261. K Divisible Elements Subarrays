from typing import List

class Solution:
    def countDistinct(self, nums: List[int], k: int, p: int) -> int:
        trie = {}
        answer = 0
        for start in range(len(nums)):
            node = trie
            divisible = 0
            for i in range(start, len(nums)):
                value = nums[i]
                divisible += value % p == 0
                if divisible > k:
                    break
                if value not in node:
                    node[value] = {}
                    answer += 1
                node = node[value]
        return answer
