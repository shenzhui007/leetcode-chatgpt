from typing import List


class Solution:
    def maxJumps(self, arr: List[int], d: int) -> int:
        n=len(arr)
        dp=[1]*n
        for i in sorted(range(n),key=arr.__getitem__):
            for direction in (-1,1):
                for step in range(1,d+1):
                    j=i+direction*step
                    if not 0<=j<n or arr[j]>=arr[i]:
                        break
                    dp[i]=max(dp[i],1+dp[j])
        return max(dp)
