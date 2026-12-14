class Solution:
    def countDominantNodes(self, root) -> int:
        ans = 0

        def visit(node):
            nonlocal ans
            if not node:
                return 0
            high = max(node.val, visit(node.left), visit(node.right))
            ans += high == node.val
            return high

        visit(root)
        return ans
