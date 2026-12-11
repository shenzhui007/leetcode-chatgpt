from typing import List


class Solution:
    def beautifulArray(self, n: int) -> List[int]:
        order = [1]
        while len(order) < n:
            order = ([2*x - 1 for x in order if 2*x - 1 <= n] +
                     [2*x for x in order if 2*x <= n])
        return order
