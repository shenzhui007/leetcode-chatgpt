from typing import List


class Solution:
    def concatenatedDivisibility(self, nums: List[int], k: int) -> List[int]:
        from functools import cache
        nums.sort()
        shift = [pow(10, len(str(x)), k) for x in nums]

        @cache
        def search(mask, rem):
            if not mask:
                return () if rem == 0 else None
            bits = mask
            while bits:
                bit = bits & -bits
                bits -= bit
                i = bit.bit_length()-1
                suffix = search(mask-bit, (rem*shift[i]+nums[i])%k)
                if suffix is not None:
                    return (nums[i],) + suffix

        return list(search((1 << len(nums))-1, 0) or ())
