from typing import List


class Solution:
    def countComponents(self, nums: List[int], threshold: int) -> int:
        parent = list(range(threshold+1))

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        isolated = 0
        for x in nums:
            if x > threshold:
                isolated += 1
                continue
            for y in range(2*x, threshold+1, x):
                parent[find(y)] = find(x)
        return isolated + len({find(x) for x in nums if x <= threshold})
