from typing import List


class Solution:
    def maximizeXorAndXor(self, nums: List[int]) -> int:
        ans = 0
        for mask in range(1 << len(nums)):
            b = -1
            total = 0
            rest = []
            for i, x in enumerate(nums):
                if mask >> i & 1:
                    b &= x
                else:
                    total ^= x
                    rest.append(x)
            basis = {}
            for x in rest:
                x &= ~total
                while x:
                    j = x.bit_length()
                    if j not in basis:
                        basis[j] = x
                        break
                    x ^= basis[j]
            best = 0
            for j in sorted(basis, reverse=True):
                best = max(best, best ^ basis[j])
            ans = max(ans, max(0, b)+total+2*best)
        return ans
