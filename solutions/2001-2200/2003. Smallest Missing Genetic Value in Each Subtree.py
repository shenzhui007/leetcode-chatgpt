from typing import List

class Solution:
    def smallestMissingValueSubtree(self, parents: List[int], nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1]*n
        if 1 not in nums:
            return result
        children = [[] for _ in nums]
        for i,p in enumerate(parents):
            if p != -1:
                children[p].append(i)
        start = nums.index(1)
        visited = set()
        found = set()
        missing = 1
        while start != -1:
            stack = [start]
            while stack:
                u = stack.pop()
                if u in visited:
                    continue
                visited.add(u)
                found.add(nums[u])
                stack.extend(children[u])
            while missing in found:
                missing += 1
            result[start] = missing
            start = parents[start]
        return result
