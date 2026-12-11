from typing import List

class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
        last = {}
        shortest = len(cards) + 1
        for i, card in enumerate(cards):
            if card in last:
                shortest = min(shortest, i - last[card] + 1)
            last[card] = i
        return shortest if shortest <= len(cards) else -1
