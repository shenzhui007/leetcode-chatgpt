from collections import deque

class Solution:
    def isEvenOddTree(self, root: TreeNode) -> bool:
        nodes = deque([root])
        increasing = True
        while nodes:
            previous = None
            for _ in range(len(nodes)):
                node = nodes.popleft()
                value = node.val
                if (value % 2 == 1) != increasing:
                    return False
                if previous is not None:
                    if increasing and value <= previous:
                        return False
                    if not increasing and value >= previous:
                        return False
                previous = value
                if node.left:
                    nodes.append(node.left)
                if node.right:
                    nodes.append(node.right)
            increasing = not increasing
        return True
