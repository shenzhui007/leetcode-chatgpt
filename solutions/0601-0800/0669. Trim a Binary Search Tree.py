from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def trimBST(self, root: Optional[TreeNode], low: int, high: int) -> Optional[TreeNode]:
        if not root:
            return None
        
        # If the current node's value is less than low,
        # then the entire left subtree should be pruned.
        if root.val < low:
            return self.trimBST(root.right, low, high)
        
        # If the current node's value is greater than high,
        # then the entire right subtree should be pruned.
        if root.val > high:
            return self.trimBST(root.left, low, high)
        
        # If the current node's value is within [low, high] range,
        # then recursively trim both left and right subtrees.
        root.left = self.trimBST(root.left, low, high)
        root.right = self.trimBST(root.right, low, high)
        
        return root
