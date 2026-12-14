from typing import List, Optional


class Solution:
    def verticalTraversal(self, root: Optional["TreeNode"]) -> List[List[int]]:
        entries = []
        stack = [(root, 0, 0)]
        while stack:
            node, row, col = stack.pop()
            if node is None:
                continue
            entries.append((col, row, node.val))
            stack.append((node.left, row + 1, col - 1))
            stack.append((node.right, row + 1, col + 1))

        answer = []
        previous = None
        for col, row, value in sorted(entries):
            if col != previous:
                answer.append([])
                previous = col
            answer[-1].append(value)
        return answer
