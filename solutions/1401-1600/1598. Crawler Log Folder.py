from typing import List

class Solution:
    def minOperations(self, logs: List[str]) -> int:
        depth = 0
        for entry in logs:
            if entry == '../':
                depth = max(0, depth - 1)
            elif entry != './':
                depth += 1
        return depth
