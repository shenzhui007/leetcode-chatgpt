from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        parent = {x: x for x in nums}
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = 0
        for i in range(len(nums) // 2):
            a, b = find(nums[i]), find(nums[-1 - i])
            if a != b:
                parent[a] = b
                ans += 1
        return ans
