from typing import List


class Solution:
    def beautifulSplits(self, nums: List[int]) -> int:
        def z(a):
            m = len(a)
            match = [0] * m
            l = r = 0
            for i in range(1, m):
                if i < r:
                    match[i] = min(r-i, match[i-l])
                while i+match[i] < m and a[match[i]] == a[i+match[i]]:
                    match[i] += 1
                if i+match[i] > r:
                    l, r = i, i+match[i]
            return match

        n = len(nums)
        first = z(nums)
        ans = 0
        for i in range(1, n-1):
            end = (n-i)//2
            if first[i] >= i:
                ans += n-2*i
                end = min(end, i-1)
            second = z(nums[i:])
            ans += sum(second[j] >= j for j in range(1, end+1))
        return ans
