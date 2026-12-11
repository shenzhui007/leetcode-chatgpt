from typing import List

class Solution:
    def maxSumOfThreeSubarrays(self, nums: List[int], k: int) -> List[int]:
        s = [sum(nums[:k])]
        for i in range(k,len(nums)):
            s.append(s[-1]+nums[i]-nums[i-k])
        m = len(s)
        left, right = [0]*m, [m-1]*m
        for i in range(1,m):
            left[i] = i if s[i]>s[left[i-1]] else left[i-1]
        for i in range(m-2,-1,-1):
            right[i] = i if s[i]>=s[right[i+1]] else right[i+1]
        best = -1
        ans = []
        for j in range(k,m-k):
            i,l = left[j-k],right[j+k]
            total = s[i]+s[j]+s[l]
            if total>best:
                best,ans = total,[i,j,l]
        return ans
