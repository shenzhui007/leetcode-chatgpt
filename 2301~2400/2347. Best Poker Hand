from collections import Counter
from typing import List

class Solution:
    def bestHand(self, ranks: List[int], suits: List[str]) -> str:
        if len(set(suits)) == 1:
            return 'Flush'
        most = max(Counter(ranks).values())
        if most >= 3:
            return 'Three of a Kind'
        if most == 2:
            return 'Pair'
        return 'High Card'
