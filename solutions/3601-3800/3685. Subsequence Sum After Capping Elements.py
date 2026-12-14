from typing import List


class Solution:
    def subsequenceSumAfterCapping(self, nums: List[int], k: int) -> List[bool]:
        a = sorted(nums)
        n = len(a)
        ans = []
        bits = 1
        i = 0
        for x in range(1, n+1):
            while i < n and a[i] < x:
                bits |= bits << a[i]
                bits &= (1 << (k+1))-1
                i += 1
            ans.append(any(bits >> (k-j*x) & 1 for j in range(min(n-i, k//x)+1)))
        return ans
