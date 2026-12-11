import random
from bisect import bisect_left
from typing import List

class Solution:

    def __init__(self, rects: List[List[int]]):
        self.rects = rects
        self.weights = [((r[2] - r[0] + 1) * (r[3] - r[1] + 1)) for r in rects]
        self.prefix_sum = [0]
        for w in self.weights:
            self.prefix_sum.append(self.prefix_sum[-1] + w)
            
    def pick(self) -> List[int]:
        rand_weight = random.randint(1, self.prefix_sum[-1])
        rect_idx = bisect_left(self.prefix_sum, rand_weight) - 1
        rect = self.rects[rect_idx]
        x = random.randint(rect[0], rect[2])
        y = random.randint(rect[1], rect[3])
        return [x, y]


# Your Solution object will be instantiated and called as such:
# obj = Solution(rects)
# param_1 = obj.pick()
