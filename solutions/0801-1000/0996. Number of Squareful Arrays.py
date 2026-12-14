from collections import Counter
from functools import lru_cache
from math import isqrt
from typing import List


class Solution:
    def numSquarefulPerms(self, nums: List[int]) -> int:
        count = Counter(nums)
        values = list(count)
        n = len(values)

        def square(x):
            return isqrt(x)**2 == x

        neighbors = [[j for j in range(n) if square(a + values[j])] for a in values]

        @lru_cache(None)
        def visit(last, remaining):
            if not any(remaining):
                return 1
            answer = 0
            for j in (range(n) if last == -1 else neighbors[last]):
                if remaining[j]:
                    nxt = remaining[:j] + (remaining[j] - 1,) + remaining[j+1:]
                    answer += visit(j, nxt)
            return answer

        return visit(-1, tuple(count[value] for value in values))
