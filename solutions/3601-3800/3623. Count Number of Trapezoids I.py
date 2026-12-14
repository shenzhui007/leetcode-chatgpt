from typing import List


class Solution:
    def countTrapezoids(self, points: List[List[int]]) -> int:
        from collections import Counter
        prev = ans = 0
        for n in Counter(y for x, y in points).values():
            pairs = n*(n-1)//2
            ans += prev*pairs
            prev += pairs
        return ans%1000000007
