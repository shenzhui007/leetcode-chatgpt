from bisect import bisect_left
from typing import List, Optional

class Solution:
    def closestNodes(self, root: Optional['TreeNode'], queries: List[int]) -> List[List[int]]:
        values = []
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            values.append(node.val)
            node = node.right

        result = []
        for query in queries:
            index = bisect_left(values, query)
            higher = values[index] if index < len(values) else -1
            lower = query if higher == query else values[index - 1] if index else -1
            result.append([lower, higher])
        return result
