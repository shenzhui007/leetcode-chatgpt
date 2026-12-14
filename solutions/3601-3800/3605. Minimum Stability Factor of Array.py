from typing import List


class Solution:
    def minStable(self, nums: List[int], maxC: int) -> int:
        from math import gcd
        n = len(nums)
        table = [nums]
        step = 1
        while 2*step <= n:
            row = table[-1]
            table.append([gcd(x, y) for x, y in zip(row, row[step:])])
            step *= 2

        def ok(length):
            j = length.bit_length()-1
            row = table[j]
            i = used = 0
            while i+length <= n:
                if gcd(row[i], row[i+length-(1 << j)]) > 1:
                    used += 1
                    if used > maxC:
                        return False
                    i += length
                else:
                    i += 1
            return True

        lo, hi = 0, n
        while lo < hi:
            mid = (lo+hi)//2
            if ok(mid+1):
                hi = mid
            else:
                lo = mid+1
        return lo
