from typing import List


class Solution:
    def minHeightShelves(self, books: List[List[int]], shelfWidth: int) -> int:
        n = len(books)
        dp = [0]+[float("inf")]*n
        for end in range(1,n+1):
            width = height = 0
            for i in range(end-1,-1,-1):
                w,h = books[i]
                width += w
                if width > shelfWidth:
                    break
                height = max(height,h)
                dp[end] = min(dp[end],dp[i]+height)
        return dp[-1]
