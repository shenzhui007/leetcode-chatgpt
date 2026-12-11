from math import comb
from typing import List

class Solution:
    def numOfWays(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        n = len(nums)
        time = [0] * (n + 1)
        for i, value in enumerate(nums):
            time[value] = i

        left = [0] * (n + 1)
        right = [0] * (n + 1)
        stack = []
        for value in range(1, n + 1):
            while stack and time[stack[-1]] > time[value]:
                left[value] = stack.pop()
            if stack:
                right[stack[-1]] = value
            stack.append(value)

        sizes = [0] * (n + 1)
        ways = [1] * (n + 1)
        for node in reversed(nums):
            a, b = left[node], right[node]
            children = sizes[a] + sizes[b]
            sizes[node] = children + 1
            ways[node] = comb(children, sizes[a]) * ways[a] * ways[b] % mod
        return (ways[nums[0]] - 1) % mod
