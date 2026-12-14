from typing import List


class Solution:
    def maximumMEX(self, nums: List[int]) -> List[int]:
        from collections import Counter
        left = Counter(nums)
        ans, seen = [], set()
        mex = 0
        for x in nums:
            left[x] -= 1
            seen.add(x)
            while mex in seen:
                mex += 1
            if not left[mex]:
                ans.append(mex)
                seen.clear()
                mex = 0
        return ans
