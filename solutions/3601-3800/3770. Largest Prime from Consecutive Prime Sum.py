class Solution:
    def largestPrime(self, n: int) -> int:
        prime = bytearray([1])*(n+1)
        prime[:2] = bytes(2)
        total = ans = 0
        for x in range(2, n+1):
            if prime[x]:
                total += x
                if total > n:
                    break
                if x*x <= n:
                    prime[x*x::x] = bytes((n-x*x)//x+1)
                if prime[total]:
                    ans = total
        return ans
