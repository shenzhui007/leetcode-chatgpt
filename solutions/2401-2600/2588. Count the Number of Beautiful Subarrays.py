from typing import List


class Solution:
    def beautifulSubarrays(self, nums: List[int]) -> int:
        seen = {0: 1}
        prefix = answer = 0
        for x in nums:
            prefix ^= x
            count = seen.get(prefix, 0)
            answer += count
            seen[prefix] = count + 1
        return answer
