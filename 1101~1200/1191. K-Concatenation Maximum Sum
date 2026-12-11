from typing import List


class Solution:
    def kConcatenationMaxSum(self, arr: List[int], k: int) -> int:
        best=running=0
        for _ in range(min(k,2)):
            for value in arr:
                running=max(0,running+value)
                best=max(best,running)
        if k>2:
            best+=(k-2)*max(0,sum(arr))
        return best%(10**9+7)
