from typing import List

class Solution:
    def maximumWhiteTiles(self, tiles: List[List[int]], carpetLen: int) -> int:
        tiles = sorted(tiles)
        best = right = covered = 0
        for start, end in tiles:
            width = end - start + 1
            if width >= carpetLen:
                return carpetLen
            limit = start + carpetLen - 1
            while right < len(tiles) and tiles[right][1] <= limit:
                first, last = tiles[right]
                covered += last - first + 1
                right += 1
            extra = max(0, limit - tiles[right][0] + 1) if right < len(tiles) else 0
            best = max(best, covered + extra)
            covered -= width
        return best
