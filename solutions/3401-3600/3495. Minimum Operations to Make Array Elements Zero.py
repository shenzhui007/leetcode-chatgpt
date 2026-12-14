from typing import List


class Solution:
    def minOperations(self, queries: List[List[int]]) -> int:
        def work(x):
            total = 0
            power = 1
            while power <= x:
                total += x-power+1
                power *= 4
            return total

        return sum((work(r)-work(l-1)+1)//2 for l, r in queries)
