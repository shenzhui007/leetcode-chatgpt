from math import factorial


class Solution:
    def numPrimeArrangements(self, n: int) -> int:
        prime=[True]*(n+1)
        prime[0]=prime[1]=False
        for p in range(2,int(n**0.5)+1):
            if prime[p]:
                for multiple in range(p*p,n+1,p):
                    prime[multiple]=False
        count=sum(prime)
        return factorial(count)*factorial(n-count)%(10**9+7)
