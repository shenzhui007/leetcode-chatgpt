from typing import List, Optional


class Solution:
    def delNodes(self, root: Optional["TreeNode"], to_delete: List[int]) -> List["TreeNode"]:
        if root is None:
            return []
        deleted = set(to_delete)
        forest = []
        stack = [(root, None, False, True)]
        while stack:
            node,parent,is_left,is_root = stack.pop()
            remove = node.val in deleted
            if is_root and not remove:
                forest.append(node)
            if node.right:
                stack.append((node.right,node,False,remove))
            if node.left:
                stack.append((node.left,node,True,remove))
            if remove and parent:
                if is_left:
                    parent.left = None
                else:
                    parent.right = None
        return forest
