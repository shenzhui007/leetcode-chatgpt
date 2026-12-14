from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        curr = root
        prev = None
        node1 = None
        node2 = None
        
        while curr:
            if not curr.left:
                if prev and prev.val > curr.val:
                    if not node1:
                        node1 = prev
                    node2 = curr
                prev = curr
                curr = curr.right
            else:
                predecessor = curr.left
                while predecessor.right and predecessor.right != curr:
                    predecessor = predecessor.right
                if not predecessor.right:
                    predecessor.right = curr
                    curr = curr.left
                else:
                    predecessor.right = None
                    if prev and prev.val > curr.val:
                        if not node1:
                            node1 = prev
                        node2 = curr
                    prev = curr
                    curr = curr.right
        
        node1.val, node2.val = node2.val, node1.val
