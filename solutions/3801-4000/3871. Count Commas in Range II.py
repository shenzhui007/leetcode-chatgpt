class Solution:
    def countCommas(self, n: int) -> int:
        ans, k = 0, 1000
        while k <= n:
            ans += n-k+1
            k *= 1000
        return ans
