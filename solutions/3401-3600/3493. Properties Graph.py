from typing import List


class Solution:
    def numberOfComponents(self, properties: List[List[int]], k: int) -> int:
        masks = [sum(1 << x for x in set(row)) for row in properties]
        unseen = set(range(len(masks)))
        ans = 0
        while unseen:
            ans += 1
            stack = [unseen.pop()]
            while stack:
                x = masks[stack.pop()]
                neighbors = [i for i in unseen if (x & masks[i]).bit_count() >= k]
                unseen.difference_update(neighbors)
                stack.extend(neighbors)
        return ans
