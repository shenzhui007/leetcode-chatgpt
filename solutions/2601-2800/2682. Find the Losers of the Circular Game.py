from typing import List


class Solution:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        seen = [False] * n
        player, step = 0, k
        while not seen[player]:
            seen[player] = True
            player = (player + step) % n
            step += k
        return [i + 1 for i in range(n) if not seen[i]]
