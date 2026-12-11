from typing import List, Optional

class Solution:
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        roots = {node.val: node for node in trees}
        leaves = {child.val for node in trees for child in (node.left,node.right) if child}
        candidates = [node for node in trees if node.val not in leaves]
        if len(candidates) != 1:
            return None
        root = candidates[0]
        roots.pop(root.val)
        stack = [(root,float('-inf'),float('inf'))]
        while stack:
            node,low,high = stack.pop()
            if not low < node.val < high:
                return None
            if not node.left and not node.right and node.val in roots:
                tree = roots.pop(node.val)
                node.left,node.right = tree.left,tree.right
            if node.left:
                stack.append((node.left,low,node.val))
            if node.right:
                stack.append((node.right,node.val,high))
        return root if not roots else None
