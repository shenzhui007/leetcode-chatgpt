class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        stack = [(root, root.val)]
        while stack:
            node, highest = stack.pop()
            count += node.val >= highest
            highest = max(highest, node.val)
            if node.left:
                stack.append((node.left, highest))
            if node.right:
                stack.append((node.right, highest))
        return count
