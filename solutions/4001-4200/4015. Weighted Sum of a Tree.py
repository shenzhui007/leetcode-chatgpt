from typing import List


class Solution:
    def weightedSum(self, parent: List[int], nums: List[int]) -> int:
        children = [[] for _ in nums]
        for i in range(1, len(nums)):
            children[parent[i]].append(i)
        stack = [(0, 0)]
        height = cost = 0
        while stack:
            i, depth = stack.pop()
            height = max(height, depth)
            cost += depth * nums[i]
            stack.extend((j, depth + 1) for j in children[i])
        return (height + 1) * sum(nums) - cost
