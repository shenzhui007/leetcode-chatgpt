from collections import deque
from typing import List


class Solution:
    def deckRevealedIncreasing(self, deck: List[int]) -> List[int]:
        indices = deque(range(len(deck)))
        order = [0] * len(deck)
        for card in sorted(deck):
            order[indices.popleft()] = card
            if indices:
                indices.append(indices.popleft())
        return order
