from typing import Optional

class Solution:
    def averageOfSubtree(self, root: Optional['TreeNode']) -> int:
        if root is None:
            return 0
        order = [root]
        for node in order:
            if node.left:
                order.append(node.left)
            if node.right:
                order.append(node.right)

        metrics = {None: (0, 0)}
        answer = 0
        for node in reversed(order):
            left_sum, left_size = metrics[node.left]
            right_sum, right_size = metrics[node.right]
            total = left_sum + right_sum + node.val
            count = left_size + right_size + 1
            metrics[node] = (total, count)
            answer += total // count == node.val
        return answer
