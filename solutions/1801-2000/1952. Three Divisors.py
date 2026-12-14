from math import isqrt

class Solution:
    def isThree(self, n: int) -> bool:
        root = isqrt(n)
        return root > 1 and root * root == n and all(root % d for d in range(2,isqrt(root)+1))
