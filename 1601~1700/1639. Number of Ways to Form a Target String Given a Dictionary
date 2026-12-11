from collections import Counter
from typing import List

class Solution:
    def numWays(self, words: List[str], target: str) -> int:
        mod = 10**9 + 7
        ways = [1] + [0] * len(target)
        for col, letters in enumerate(zip(*words), 1):
            counts = Counter(letters)
            for length in range(min(col, len(target)), 0, -1):
                ways[length] = (ways[length] + counts[target[length - 1]] * ways[length - 1]) % mod
        return ways[-1]
