from typing import Optional


class Solution:
    def replaceValueInTree(self, root: Optional['TreeNode']) -> Optional['TreeNode']:
        if root is None:
            return None
        root.val = 0
        level = [root]
        while level:
            children = [child for node in level for child in (node.left, node.right) if child]
            total = sum(child.val for child in children)
            for node in level:
                siblings = (node.left, node.right)
                cousins = total - sum(child.val for child in siblings if child)
                for child in siblings:
                    if child:
                        child.val = cousins
            level = children
        return root
