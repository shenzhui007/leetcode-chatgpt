from typing import List

class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        n = len(boxes)
        result = [0] * n
        for order in (range(n), range(n - 1, -1, -1)):
            count = cost = 0
            for i in order:
                result[i] += cost
                count += boxes[i] == '1'
                cost += count
        return result
