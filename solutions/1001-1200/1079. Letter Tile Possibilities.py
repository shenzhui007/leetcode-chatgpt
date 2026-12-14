from collections import Counter


class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        counts = list(Counter(tiles).values())

        def visit():
            total = 0
            for i,count in enumerate(counts):
                if count:
                    counts[i] -= 1
                    total += 1 + visit()
                    counts[i] += 1
            return total

        return visit()
