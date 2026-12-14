from typing import List


class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        from collections import defaultdict
        pos = defaultdict(list)
        ans = 2*len(nums)
        for i, x in enumerate(nums):
            pos[x].append(i)
            if len(pos[x]) >= 3:
                ans = min(ans, 2*(i-pos[x][-3]))
        return ans if ans < 2*len(nums) else -1
