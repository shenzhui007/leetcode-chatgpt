from collections import deque
from typing import List


class Solution:
    def minimumCoins(self, prices: List[int]) -> int:
        n = len(prices)
        options = deque([(n + 1, 0)])
        for i in range(n, 0, -1):
            # Buying fruit i lets the next purchase be anywhere in [i + 1, 2i + 1].
            while options[0][0] > 2 * i + 1:
                options.popleft()
            cost = prices[i - 1] + options[0][1]
            while options and options[-1][1] >= cost:
                options.pop()
            options.append((i, cost))
        return options[-1][1]
