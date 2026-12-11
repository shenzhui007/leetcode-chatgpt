from collections import Counter
from math import gcd
from typing import List


class Solution:
    def hasGroupsSizeX(self, deck: List[int]) -> bool:
        common = 0
        for count in Counter(deck).values():
            common = gcd(common, count)
        return common >= 2
