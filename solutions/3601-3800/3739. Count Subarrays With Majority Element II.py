from typing import List


class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        from collections import Counter
        freq = Counter({0: 1})
        ans = below = s = 0
        for x in nums:
            if x == target:
                below += freq[s]
                s += 1
            else:
                s -= 1
                below -= freq[s]
            ans += below
            freq[s] += 1
        return ans
