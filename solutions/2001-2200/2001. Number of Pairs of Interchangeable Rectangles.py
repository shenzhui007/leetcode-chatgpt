from typing import List
from collections import Counter
from math import gcd

class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        counts = Counter()
        result = 0
        for w,h in rectangles:
            g = gcd(w,h)
            key = (w//g,h//g)
            result += counts[key]
            counts[key] += 1
        return result
