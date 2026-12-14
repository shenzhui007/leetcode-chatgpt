from typing import List


class Solution:
    def maxPrimes(self, n: int, s: int) -> List[int]:
        prime = bytearray([1]) * (n + 1)
        ans = []
        for p in range(2, n + 1):
            if p > s:
                break
            if prime[p]:
                ans.append(p)
                s -= p
                for j in range(p * p, n + 1, p):
                    prime[j] = 0
        return ans
