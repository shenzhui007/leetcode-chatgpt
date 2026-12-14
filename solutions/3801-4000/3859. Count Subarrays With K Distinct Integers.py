from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int, m: int) -> int:
        from collections import Counter
        a, b = Counter(), Counter()
        left = right = ready = ans = 0
        for x in nums:
            a[x] += 1
            while len(a) > k:
                y = nums[left]
                a[y] -= 1
                if not a[y]:
                    del a[y]
                left += 1
            b[x] += 1
            ready += b[x] == m
            while ready >= k:
                y = nums[right]
                ready -= b[y] == m
                b[y] -= 1
                right += 1
            ans += max(0, right-left)
        return ans
