from typing import List

class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        s=sum(arr[:k])
        target=k*threshold
        ans=int(s>=target)
        for i in range(k,len(arr)):
            s+=arr[i]-arr[i-k]
            ans+=s>=target
        return ans
