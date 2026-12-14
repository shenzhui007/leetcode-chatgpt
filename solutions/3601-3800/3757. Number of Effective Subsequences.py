from typing import List


class Solution:
    def countEffective(self, nums: List[int]) -> int:
        mod = 1000000007
        full = 0
        for x in nums:
            full |= x
        size = 1 << full.bit_length()
        count = [0]*size
        for x in nums:
            count[x] += 1
        bit = 1
        while bit < size:
            if full & bit:
                for start in range(bit, size, bit*2):
                    for i in range(start, start+bit):
                        count[i] += count[i-bit]
            bit *= 2
        powers = [1]
        for _ in nums:
            powers.append(2*powers[-1]%mod)
        ans = 0
        mask = full
        while mask:
            ways = powers[count[full ^ mask]]
            ans += ways if mask.bit_count()%2 else -ways
            mask = (mask-1) & full
        return ans%mod
