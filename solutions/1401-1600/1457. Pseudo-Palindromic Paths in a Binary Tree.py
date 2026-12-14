class Solution:
    def pseudoPalindromicPaths(self, root: TreeNode) -> int:
        count = 0
        stack = [(root, 0)]
        while stack:
            node, parity = stack.pop()
            parity ^= 1 << node.val
            if node.left is None and node.right is None:
                count += (parity & (parity - 1)) == 0
            if node.left:
                stack.append((node.left, parity))
            if node.right:
                stack.append((node.right, parity))
        return count
