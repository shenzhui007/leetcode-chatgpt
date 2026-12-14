from typing import List


class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        n = len(nums)
        size = 1 << n.bit_length()
        lo, hi, tag = ([0]*(2*size) for _ in range(3))
        last = {}
        ans = 0
        for i, x in enumerate(nums):
            l = size+last.get(x, 0)
            r = size+i+1
            last[x] = i+1
            d = 1 if x%2 else -1
            a, b = l//2, (r-1)//2
            while l < r:
                if l%2:
                    lo[l] += d
                    hi[l] += d
                    tag[l] += d
                    l += 1
                if r%2:
                    r -= 1
                    lo[r] += d
                    hi[r] += d
                    tag[r] += d
                l //= 2
                r //= 2
            while a:
                for j in (a, b):
                    lo[j] = tag[j]+min(lo[2*j], lo[2*j+1])
                    hi[j] = tag[j]+max(hi[2*j], hi[2*j+1])
                a //= 2
                b //= 2
            j, target = 1, 0
            while j < size:
                target -= tag[j]
                j *= 2
                if not lo[j] <= target <= hi[j]:
                    j += 1
            ans = max(ans, i+1-(j-size))
        return ans
