from typing import List


class Solution:
    def minimumAddedCoins(self, coins: List[int], target: int) -> int:
        coins = sorted(coins)
        missing = 1
        i = added = 0
        while missing <= target:
            # Every sum below missing is already attainable.
            if i < len(coins) and coins[i] <= missing:
                missing += coins[i]
                i += 1
            else:
                missing *= 2
                added += 1
        return added
