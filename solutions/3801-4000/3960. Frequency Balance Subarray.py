from typing import List


class Solution:
    def getLength(self, nums: List[int]) -> int:
        from collections import Counter
        best = 1
        for i in range(len(nums)-best):
            counts, freq = Counter(), Counter()
            for j in range(i, len(nums)):
                x = nums[j]
                old = counts[x]
                if old:
                    freq[old] -= 1
                    if not freq[old]:
                        del freq[old]
                counts[x] += 1
                freq[old+1] += 1
                if len(counts) == 1 or len(freq) == 2 and max(freq) == 2*min(freq):
                    best = max(best, j-i+1)
        return best
