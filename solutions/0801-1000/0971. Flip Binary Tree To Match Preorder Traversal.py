from typing import List, Optional


class Solution:
    def flipMatchVoyage(self, root: Optional["TreeNode"], voyage: List[int]) -> List[int]:
        i = 0
        answer = []

        def visit(node):
            nonlocal i
            if node is None:
                return True
            if i == len(voyage) or node.val != voyage[i]:
                return False
            i += 1
            if node.left and i < len(voyage) and node.left.val != voyage[i]:
                answer.append(node.val)
                return visit(node.right) and visit(node.left)
            return visit(node.left) and visit(node.right)

        return answer if visit(root) and i == len(voyage) else [-1]
