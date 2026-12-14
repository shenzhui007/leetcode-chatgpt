from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        def costs(a):
            return [sum(min((x-r)%k, (r-x)%k) for x in a) for r in range(k)]

        even, odd = costs(nums[::2]), costs(nums[1::2])
        return min(a+b for i, a in enumerate(even) for j, b in enumerate(odd) if i != j)
