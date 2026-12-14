from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        left_height = self.getHeight(root.left)
        right_height = self.getHeight(root.right)
        
        if abs(left_height - right_height) <= 1 and self.isBalanced(root.left) and self.isBalanced(root.right):
            return True
        else:
            return False
        
    def getHeight(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return max(self.getHeight(root.left), self.getHeight(root.right)) + 1
