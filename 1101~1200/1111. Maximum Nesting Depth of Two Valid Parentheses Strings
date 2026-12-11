from typing import List


class Solution:
    def maxDepthAfterSplit(self, seq: str) -> List[int]:
        depth = 0
        result = []
        for ch in seq:
            if ch == "(":
                depth += 1
                result.append(depth%2)
            else:
                result.append(depth%2)
                depth -= 1
        return result
