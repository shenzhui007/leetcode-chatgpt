from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        size = 1 << max(nums).bit_length()
        best = [0]*size
        for x in nums:
            best[x] = x
        bit = 1
        while bit < size:
            for start in range(bit, size, 2*bit):
                for i in range(start, start+bit):
                    if best[i-bit] > best[i]:
                        best[i] = best[i-bit]
            bit *= 2
        return max(x*best[size-1-x] for x in nums)
