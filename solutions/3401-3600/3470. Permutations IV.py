from typing import List


class Solution:
    def permute(self, n: int, k: int) -> List[int]:
        from math import factorial
        available = list(range(1, n+1))
        ans = []
        for left in range(n, 0, -1):
            ways = factorial(left//2) * factorial((left-1)//2)
            for x in available:
                if ans and (x-ans[-1])%2 == 0:
                    continue
                if not ans and n%2 and x%2 == 0:
                    continue
                if k > ways:
                    k -= ways
                else:
                    ans.append(x)
                    available.remove(x)
                    break
            else:
                return []
        return ans
