from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # Base case
        if root is None:
            return root

        # Find the node to delete
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            # Case 1: Node with no children
            if root.left is None and root.right is None:
                root = None
            # Case 2: Node with one child
            elif root.left is None:
                root = root.right
            elif root.right is None:
                root = root.left
            # Case 3: Node with two children
            else:
                # Find the inorder successor
                curr = root.right
                while curr.left:
                    curr = curr.left

                # Replace the node value with the inorder successor value
                root.val = curr.val

                # Delete the inorder successor
                root.right = self.deleteNode(root.right, curr.val)

        return root
