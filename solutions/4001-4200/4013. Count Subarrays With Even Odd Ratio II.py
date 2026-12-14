from typing import List


class Solution:
    def countRatioSubarrays(self, nums: List[int], a: int, b: int) -> int:
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + (b if x % 2 == 0 else -a))
        rank = {x: i for i, x in enumerate(sorted(set(prefix)), 1)}
        tree = [0] * (len(rank) + 1)
        ans = 0
        for x in reversed(prefix):
            i = rank[x]
            while i:
                ans += tree[i]
                i -= i & -i
            i = rank[x]
            while i < len(tree):
                tree[i] += 1
                i += i & -i
        return ans
