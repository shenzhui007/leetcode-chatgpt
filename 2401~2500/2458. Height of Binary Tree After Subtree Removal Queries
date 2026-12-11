from typing import List, Optional

class Solution:
    def treeQueries(self, root: Optional['TreeNode'], queries: List[int]) -> List[int]:
        outside_height = {}
        for left_first in (True, False):
            stack = [(root, 0)]
            deepest = -1
            while stack:
                node, depth = stack.pop()
                outside_height[node.val] = max(outside_height.get(node.val, -1), deepest)
                deepest = max(deepest, depth)
                first, second = (node.left, node.right) if left_first else (node.right, node.left)
                if second:
                    stack.append((second, depth + 1))
                if first:
                    stack.append((first, depth + 1))
        return [outside_height[value] for value in queries]
