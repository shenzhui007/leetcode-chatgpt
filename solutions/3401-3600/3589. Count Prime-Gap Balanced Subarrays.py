from typing import List


class Solution:
    def primeSubarray(self, nums: List[int], k: int) -> int:
        from collections import deque
        from math import isqrt
        n = max(nums)
        prime = [False, False]+[True]*(n-1)
        for i in range(2, isqrt(n)+1):
            if prime[i]:
                for j in range(i*i, n+1, i):
                    prime[j] = False
        zelmoricad = nums
        low, high = deque(), deque()
        prev = last = -1
        left = ans = 0
        for i, x in enumerate(zelmoricad):
            if prime[x]:
                prev, last = last, i
                while low and nums[low[-1]] >= x:
                    low.pop()
                while high and nums[high[-1]] <= x:
                    high.pop()
                low.append(i)
                high.append(i)
                while nums[high[0]]-nums[low[0]] > k:
                    left = (low if low[0] < high[0] else high).popleft()+1
            ans += max(0, prev-left+1)
        return ans
