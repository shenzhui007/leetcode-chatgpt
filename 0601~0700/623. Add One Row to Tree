from collections import deque
from typing import Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth == 1:
            new_root = TreeNode(val)
            new_root.left = root
            return new_root
        
        queue = deque([(root, 1)])
        
        while queue:
            cur, cur_depth = queue.popleft()
            
            if cur_depth == depth - 1:
                left_child = cur.left
                right_child = cur.right
                cur.left = TreeNode(val)
                cur.right = TreeNode(val)
                cur.left.left = left_child
                cur.right.right = right_child
                
            elif cur_depth < depth - 1:
                if cur.left:
                    queue.append((cur.left, cur_depth + 1))
                if cur.right:
                    queue.append((cur.right, cur_depth + 1))
                    
        return root
