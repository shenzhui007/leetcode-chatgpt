from collections import Counter
from typing import List


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        count = Counter(hand)
        for start in sorted(count):
            groups = count[start]
            if groups == 0:
                continue
            for card in range(start, start + groupSize):
                if count[card] < groups:
                    return False
                count[card] -= groups
        return True
