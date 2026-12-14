from typing import List, Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        stack = []
        while stack or root:
            while root:
                result.append(root.val)
                stack.append(root)
                root = root.right
            root = stack.pop()
            root = root.left
        return result[::-1]
