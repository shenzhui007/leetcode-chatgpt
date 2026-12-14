from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestUnivaluePath(self, root: Optional[TreeNode]) -> int:
        self.max_path = 0
        
        def dfs(node):
            if not node:
                return 0
            
            left_length = dfs(node.left)
            right_length = dfs(node.right)
            
            left_arrow = right_arrow = 0
            
            if node.left and node.left.val == node.val:
                left_arrow = left_length + 1
                
            if node.right and node.right.val == node.val:
                right_arrow = right_length + 1
                
            self.max_path = max(self.max_path, left_arrow + right_arrow)
            
            return max(left_arrow, right_arrow)
        
        dfs(root)
        
        return self.max_path
