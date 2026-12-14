from typing import Optional

class Solution:
    def getDirections(self, root: Optional['TreeNode'], startValue: int, destValue: int) -> str:
        parents = {root.val: (None, '')}
        stack = [root]
        while startValue not in parents or destValue not in parents:
            node = stack.pop()
            for child, direction in ((node.left, 'L'), (node.right, 'R')):
                if child:
                    parents[child.val] = (node.val, direction)
                    stack.append(child)

        up = {}
        node = startValue
        while node is not None:
            up[node] = len(up)
            node, _ = parents[node]

        down = []
        node = destValue
        while node not in up:
            node, direction = parents[node]
            down.append(direction)
        return 'U' * up[node] + ''.join(reversed(down))
