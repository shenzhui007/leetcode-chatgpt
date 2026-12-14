from typing import List


class Solution:
    def limitOccurrences(self, nums: List[int], k: int) -> List[int]:
        ans = []
        for x in nums:
            if len(ans) < k or ans[-k] != x:
                ans.append(x)
        return ans
