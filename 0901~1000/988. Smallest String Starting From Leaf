from typing import Optional


class Solution:
    def smallestFromLeaf(self, root: Optional["TreeNode"]) -> str:
        best = None
        path = []
        stack = [(root, True)]
        while stack:
            node, entering = stack.pop()
            if not entering:
                path.pop()
                continue
            path.append(chr(ord("a") + node.val))
            stack.append((node, False))
            if node.left is None and node.right is None:
                candidate = "".join(reversed(path))
                if best is None or candidate < best:
                    best = candidate
            else:
                if node.right:
                    stack.append((node.right, True))
                if node.left:
                    stack.append((node.left, True))
        return best
