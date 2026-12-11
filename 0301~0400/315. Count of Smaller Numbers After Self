from typing import List


class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        ranks = {value: i for i, value in enumerate(sorted(set(nums)), 1)}
        tree = [0] * (len(ranks) + 1)
        answer = [0] * len(nums)
        for index in range(len(nums) - 1, -1, -1):
            # The Fenwick tree counts only the suffix already visited.
            rank = ranks[nums[index]]
            prefix = rank - 1
            while prefix:
                answer[index] += tree[prefix]
                prefix -= prefix & -prefix
            while rank < len(tree):
                tree[rank] += 1
                rank += rank & -rank
        return answer
