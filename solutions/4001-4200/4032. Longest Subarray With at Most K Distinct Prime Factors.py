from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], k: int) -> int:
        limit = max(nums)
        factors = [[] for _ in range(limit + 1)]
        for p in range(2, limit + 1):
            if not factors[p]:
                for x in range(p, limit + 1, p):
                    factors[x].append(p)
        freq = {}
        left = best = 0
        for right, x in enumerate(nums):
            for p in factors[x]:
                freq[p] = freq.get(p, 0) + 1
            while len(freq) > k:
                for p in factors[nums[left]]:
                    freq[p] -= 1
                    if not freq[p]:
                        del freq[p]
                left += 1
            best = max(best, right - left + 1)
        return best
