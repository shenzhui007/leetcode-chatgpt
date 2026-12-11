from collections import defaultdict
from math import comb
from typing import List

class Solution:
    def getProbability(self, balls: List[int]) -> float:
        half = sum(balls) // 2
        ways = {(0, 0): 1}
        processed = 0
        for count in balls:
            next_ways = defaultdict(int)
            choices = [comb(count, assigned) for assigned in range(count + 1)]
            for (first, difference), arrangements in ways.items():
                minimum = max(0, processed + count - first - half)
                maximum = min(count, half - first)
                for assigned in range(minimum, maximum + 1):
                    change = (assigned > 0) - (assigned < count)
                    next_ways[first + assigned, difference + change] += arrangements * choices[assigned]
            ways = next_ways
            processed += count
        return ways.get((half, 0), 0) / comb(2 * half, half)
