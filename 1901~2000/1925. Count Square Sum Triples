from typing import List

class Solution:
    def countTriples(self, n: int) -> int:
        squares = {i*i for i in range(1,n+1)}
        return sum(a*a + b*b in squares for a in range(1,n+1) for b in range(1,n+1))
