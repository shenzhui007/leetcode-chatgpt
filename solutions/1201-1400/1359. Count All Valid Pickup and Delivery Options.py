class Solution:
    def countOrders(self, n: int) -> int:
        ans=1
        for i in range(1,n+1):
            ans=ans*i*(2*i-1)%(10**9+7)
        return ans
