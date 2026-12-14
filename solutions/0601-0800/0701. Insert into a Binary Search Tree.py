from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # If the root is None, create a new node and return it
        if not root:
            return TreeNode(val)
        
        # Traverse the tree to find the appropriate position to insert the new value
        if val < root.val:
            # If the value is less than the root value, insert it into the left subtree
            root.left = self.insertIntoBST(root.left, val)
        else:
            # If the value is greater than or equal to the root value, insert it into the right subtree
            root.right = self.insertIntoBST(root.right, val)
        
        return root
