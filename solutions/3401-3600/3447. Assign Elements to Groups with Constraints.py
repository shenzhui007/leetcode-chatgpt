from typing import List


class Solution:
    def assignElements(self, groups: List[int], elements: List[int]) -> List[int]:
        limit = max(groups)
        first = [-1]*(limit+1)
        for i, x in enumerate(elements):
            if x <= limit and first[x] < 0:
                for y in range(x, limit+1, x):
                    if first[y] < 0:
                        first[y] = i
        return [first[x] for x in groups]
