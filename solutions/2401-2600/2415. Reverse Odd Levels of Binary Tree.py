from typing import Optional

class Solution:
    def reverseOddLevels(self, root: Optional['TreeNode']) -> Optional['TreeNode']:
        def visit(first, second, swap):
            if first is None:
                return
            if swap:
                first.val, second.val = second.val, first.val
            visit(first.left, second.right, not swap)
            visit(first.right, second.left, not swap)

        if root:
            visit(root.left, root.right, True)
        return root
